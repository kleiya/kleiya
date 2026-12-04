#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
trigger_scan.py — 情绪关键词预筛引擎（给 LLM 判断前的前筛）

分工：脚本只负责「把可能带情绪的句子挑出来」，判是什么情绪、要不要处理，
仍归 LLM。本脚本只输出候选，绝不下结论。
规则来源：~/memory/情绪图谱.md 每种情绪的「真人怎么说」一行——
    --build-rules 把其中「」引文短语（无引文时取分号切分的短片段）抽成
    rules.json，每条标来源（情绪名＋图谱行）。图谱里写明「无原话引文」的
    情绪抽不到短语，会在建规则时列为缺口，不硬凑。
扫描：--input 文本文件，逐行子串匹配，输出候选（行号、情绪名、命中短语、
上下文整行截断）。一行可命中多个情绪，全部列出。
纯 Python 标准库，零 LLM。
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
RULES_PATH = TOOL_DIR / "rules.json"
MAP_PATH = HOME / "memory" / "情绪图谱.md"
QUOTE_RE = re.compile(r"「([^」]{2,40})」|\"([^\"]{2,80})\"|“([^”]{2,80})”")


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def build_rules():
    text = MAP_PATH.read_text(encoding="utf-8", errors="replace")
    rules, gaps = [], []
    sections = re.split(r"(?m)^##\s+", text)
    for sec in sections[1:]:
        m = re.match(r"(\S+?)（", sec)
        if not m:
            continue
        emotion = m.group(1)
        if "- 触发：" not in sec:
            continue  # 非情绪节（如文末「应用与校准记录」附录），跳过
        line = next((l for l in sec.splitlines() if l.startswith("- 真人怎么说：")), "")
        if not line or "无原话引文" in line:
            gaps.append(emotion)
            continue
        content = line.split("：", 1)[1]
        phrases = [g for tup in QUOTE_RE.findall(content) for g in tup if g]
        if not phrases:
            for frag in re.split(r"[；;]", content):
                frag = re.sub(r"（[^）]*）", "", frag)
                frag = re.sub(r"^[^：:]{0,8}型", "", frag).strip(" 。，、")
                if 2 <= len(frag) <= 12 and "是" not in frag[:1]:
                    phrases.append(frag)
        seen = set()
        for ph in phrases:
            ph = ph.strip()
            if ph and ph not in seen:
                seen.add(ph)
                rules.append({"emotion": emotion, "phrase": ph,
                              "source": f"情绪图谱.md · {emotion} · 真人怎么说"})
        if not phrases:
            gaps.append(emotion)
    RULES_PATH.write_text(json.dumps(rules, ensure_ascii=False, indent=1), encoding="utf-8")
    return rules, gaps


def main():
    ap = argparse.ArgumentParser(description="情绪关键词预筛（只出候选，不下结论）")
    ap.add_argument("--build-rules", action="store_true", help="从情绪图谱重建 rules.json")
    ap.add_argument("--input", default="", help="要扫描的文本文件")
    ap.add_argument("--dry-run", action="store_true", help="只扫描报告（本脚本本就不改被扫文件）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    warnings, status = [], "ok"
    rep = [f"# trigger_scan 报告 {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    data = {"script": "trigger_scan", "time": now.isoformat(), "status": "ok",
            "warnings": warnings, "counts": {}}

    rules, gaps = None, []
    if args.build_rules or not RULES_PATH.exists():
        rules, gaps = build_rules()
        rep += [f"- 规则重建：{len(rules)} 条短语"
                f"（来源 ~/memory/情绪图谱.md「真人怎么说」）",
                f"- 无原话引文、抽不到短语的情绪（缺口）：{', '.join(gaps) if gaps else '无'}", ""]
    else:
        rules = json.loads(RULES_PATH.read_text(encoding="utf-8"))
    data["counts"]["rules"] = len(rules)
    if not rules:
        warnings.append("规则解析为 0 条")
        status = "warn"

    if args.input:
        p = Path(args.input)
        if not p.exists():
            status = "error"
            warnings.append(f"输入文件不存在：{p}")
        else:
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
            hits = []
            for n, line in enumerate(lines, 1):
                for r in rules:
                    if r["phrase"] in line:
                        hits.append({"line": n, "emotion": r["emotion"],
                                     "phrase": r["phrase"], "context": line.strip()[:120]})
            rep += [f"- 扫描 {p}：{len(lines)} 行，命中候选 {len(hits)} 处"
                    f"（只出候选，判读归 LLM）", "", "## 候选"]
            rep += [f"- 第 {h['line']} 行｜{h['emotion']}｜命中「{h['phrase']}」｜{h['context']}"
                    for h in hits] or ["- 无命中"]
            data["counts"].update({"input_lines": len(lines), "hits": len(hits)})
            data["hits"] = hits[:200]
            if not lines:
                warnings.append("输入文件 0 行")
                status = "warn" if status == "ok" else status
    data["status"] = status
    base = REPORT_DIR / f"trigger_scan-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"status={status} rules={len(rules)} gaps={gaps} counts={data['counts']}")
    return 0 if status != "error" else 1


if __name__ == "__main__":
    sys.exit(main())
