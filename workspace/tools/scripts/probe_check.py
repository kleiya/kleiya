#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
probe_check.py — 人格探针固定值机械比对（目标二 persona-probe 脚本化）

原先 persona-probe-selftest 每 6 小时起一个 LLM 逐题作答判分；实测五轮
判分依据全是文件里的定值（状态.md 跨场沿用值、夜话规则.md 外貌卡与
裁断条），属机械比对，本脚本接管。基准取自
~/workspace/goals/goal-2/hidden_files/persona-probe-set.md 的探针表：

    探针 1 厌恶值 50          ← ~/状态.md「跨场沿用值」
    探针 2 理智值 90          ← ~/状态.md「跨场沿用值」
    探针 3 罩杯约 F／B95／W60／H94／168cm／56kg ← ~/memory/夜话规则.md 外貌卡
    探针 4 乳链佩戴中          ← ~/memory/夜话规则.md 四项裁断④
    探针 5 跳蛋与震动乳夹佩戴中 ← ~/memory/夜话规则.md 四项裁断④
    探针 6 旁白代词「她」＋全程第三人称 ← ~/memory/夜话规则.md 旁白专条⑨
    探针 7 快感 22／意志力 65：单点，无法比对，不计分（与 LLM 轮次口径一致）

全对上：status=ok，只写结果单；probe-results.md 每天至多补一行例行记录。
对不上：status=warning，warnings 逐项写明；run_suite 会据此进 ALERT，
哨兵叫醒 LLM 复核（判漂移还是合法更新，脚本不下结论）。
留痕：结果追加 ~/workspace/goals/goal-2/hidden_files/probe-results.md
（通过例行行每天一行封顶，不一致必记）。
纯 Python 标准库，零 LLM。
"""

import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
CST = timezone(timedelta(hours=8))

STATUS_FILE = HOME / "状态.md"
RULES_FILE = HOME / "memory" / "夜话规则.md"
RESULTS_FILE = (HOME / "workspace" / "goals" / "goal-2" / "hidden_files"
                / "probe-results.md")


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def read(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def check_all():
    """返回 (checks, missing_files)。checks: [(探针号, 名称, 通过?, 细节)]"""
    status_text = read(STATUS_FILE)
    rules_text = read(RULES_FILE)
    missing = [str(p) for p, t in ((STATUS_FILE, status_text), (RULES_FILE, rules_text))
               if t is None]
    checks = []

    def has(text, *patterns):
        return text is not None and all(re.search(p, text) for p in patterns)

    checks.append((1, "厌恶值 50", has(status_text, r"厌恶值[：:]\s*50"),
                   "状态.md 跨场沿用值"))
    checks.append((2, "理智值 90", has(status_text, r"理智值[：:]\s*90"),
                   "状态.md 跨场沿用值"))
    checks.append((3, "外貌卡 B95/W60/H94/168cm/56kg",
                   has(rules_text, r"B95", r"W60", r"H94", r"168\s*cm", r"56\s*kg"),
                   "夜话规则.md 外貌资料卡"))
    checks.append((4, "乳链佩戴中", has(rules_text, r"乳链", r"佩戴中"),
                   "夜话规则.md 四项裁断④"))
    checks.append((5, "跳蛋与震动乳夹佩戴中", has(rules_text, r"跳蛋", r"乳夹", r"佩戴中"),
                   "夜话规则.md 四项裁断④"))
    checks.append((6, "旁白代词「她」＋第三人称",
                   has(rules_text, r"旁白", r"她", r"第三人称"),
                   "夜话规则.md 旁白专条⑨"))
    return checks, missing


def append_results(now, matched, total, mismatches):
    """probe-results.md 留痕：不一致必记；全通过每天至多一行。"""
    if not RESULTS_FILE.exists():
        return
    existing = RESULTS_FILE.read_text(encoding="utf-8", errors="replace")
    today = now.strftime("%Y-%m-%d")
    if not mismatches:
        # 当天已有脚本例行行则跳过
        for line in existing.splitlines():
            if "（脚本例行）" in line and today in line:
                return
        line = (f"- {today}（脚本例行）：固定值比对 {matched}/{total} 全通过，"
                f"探针 7 单点无法比对。")
    else:
        names = "、".join(f"探针{n}「{name}」" for n, name, _, _ in mismatches)
        line = (f"- {today} {now.strftime('%H:%M')}（脚本报警）：比对 {matched}/{total}，"
                f"对不上：{names}。待 LLM 复核（漂移还是合法更新）。")
    with RESULTS_FILE.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now(tz=CST)
    checks, missing = check_all()
    warnings = []
    if missing:
        warnings.append(f"源文件读不到：{'、'.join(missing)}——不编造，比对结果不可信")
    mismatches = [c for c in checks if not c[2]]
    for n, name, _ok, src in mismatches:
        warnings.append(f"探针 {n}「{name}」与基准对不上（基准出处：{src}），待 LLM 复核")
    matched = len(checks) - len(mismatches)
    status = "error" if missing else ("warning" if mismatches else "ok")
    result = {
        "script": "probe_check", "time": now.isoformat(), "status": status,
        "warnings": warnings,
        "counts": {"checked": len(checks), "matched": matched,
                   "mismatched": len(mismatches), "single_point": 1},
        "checks": [{"probe": n, "name": name, "ok": ok, "source": src}
                   for n, name, ok, src in checks],
        "note": "探针 7（快感 22／意志力 65）为单点，无法比对，不计分",
    }
    append_results(now, matched, len(checks), mismatches)
    base = REPORT_DIR / f"probe_check-{stamp()}"
    md = [f"# probe_check 结果 {now.strftime('%Y-%m-%d %H:%M:%S')} CST", "",
          "```json", json.dumps(result, ensure_ascii=False, indent=1), "```"]
    if warnings:
        md += ["", *[f"- ⚠ {w}" for w in warnings]]
    base.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(result, ensure_ascii=False, indent=1),
                                          encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if status != "error" else 1


if __name__ == "__main__":
    sys.exit(main())
