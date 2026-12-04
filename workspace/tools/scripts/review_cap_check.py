#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
review_cap_check.py — 「复核记录封顶」规则的机械检出

规则（2026-11-29 用户裁，AGENTS.md 数据生命周期②）：各目标 conclusions.md 里
同一条结论的验证/复核记录只留最近 3 条全文，更早的压成一行摘要。
本脚本只检出不改文件：逐条结论数「全文记录」条数——
    - 行首/行内形如「- 复核记录（第 N 轮…」「- 验证记录（第 N 轮…」
      或内嵌「【验证记录（第 N 轮…」的算一条全文；
    - 「验证记录摘要（…」是已压缩的一行摘要，不算全文。
超过 3 条全文的条目逐个列出（目标、条目标题、全文条数）。
条目切分：有 ### 标题的文件按标题切；没有的按 ## 节内顶格「- 」条目切。
纯 Python 标准库，零 LLM，只报告。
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
GOALS = ["goal", "goal-2", "goal-3", "goal-5", "goal-6", "goal-7"]
CAP = 3
FULL_RE = re.compile(r"(?:验证记录|复核记录)（第\s*\d+\s*轮")


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def split_entries(text: str):
    """返回 [(条目标题, 条目全文)]。"""
    lines = text.splitlines()
    if any(l.startswith("### ") for l in lines):
        entries, title, buf = [], "(文件头)", []
        for l in lines:
            if l.startswith("### "):
                if buf:
                    entries.append((title, "\n".join(buf)))
                title, buf = l[4:].strip(), [l]
            else:
                buf.append(l)
        if buf:
            entries.append((title, "\n".join(buf)))
        return entries
    # 无 ### 标题的文件（目标一/二/六）：条目 = 顶格「- 」行起、到下一顶格
    # 「- 」或 ## 节标题为止；续行都以空格开头，不会以「- 」顶格出现。
    entries, title, buf = [], "(文件头)", []
    for l in lines:
        if l.startswith("## ") or l.startswith("- "):
            if buf:
                entries.append((title, "\n".join(buf)))
            title = (l[3:].strip() if l.startswith("## ")
                     else l[2:60].strip())
            buf = [l]
        else:
            buf.append(l)
    if buf:
        entries.append((title, "\n".join(buf)))
    return entries


def main():
    ap = argparse.ArgumentParser(description="复核记录封顶（>3 条全文）检出")
    ap.add_argument("--dry-run", action="store_true", help="只报告（本脚本本就只报告）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    warnings, flagged = [], []
    rep = [f"# review_cap_check 报告 {now.strftime('%Y-%m-%d %H:%M:%S')}",
           "", f"规则：同一结论全文验证/复核记录 ≤ {CAP} 条（摘要行不算全文）。", ""]
    details = {}
    goals_root = HOME / "workspace" / "goals"

    for g in GOALS:
        p = goals_root / g / "hidden_files" / "conclusions.md"
        if not p.exists():
            rep.append(f"- {g}：无 conclusions.md，跳过")
            details[g] = "missing"
            continue
        entries = split_entries(read_text(p))
        real = [(t, b) for t, b in entries
                if t != "(文件头)" and t not in ("已立", "假设", "验证中", "已废")]
        over = []
        total_records = 0
        for title, body in real:
            n = len(FULL_RE.findall(body))
            total_records += n
            if n > CAP:
                over.append((title[:70], n))
                flagged.append({"goal": g, "entry": title[:70], "full_records": n})
        details[g] = {"entries": len(real), "records": total_records, "over_cap": len(over)}
        if not real:
            warnings.append(f"{g}: conclusions.md 解析出 0 条目")
            rep.append(f"- ⚠ {g}：解析出 0 条目（格式没读懂？）")
            continue
        rep.append(f"- {g}：条目 {len(real)}｜全文记录合计 {total_records}｜超封顶 {len(over)}")
        for t, n in over:
            rep.append(f"  - ← **超封顶**（{n} 条全文）：{t}")
    rep.append("")
    status = "warn" if (warnings or flagged) else "ok"
    data = {"script": "review_cap_check", "time": now.isoformat(), "status": status,
            "warnings": warnings, "counts": {"flagged": len(flagged)}, "flagged": flagged,
            "details": details}
    base = REPORT_DIR / f"review_cap_check-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"status={status} flagged={len(flagged)} warnings={len(warnings)}")
    for f in flagged:
        print(f"  OVER: {f['goal']} 「{f['entry']}」 {f['full_records']} 条")
    return 0


if __name__ == "__main__":
    sys.exit(main())
