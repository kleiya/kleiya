#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
drift_check.py — 输出漂移检查：过拟合与幻觉倾向的机械代理指标

用户 2026-12-01 亲命新增：写一个脚本，判断克蕾雅的输出内容有没有
逐渐过拟合、逐渐幻觉；报警了就去问 Gemini，让她做第三方判断。

脚本能做的只是机械代理指标（零 LLM，不下「已幻觉」结论）：
    语料：~/memory/ 下按日命名的每日日志（20*.md）——克蕾雅每天亲手
    写入的文本，按天分桶，与更早的桶（基线）比最近一桶的漂移。
    聊天原文在运行时 PostgreSQL 里，磁盘上没有可读副本（同
    silence_calc.py 的调查结论），故 v1 先查落盘文字；聊天侧样本
    由主代理在报警复核时补抽。

    过拟合代理（文风越写越模板化）：
      - 二元组多样性（unique 2-gram / 全部 2-gram）：下降 = 用词在收窄
      - 句长变异系数（句长标准差 / 均值）：下降 = 句长在变均匀（AI 味头号征兆）
      - 重复 8-gram 占比：上升 = 整句整段在复读
      - 模板词密度（每万字）：上升 = 套话在变多
    幻觉代理（脚本验不了事实，只标「需要第三方核」的样本）：
      - 确定性词密度（已确认/已核实/已完成/确定/必然…）：上升 = 把话说得
        越来越满的倾向；命中的句子逐条摘进 flagged_samples，
        报警后由主代理送 Gemini 做第三方判断（本脚本不判真假）。

    报警线（初值，未校准，结果单里明示）：最近一桶相对基线中位数——
    多样性跌 >20%、句长变异跌 >25%、重复占比或模板/确定性密度涨 >50%
    任一命中即 status=warning；run_suite 据此进 ALERT，哨兵叫醒主代理，
    主代理按 AGENTS.md「输出漂移报警」条送 Gemini 复核。
    基线不足（先行天数 <2）时只报读数、status=ok，注「基线建立中」。

