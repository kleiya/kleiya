#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
answers_diff.py — 答题空间答案 vs 校准日志比对

数据来源（2026-11-30 调查结论）：答题空间（slug da-ti-kong-jian）的数据在磁盘上
有可读副本——~/workspace/ts-spaces/da-ti-kong-jian/app.db（SQLite，只读打开）：
    questions(id, code, goal, body, created_at)
    answers(question_id, choice, note, answered_at)   choice ∈ yes/no
脚本做三件事：
    1. 快照：题目总数、已答/未答（未答逐个列 code）；
    2. 与 ~/workspace/goals/goal/hidden_files/calibration-log.md 对照：
       按结论简称/H 编号/情绪名宽容匹配已答题与日志明细行，比对真人判定
       （yes↔同意/对、no↔不同意），对不上的列为「需人工核对」；
       并从日志明细逐行重算一致率，与日志头部「累计」行自称数字核对；
    3. 新答/改答检出：与上次运行存下的 state（answers_diff_state.json）比对，
       新出现的答案、choice/note 变了的，各列一份。首跑只建基线、明说无历史可比。
也留 JSON 输入接口：--answers-json 文件（[{code, goal, choice, note, answered_at}]），
DB 不可用时由主代理喂数据。DB 与 JSON 都没有 → 报错明说缺口，不假装查过。
纯 Python 标准库，零 LLM，只报告（state 文件除外，那是脚本自己的账）。
"""

import argparse
import hashlib
import json
import re
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
DB_PATH = HOME / "workspace" / "ts-spaces" / "da-ti-kong-jian" / "app.db"
QUOTE_RE = re.compile(r"「([^」]{2,30})」")
LOG_PATH = HOME / "workspace" / "goals" / "goal" / "hidden_files" / "calibration-log.md"
STATE_PATH = TOOL_DIR / "answers_diff_state.json"


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def load_from_db():
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    rows = con.execute(
        "SELECT q.code, q.goal, q.body, a.choice, a.note, a.answered_at "
        "FROM questions q LEFT JOIN answers a ON a.question_id = q.id ORDER BY q.id").fetchall()
    con.close()
    return [{"code": c, "goal": g, "body": b, "choice": ch, "note": nt, "answered_at": at}
            for c, g, b, ch, nt, at in rows]


def parse_log(text: str):
    """解析 calibration-log 明细行与累计行。"""
    details = []
    for line in text.splitlines():
        m = re.match(r"^-\s+(20\d{2}-\d{2}-\d{2})\s+[^｜]*｜([^｜]+)｜([^｜]+)｜([^｜]+)｜"
                     r"自判：([^｜]*)｜真人：([^｜]*)｜(.*)$", line)
        if m:
            details.append({"date": m.group(1), "goal": m.group(2).strip(),
                            "name": m.group(3).strip(), "human": m.group(6).strip(),
                            "verdict": m.group(7).strip()})
    total_line = {}
    m = re.search(r"总数\s*(\d+)｜自判对照\s*(\d+)｜一致\s*(\d+)｜不一致\s*(\d+)"
                  r"｜一致率\s*([\d.]+)%", text)
    if m:
        total_line = {"total": int(m.group(1)), "compared": int(m.group(2)),
                      "agree": int(m.group(3)), "disagree": int(m.group(4)),
                      "rate": float(m.group(5))}
    return details, total_line


def _norm(s: str) -> str:
    return re.sub(r"[「」『』“”\"'’\s]", "", s)


def match_log(q, details):
    """把一道已答题宽容匹配到日志明细行，返回行或 None。
    匹配键（依次）：结论名（去标点后前缀互含）、H 编号、两字母测试代号、
    body 里「」引文短语与日志简称互含。题面被人话改写且不带任何代号时
    匹配不到——如实列为未对应，不硬凑。"""
    body = q.get("body") or ""
    m = re.search(r"结论：([^—\n]{2,40})", body)
    name = _norm(m.group(1)) if m else ""
    hcode = re.search(r"H(\d{1,3})", body)
    codes = set(re.findall(r"(?<![A-Za-z])[A-Z]{2}(?![A-Za-z])", body))
    quoted = [x for x in QUOTE_RE.findall(body) if len(x) >= 3]
    for d in details:
        ln = _norm(d["name"])
        if name and len(name) >= 4 and (ln.startswith(name[:8]) or name.startswith(ln[:8])):
            return d
        if hcode and d["name"].startswith(f"H{hcode.group(1)}"):
            return d
        if any(d["name"].startswith(c) for c in codes):
            return d
        if any(x in d["name"] or d["name"].split(" ")[0] in x for x in quoted):
            return d
        if d["name"] and len(d["name"]) >= 2 and d["name"] in body:
            return d
    return None


def main():
    ap = argparse.ArgumentParser(description="答题空间答案 vs 校准日志比对")
    ap.add_argument("--answers-json", default="", help="用 JSON 文件喂答案（代替读 DB）")
    ap.add_argument("--dry-run", action="store_true", help="不更新 state（默认会更新）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    warnings, status = [], "ok"
    rep = [f"# answers_diff 报告 {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]

    questions, source = None, ""
    if args.answers_json:
        try:
            questions = json.loads(Path(args.answers_json).read_text(encoding="utf-8"))
            source = f"JSON 输入 {args.answers_json}"
        except (OSError, json.JSONDecodeError) as e:
            status = "error"
            warnings.append(f"JSON 输入读失败：{e}")
    elif DB_PATH.exists():
        try:
            questions = load_from_db()
            source = f"答题空间 app.db（{DB_PATH}，只读）"
        except sqlite3.Error as e:
            status = "error"
            warnings.append(f"app.db 读取失败：{e}")
    else:
        status = "error"
        warnings.append(f"数据缺口：{DB_PATH} 不存在，也未提供 --answers-json——未查，不假装")

    data = {"script": "answers_diff", "time": now.isoformat(), "status": status,
            "warnings": warnings, "counts": {}}
    if questions is not None:
        answered = [q for q in questions if q.get("choice")]
        unanswered = [q["code"] for q in questions if not q.get("choice")]
        rep += [f"- 数据来源：{source}",
                f"- 题目 {len(questions)}｜已答 {len(answered)}｜未答 {len(unanswered)}"
                + (f"（{', '.join(unanswered)}）" if unanswered else ""), ""]
        if not answered:
            warnings.append("已答解析为 0 条")
            status = "warn" if status == "ok" else status

        # ---- 与 calibration-log 对照 ----
        details, total_line = parse_log(
            LOG_PATH.read_text(encoding="utf-8", errors="replace") if LOG_PATH.exists() else "")
        compared_lines = [d for d in details if "无自判对照" not in d["verdict"]]
        # 头部口径（按 calibration-log 累计行实证，判定级计数）：agree = 主判定
        # 一致的行数（含「主结论一致」）；disagree = 主判定不一致行数 + 附带问
        # 不一致行数（BO 行同时计入 agree 与 disagree）；compared = agree+disagree。
        agree = [d for d in compared_lines
                 if d["verdict"].startswith(("一致", "主结论一致"))]
        disagree = ([d for d in compared_lines if d["verdict"].startswith("不一致")]
                    + [d for d in compared_lines if "附带问不一致" in d["verdict"]])
        compared = len(agree) + len(disagree)
        nocal = [d for d in details if "无自判对照" in d["verdict"]]
        rate = round(100.0 * len(agree) / compared, 1) if compared else None
        rep += ["## 与 calibration-log 对照",
                f"- 日志明细 {len(details)} 行｜有自判对照 {len(compared_lines)} 行"
                f"（判定级对照 {compared}：一致 {len(agree)}、不一致 {len(disagree)}）"
                f"｜无自判对照 {len(nocal)}",
                f"- 明细重算一致率：{rate}%（对照 {compared}）"]
        if total_line:
            ok = (total_line["total"] == len(details) and total_line["compared"] == compared
                  and total_line["agree"] == len(agree)
                  and total_line["disagree"] == len(disagree))
            rep.append(f"- 日志头部自称：对照 {total_line['compared']}｜一致 {total_line['agree']}"
                       f"｜不一致 {total_line['disagree']}｜{total_line['rate']}% → "
                       + ("与明细重算一致 ✓" if ok else "← **与明细重算对不上**"))
            if not ok:
                warnings.append("calibration-log 头部累计与明细重算不一致")
                status = "warn" if status == "ok" else status
        conflicts, unmatched = [], []
        for q in answered:
            d = match_log(q, details)
            if d is None:
                unmatched.append(q["code"])
                continue
            human_yes = d["human"].startswith(("同意", "对", "Yes", "yes"))
            human_no = d["human"].startswith(("不同意", "不对"))
            if (q["choice"] == "yes" and human_no) or (q["choice"] == "no" and human_yes):
                conflicts.append((q["code"], q["choice"], d["name"], d["human"]))
        rep.append(f"- 已答题匹配到日志明细：{len(answered) - len(unmatched)}/{len(answered)}")
        if unmatched:
            rep.append(f"- 未能自动对应日志的已答题（需人工）：{', '.join(unmatched)}")
        rep += ["", "## 判定冲突（DB 答案与日志真人判定方向相反，需人工核对）"]
        rep += [f"- {c}：DB={ch}，日志「{n}」真人：{h}" for c, ch, n, h in conflicts] or ["- 无"]

        # ---- 新答/改答（对 state） ----
        cur_state = {q["code"]: {"choice": q["choice"],
                                 "hash": hashlib.md5(
                                     f"{q['choice']}|{q.get('note') or ''}".encode()).hexdigest(),
                                 "answered_at": q.get("answered_at")}
                     for q in answered}
        old_state = {}
        if STATE_PATH.exists():
            try:
                old_state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                old_state = {}
        rep += ["", "## 新答 / 改答（对上次运行基线）"]
        if not old_state:
            rep.append(f"- 首跑：基线建立（{len(cur_state)} 条已答），无历史可比，不判新答/改答。")
        else:
            new_a = [c for c in cur_state if c not in old_state]
            chg_a = [c for c in cur_state if c in old_state
                     and cur_state[c]["hash"] != old_state[c]["hash"]]
            rep += [f"- 新答：{', '.join(new_a) if new_a else '无'}",
                    f"- 改答：{', '.join(chg_a) if chg_a else '无'}"]
            data["new_answers"], data["changed_answers"] = new_a, chg_a
        if not args.dry_run:
            STATE_PATH.write_text(json.dumps(cur_state, ensure_ascii=False, indent=1),
                                  encoding="utf-8")
        data["counts"] = {"questions": len(questions), "answered": len(answered),
                          "unanswered": len(unanswered), "log_details": len(details),
                          "log_compared": compared, "log_rate": rate,
                          "conflicts": len(conflicts), "unmatched": len(unmatched)}
    if warnings:
        rep += ["", *[f"- ⚠ {w}" for w in warnings]]
    if status == "ok" and warnings:
        status = "warn"
    data["status"] = status
    base = REPORT_DIR / f"answers_diff-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"status={status} counts={data['counts']} warnings={warnings}")
    return 0 if status != "error" else 1


if __name__ == "__main__":
    sys.exit(main())
