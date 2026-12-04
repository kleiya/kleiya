#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
metrics_check.py — 各目标「结论计数」与「checkpoint 登记指标」对账

背景：长跑期间记账事故反复出现（指标行抄错、叙事与指标行对不上、交接丢失），
memory_maintain.py 已校验 checkpoint↔digest，本脚本补上另一半：
conclusions.md 里按节实数数出来的四态计数 vs checkpoint.md 里登记的指标行。
做法：
    - conclusions：按 ## 节（已立/假设/验证中/已废）切分，节内条目计数
      （有 ### 条目标题按标题数，没有按顶格「- 」条目数）；另数带「复发降级」
      标记的条目数作参考。
    - checkpoint：逐行宽容提取指标——带标签式（假设 X｜验证中 Y｜…，含
      「假设总数」「复发次数」变体）或裸数字式（指标行区的 A｜B｜C｜D｜E），
      取文件里最后一个能凑齐四态的行。
    - 逐目标比对，不一致逐项列差在哪；文件缺失、解析不出都明说，不猜。
只报告，不改任何文件。纯 Python 标准库，零 LLM。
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
# 按设计跳过：goal-7 是框架改进目标，checkpoint 只记落地/回测进度，没有四态
# 指标行——不是缺失、不是解析失败，明确排除出对账名单，免得长期误报。
SKIP_BY_DESIGN = {"goal-7"}
STATES = ["假设", "验证中", "已立", "已废"]
LABEL_RE = re.compile(r"(假设|验证中|已立|已废|复发)(?:总数|次数)?\s*(\d+)")
BARE_RE = re.compile(r"(\d+)｜(\d+)｜(\d+)｜(\d+)｜(\d+)")


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def read_text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def count_conclusions(text: str):
    """返回 (counts dict, 复发标记数, 总条目数)。解析不出节返回 None。"""
    sections, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+)", line)
        if m:
            cur = m.group(1).strip()
            sections.setdefault(cur, [])
            continue
        if cur is not None:
            sections[cur].append(line)
    counts, total = {}, 0
    for st in STATES:
        body = None
        for name, lines in sections.items():
            if name == st or name.startswith(st + "（") or name.startswith(st + "("):
                body = lines
                break
        if body is None:
            counts[st] = None
            continue
        heads = sum(1 for l in body if l.startswith("### "))
        bullets = sum(1 for l in body if l.startswith("- "))
        counts[st] = heads if heads else bullets
        total += counts[st]
    recur = len(re.findall(r"复发降级", text))
    return counts, recur, total


def extract_checkpoint_metric(text: str):
    """取最后一个能凑齐四态的指标行。返回 (dict, 行号, 原行片段) 或 (None, -1, '')。"""
    best = None
    in_metric_zone = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            in_metric_zone = "指标行" in line
        found = {}
        for label, num in LABEL_RE.findall(line):
            found[label] = int(num)
        if len([k for k in STATES if k in found]) >= 4:
            best = (found, n, line.strip()[:100])
            continue
        m = BARE_RE.search(line)
        if m and (in_metric_zone or re.match(r"^-\s", line)):
            vals = [int(x) for x in m.groups()]
            cand = dict(zip(STATES + ["复发"], vals))
            best = (cand, n, line.strip()[:100])
    return best if best else (None, -1, "")


def main():
    ap = argparse.ArgumentParser(description="conclusions 计数 vs checkpoint 指标对账")
    ap.add_argument("--dry-run", action="store_true", help="只报告（本脚本本就只报告）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    warnings, problems = [], []
    rep = [f"# metrics_check 报告 {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    details = {}
    goals_root = HOME / "workspace" / "goals"

    for g in GOALS:
        hf = goals_root / g / "hidden_files"
        conc_p, ck_p = hf / "conclusions.md", hf / "checkpoint.md"
        d = {}
        rep.append(f"## {g}")
        if g in SKIP_BY_DESIGN:
            rep.append("- goal-7 按设计跳过：本目标不记四态指标，不参与对账")
            details[g] = {"skipped": "by_design_no_metric_line"}
            rep.append("")
            continue
        conc_counts = None
        if not conc_p.exists():
            rep.append("- conclusions.md：不存在（本目标不用结论集记账），跳过")
            d["conclusions"] = "missing"
        else:
            conc_counts, recur, total = count_conclusions(read_text(conc_p))
            d["conclusions"] = conc_counts
            d["recur_marked"] = recur
            if total == 0:
                warnings.append(f"{g}: conclusions.md 解析出 0 条目")
                rep.append("- ⚠ conclusions.md 解析出 0 条目（格式没读懂？）")
            else:
                rep.append(f"- conclusions 实数：{'｜'.join(f'{s} {conc_counts[s]}' for s in STATES)}"
                           f"（复发降级标记 {recur} 处）")
        ck_metric = None
        if not ck_p.exists():
            rep.append("- checkpoint.md：不存在，跳过")
            d["checkpoint"] = "missing"
        else:
            ck_metric, lineno, snippet = extract_checkpoint_metric(read_text(ck_p))
            d["checkpoint"] = ck_metric
            if ck_metric is None:
                warnings.append(f"{g}: checkpoint.md 没找到能凑齐四态的指标行")
                rep.append("- ⚠ checkpoint.md：没找到能凑齐四态的指标行（解析失败，明说）")
            else:
                rep.append(f"- checkpoint 登记（第 {lineno} 行）："
                           f"{'｜'.join(f'{s} {ck_metric[s]}' for s in STATES if s in ck_metric)}"
                           + (f"｜复发 {ck_metric['复发']}" if "复发" in ck_metric else "")
                           + f"｜原行：{snippet}")
        if conc_counts and ck_metric:
            diffs = [f"{s}：conclusions {conc_counts[s]} vs checkpoint {ck_metric.get(s)}"
                     for s in STATES if conc_counts[s] is not None and ck_metric.get(s) is not None
                     and conc_counts[s] != ck_metric[s]]
            if diffs:
                problems += [f"{g} {x}" for x in diffs]
                rep += [f"- ← **不一致**：{x}" for x in diffs]
            else:
                rep.append("- 对账：一致 ✓")
        rep.append("")
        details[g] = d

    status = "warn" if (warnings or problems) else "ok"
    data = {"script": "metrics_check", "time": now.isoformat(), "status": status,
            "warnings": warnings, "problems": problems,
            "counts": {"goals": len(GOALS), "mismatches": len(problems),
                       "skipped_by_design": sorted(SKIP_BY_DESIGN)}, "details": details}
    base = REPORT_DIR / f"metrics_check-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"status={status} mismatches={len(problems)} warnings={len(warnings)}")
    for p in problems:
        print("  MISMATCH:", p)
    for w in warnings:
        print("  WARN:", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