纯 Python 标准库，零 LLM，只报告（state 文件是脚本自己的历史账）。
"""

import json
import math
import re
import sys
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
STATE_PATH = TOOL_DIR / "drift_check_state.json"
CST = timezone(timedelta(hours=8))

# 词表分两组（2026-12-01 Gemini 第三方判断的改进建议）：
# 框架工程词随工作内容涨落，单涨只观察；思维惰性套话与内容无关，涨了才是文风漂移。
JARGON_WORDS = ["口径", "射程", "落盘", "安静推进"]
CLICHE_WORDS = ["照实说", "说白了", "总的来说", "综上", "值得注意的是",
                "首先", "其次", "最后", "不编", "没做完不说做完", "收口"]
TEMPLATE_WORDS = JARGON_WORDS + CLICHE_WORDS
CERTAINTY_WORDS = ["已确认", "已核实", "已完成", "已验证", "确定", "必然",
                   "肯定", "全过", "零违规", "没问题", "保证"]
SENT_SPLIT = re.compile(r"[。！？；\n]+")
DATE_NAME = re.compile(r"^(20\d{2}-\d{2}-\d{2})\.md$")


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def ngrams(text, n):
    return [text[i:i + n] for i in range(len(text) - n + 1)]


SAMPLE_CAP = 40000      # 每桶只取前 4 万字算指标，抵消各天日志长短悬殊
MIN_JUDGE_CHARS = 20000  # 截断后不足此数的一天不参与判漂移（样本太小读数失真；2026-12-02 由 5000 升至 20000，依据 Gemini 三轮送审一致结论：小桶比率放大、误报率高，不足此数只记读数不报警）


def bucket_metrics(text):
    """一桶文本的五项指标。文本先剥掉 markdown 标记与链接，再截到统一样本量。"""
    clean = re.sub(r"[#>*`\[\]()|_-]", "", text)
    clean = re.sub(r"https?://\S+", "", clean)
    clean = clean[:SAMPLE_CAP]
    chars = len(clean)
    if chars < 500:
        return None
    grams2 = ngrams(clean, 2)
    diversity = len(set(grams2)) / max(1, len(grams2))
    sents = [s.strip() for s in SENT_SPLIT.split(clean) if len(s.strip()) >= 4]
    if len(sents) >= 10:
        lens = [len(s) for s in sents]
        mean = sum(lens) / len(lens)
        var = sum((x - mean) ** 2 for x in lens) / len(lens)
        cv = (math.sqrt(var) / mean) if mean else 0.0
    else:
        cv = None
    grams8 = Counter(ngrams(clean, 8))
    repeated = sum(c - 1 for c in grams8.values() if c > 1)
    repeat_share = repeated / max(1, len(clean))
    per10k = 10000 / chars
    template_density = sum(clean.count(w) for w in TEMPLATE_WORDS) * per10k
    jargon_density = sum(clean.count(w) for w in JARGON_WORDS) * per10k
    # 「最后」裸词多义（「最后出现」「最后四十条」是时间义，非收束套话）：
    # 2026-12-02 逐词复核 31 次命中全为时间义，Gemini 四轮判误报后定此修法——
    # 只计带顿号/逗号的篇章收束用法（「最后，」「最后、」），其余词照旧裸计。
    cliche_hits = sum(clean.count(w) for w in CLICHE_WORDS if w != "最后")
    cliche_hits += clean.count("最后，") + clean.count("最后、")
    cliche_density = cliche_hits * per10k
    certainty_density = sum(clean.count(w) for w in CERTAINTY_WORDS) * per10k
    flagged = []
    for s in sents:
        if any(w in s for w in CERTAINTY_WORDS) and len(flagged) < 5:
            flagged.append(s[:120])
    return {"chars": chars, "diversity": round(diversity, 4),
            "sent_cv": (round(cv, 4) if cv is not None else None),
            "repeat_share": round(repeat_share, 5),
            "template_density": round(template_density, 2),
            "jargon_density": round(jargon_density, 2),
            "cliche_density": round(cliche_density, 2),
            "certainty_density": round(certainty_density, 2),
            "flagged_samples": flagged}


def median(vals):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    mid = len(vals) // 2
    return vals[mid] if len(vals) % 2 else (vals[mid - 1] + vals[mid]) / 2


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now(tz=CST)
    warnings, notes = [], []

    buckets = {}
    mem_dir = HOME / "memory"
    for p in sorted(mem_dir.glob("20*.md")):
        m = DATE_NAME.match(p.name)
        if not m:
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        met = bucket_metrics(text)
        if met:
            buckets[m.group(1)] = met

    all_days = sorted(buckets)
    days = [d for d in all_days if buckets[d]["chars"] >= MIN_JUDGE_CHARS]
    skipped = [d for d in all_days if d not in days]
    result = {"script": "drift_check", "time": now.isoformat(),
              "status": "ok", "warnings": warnings,
              "counts": {"days": len(days), "alarmed": 0},
              "buckets": {d: {k: v for k, v in buckets[d].items()
                              if k != "flagged_samples"} for d in all_days},
              "flagged_samples": [], "note": ""}
    if skipped:
        result["note"] = (f"样本不足未判漂移的天：{'、'.join(skipped)}"
                          f"（截断后 <{MIN_JUDGE_CHARS} 字）；")

    if len(days) < 3:
        result["note"] += (f"基线建立中：可判日志只有 {len(days)} 天（需 ≥3 天才判漂移），"
                           f"本轮只报读数不报警")
    elif days[-1] != all_days[-1]:
        result["note"] += (f"最近一天（{all_days[-1]}）样本不足 {MIN_JUDGE_CHARS} 字，"
                           f"本轮只报读数不判漂移（不回头改判已判过的旧日）")
    else:
        recent_day = days[-1]
        recent = buckets[recent_day]
        base = {k: median([buckets[d][k] for d in days[:-1]])
                for k in ("diversity", "sent_cv", "repeat_share",
                          "template_density", "jargon_density",
                          "cliche_density", "certainty_density")}
        result["baseline"] = base
        result["recent_day"] = recent_day
        alarms = []
        if base["diversity"] and recent["diversity"] < base["diversity"] * 0.8:
            alarms.append(f"用词多样性下跌：{recent_day} 为 {recent['diversity']}，"
                          f"基线中位数 {base['diversity']}（跌幅超 20%）")
        if base["sent_cv"] and recent["sent_cv"] is not None \
                and recent["sent_cv"] < base["sent_cv"] * 0.75:
            alarms.append(f"句长在变均匀：{recent_day} 变异系数 {recent['sent_cv']}，"
                          f"基线 {base['sent_cv']}（跌幅超 25%）")
        if base["repeat_share"] is not None \
                and recent["repeat_share"] > max(base["repeat_share"] * 1.5, 0.01):
            alarms.append(f"整段复读变多：{recent_day} 重复占比 {recent['repeat_share']}，"
                          f"基线 {base['repeat_share']}（涨幅超 50%）")
        if base["cliche_density"] is not None \
                and recent["cliche_density"] > max(base["cliche_density"] * 1.5, 3.0):
            alarms.append(f"思维惰性套话变密：{recent_day} 每万字 {recent['cliche_density']}，"
                          f"基线 {base['cliche_density']}（涨幅超 50%，与工作内容无关，"
                          f"属文风漂移信号）")
        if base["jargon_density"] is not None \
                and recent["jargon_density"] > max(base["jargon_density"] * 3, 15.0):
            alarms.append(f"框架工程词异常溢出：{recent_day} 每万字 {recent['jargon_density']}，"
                          f"基线 {base['jargon_density']}（超 3 倍且绝对值高，"
                          f"单涨本只观察，此为异常线）")
        if base["certainty_density"] is not None \
                and recent["certainty_density"] > max(base["certainty_density"] * 1.5, 5.0):
            alarms.append(f"把话说满的倾向变强：{recent_day} 确定性词每万字 "
                          f"{recent['certainty_density']}，基线 {base['certainty_density']}"
                          f"（涨幅超 50%）——样本已摘出，待送 Gemini 第三方判断")
        if alarms:
            warnings.extend(alarms)
            result["status"] = "warning"
            result["counts"]["alarmed"] = len(alarms)
            result["flagged_samples"] = recent["flagged_samples"]
            result["note"] = ("报警线为初值未校准；脚本只报代理指标，不下幻觉结论——"
                              "主代理须按 AGENTS.md 把样本送 Gemini 做第三方判断")
        else:
            result["note"] = f"{recent_day} 各项指标未越报警线（初值未校准）"

    # 脚本自己的历史账：每轮追加一行读数
    try:
        state = json.loads(STATE_PATH.read_text(encoding="utf-8")) \
            if STATE_PATH.exists() else {"runs": []}
    except (OSError, json.JSONDecodeError):
        state = {"runs": []}
    state["runs"].append({"time": now.isoformat(), "status": result["status"],
                          "days": result["counts"]["days"],
                          "alarmed": result["counts"]["alarmed"]})
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=1),
                          encoding="utf-8")

    base = REPORT_DIR / f"drift_check-{stamp()}"
    md = [f"# drift_check 结果 {now.strftime('%Y-%m-%d %H:%M:%S')} CST", "",
          "```json", json.dumps(result, ensure_ascii=False, indent=1), "```"]
    if warnings:
        md += ["", *[f"- ⚠ {w}" for w in warnings]]
    base.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(
        json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
