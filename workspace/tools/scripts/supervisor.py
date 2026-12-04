#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
supervisor.py — 脚本工具包总管（健康汇总）

读 ~/workspace/tools/scripts/reports/ 里每个脚本最近一次的 .json 结果单，
对照 EXPECTED 里的最长未运行间隔检查：
    - 没有运行记录 → 问题；
    - 超期没跑 → 问题；
    - status=error → 问题；
    - 结果单带 warnings（含「解析 0 条」类）→ 问题；
    - status=warn 但无 warnings（如 metrics_check 查出对账不一致）→ 记为
      「待处理项」：那是脚本在干活报出的发现，不是脚本故障，单列不混进故障。
全部无问题时结果单只写一行「全正常」；有问题时逐项汇总。
trigger_scan 是按需工具（无固定节奏），只报最近运行、不判超期。
纯 Python 标准库，零 LLM，只读各结果单 + 写自己的结果单。
"""

import argparse
import glob
import json
import sys
from datetime import datetime
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
REPORT_DIR = TOOL_DIR / "reports"

# 脚本名 → 最长未运行间隔（小时）；None = 按需运行，不判超期
EXPECTED = {
    "memdiff": 3,            # 跟 memory-edit-watcher 的小时节奏对齐
    "watchdog": 3,           # 跟 memory-timer-watchdog 的小时节奏对齐
    "silence_calc": 3,       # 跟 abandon-check-hourly 的小时节奏对齐
    "metrics_check": 30,
    "review_cap_check": 30,
    "format_lint": 30,
    "monthly_archive": 24 * 35,
    "answers_diff": 30,
    "trigger_scan": None,
}


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def latest_sheet(name: str):
    files = sorted(glob.glob(str(REPORT_DIR / f"{name}-*.json")))
    if not files:
        return None, None
    p = Path(files[-1])
    try:
        return p, json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return p, None


def main():
    ap = argparse.ArgumentParser(description="脚本工具包健康汇总")
    ap.add_argument("--dry-run", action="store_true", help="只汇总（本脚本本就只汇总）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    problems, pendings, lines = [], [], []
    details = {}
    for name, max_age in EXPECTED.items():
        p, sheet = latest_sheet(name)
        if sheet is None:
            problems.append(f"{name}：无运行记录（或结果单读不出）")
            details[name] = "missing"
            continue
        try:
            t = datetime.fromisoformat(sheet.get("time", ""))
            age_h = (now - t.replace(tzinfo=None)).total_seconds() / 3600.0
        except ValueError:
            age_h = None
        st = sheet.get("status", "?")
        warns = sheet.get("warnings", [])
        details[name] = {"last": sheet.get("time"), "age_hours": None if age_h is None
                         else round(age_h, 1), "status": st, "warnings": len(warns)}
        tag = f"{name}：最近 {sheet.get('time', '?')}（{details[name]['age_hours']} 小时前），status={st}"
        if max_age is not None and age_h is not None and age_h > max_age:
            problems.append(f"{name}：超期 {age_h:.1f} 小时未跑（上限 {max_age} 小时）")
        if st == "error":
            problems.append(f"{name}：最近一次运行报错")
        if warns:
            problems.append(f"{name}：最近一次运行带 {len(warns)} 条警告（{warns[0][:60]}…）")
        if st == "warn" and not warns:
            pendings.append(f"{name}：有待处理项（脚本查出的发现，非故障）")
        lines.append("- " + tag)

    healthy = not problems
    rep = [f"# supervisor 健康报告 {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    if healthy and not pendings:
        rep.append("全正常")
    else:
        if problems:
            rep += ["## 问题"] + [f"- ⚠ {x}" for x in problems] + [""]
        if pendings:
            rep += ["## 待处理项（脚本发现，非故障）"] + [f"- {x}" for x in pendings] + [""]
        rep += ["## 各脚本最近运行", *lines]
    data = {"script": "supervisor", "time": now.isoformat(),
            "status": "ok" if healthy else "warn",
            "warnings": problems, "pendings": pendings,
            "counts": {"scripts": len(EXPECTED), "problems": len(problems),
                       "pendings": len(pendings)},
            "details": details}
    base = REPORT_DIR / f"supervisor-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("全正常" if healthy and not pendings else
          f"status={'warn' if problems else 'ok'} problems={len(problems)} pendings={len(pendings)}")
    for x in problems:
        print("  PROBLEM:", x)
    for x in pendings:
        print("  PENDING:", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
