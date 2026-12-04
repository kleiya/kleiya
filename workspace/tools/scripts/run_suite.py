#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_suite.py — 脚本工具包总调度（零 LLM，systemd timer 每 30 分钟跑一遍）

按顺序跑同目录下的子脚本，单个失败/超时（120 秒）不中断全程：
    watchdog → memdiff（只查，绝不 --restore）→ metrics_check →
    review_cap_check → format_lint → answers_diff → silence_calc →
    supervisor（最后，它读前面所有结果单汇总）
产出：
    - status.json：本轮总状态（每项：时间、成败、脚本自报 status、关键数字）。
    - ALERT.txt：有事才存在。大白话条目，只收真故障与真警报——
      任一子脚本运行失败/报错、memdiff 查出被删行 >0、supervisor 汇总报问题。
      review_cap_check / format_lint 的「待处理项」是脚本查出的发现、
      supervisor 的 PENDING 同理，都不算故障，不进 ALERT。
      无事时删除 ALERT.txt（文件不存在 = 一切正常），等主代理/钩子来读。
纯 Python 标准库，零 LLM。
"""

import glob
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
REPORT_DIR = TOOL_DIR / "reports"
STATUS_FILE = TOOL_DIR / "status.json"
ALERT_FILE = TOOL_DIR / "ALERT.txt"
TIMEOUT = 120

# (脚本文件名, 结果单里的 script 名, 大白话称呼)
SUITE = [
    ("watchdog.py", "watchdog", "看门狗"),
    ("memdiff.py", "memdiff", "记忆文件比对"),
    ("metrics_check.py", "metrics_check", "各目标数字对账"),
    ("review_cap_check.py", "review_cap_check", "复核记录封顶检查"),
    ("format_lint.py", "format_lint", "格式检查"),
    ("answers_diff.py", "answers_diff", "答题空间答案比对"),
    ("silence_calc.py", "silence_calc", "静默时长计算"),
    ("probe_check.py", "probe_check", "人格探针比对"),
    ("drift_check.py", "drift_check", "输出漂移检查"),
    ("supervisor.py", "supervisor", "总管汇总"),
]


def latest_sheet(name: str):
    files = sorted(glob.glob(str(REPORT_DIR / f"{name}-*.json")))
    if not files:
        return None
    try:
        return json.loads(Path(files[-1]).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def main():
    now = datetime.now()
    items, alerts = {}, []

    for fname, name, label in SUITE:
        started = datetime.now()
        entry = {"time": started.isoformat(), "ok": False, "rc": None,
                 "status": None, "counts": None, "note": ""}
        try:
            r = subprocess.run([sys.executable, str(TOOL_DIR / fname)],
                               capture_output=True, text=True, timeout=TIMEOUT,
                               cwd=str(TOOL_DIR))
            entry["rc"] = r.returncode
            tail = (r.stdout or "").strip().splitlines()
            entry["note"] = tail[0][:120] if tail else ""
            if r.returncode != 0:
                err = (r.stderr or "").strip().splitlines()
                alerts.append(f"{label}（{name}）：运行失败，退出码 {r.returncode}"
                              + (f"；报错：{err[-1][:100]}" if err else ""))
        except subprocess.TimeoutExpired:
            entry["note"] = f"超时 {TIMEOUT} 秒被中止"
            alerts.append(f"{label}（{name}）：跑了 {TIMEOUT} 秒没跑完，已中止")
        except OSError as e:
            entry["note"] = f"启动失败：{e}"
            alerts.append(f"{label}（{name}）：启动失败（{e}）")

        sheet = latest_sheet(name)
        if sheet is not None:
            entry["status"] = sheet.get("status")
            entry["counts"] = sheet.get("counts")
            entry["sheet_time"] = sheet.get("time")
            if entry["rc"] == 0 and entry["status"] != "error":
                entry["ok"] = True
            if entry["status"] == "error":
                alerts.append(f"{label}（{name}）：最近一次运行报错"
                              f"（{(sheet.get('warnings') or [''])[0][:80]}）")
        elif entry["rc"] == 0:
            alerts.append(f"{label}（{name}）：跑完但没找到结果单，可能没写成")
        items[name] = entry

    # memdiff 专项：查出被删行就是警报（只报不动手，恢复等主代理确认）
    md = items.get("memdiff", {})
    deleted = ((md.get("counts") or {}).get("deleted"))
    if isinstance(deleted, int) and deleted > 0:
        added = (md.get("counts") or {}).get("added")
        alerts.append(f"记忆文件比对（memdiff）：最新备份里有 {deleted} 行在现在的 "
                      f"MEMORY.md 里找不到（像是被删掉了；同期新增 {added} 行）。"
                      f"脚本只报告、没有动手补，等主代理确认")

    # probe_check 专项：固定值对不上就是警报（脚本不下结论，等 LLM 复核漂移还是合法更新）
    pc = items.get("probe_check", {})
    mismatched = ((pc.get("counts") or {}).get("mismatched"))
    if isinstance(mismatched, int) and mismatched > 0:
        alerts.append(f"人格探针比对（probe_check）：{mismatched} 项固定值与基准对不上，"
                      f"细节看 probe_check 最新结果单，等 LLM 复核是漂移还是合法更新")

    # drift_check 专项：漂移指标越线就是警报（用户 2026-12-01 亲命）——
    # 脚本只报代理指标，哨兵叫醒主代理后由主代理送 Gemini 做第三方判断
    dc = items.get("drift_check", {})
    alarmed = ((dc.get("counts") or {}).get("alarmed"))
    if isinstance(alarmed, int) and alarmed > 0:
        sheet = latest_sheet("drift_check") or {}
        first = (sheet.get("warnings") or [""])[0][:90]
        alerts.append(f"输出漂移检查（drift_check）：{alarmed} 项指标越线——{first}。"
                      f"等主代理把样本送 Gemini 做第三方判断")

    # supervisor 专项：汇总报了问题（warnings）才进 ALERT；PENDING 不进
    sup = latest_sheet("supervisor")
    if sup is not None:
        problems = sup.get("warnings") or []
        if problems:
            alerts.append(f"总管汇总（supervisor）：发现 {len(problems)} 个问题——"
                          + "；".join(p[:90] for p in problems))

    STATUS_FILE.write_text(json.dumps(
        {"suite_time": now.isoformat(), "items": items, "alerts": alerts},
        ensure_ascii=False, indent=1), encoding="utf-8")

    if alerts:
        lines = [f"脚本工具包报警 {now.strftime('%Y-%m-%d %H:%M:%S')}（本机 UTC）", ""]
        lines += [f"- {a}" for a in alerts]
        ALERT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    else:
        ALERT_FILE.unlink(missing_ok=True)

    print(f"suite done: {sum(1 for i in items.values() if i['ok'])}/{len(items)} ok, "
          f"alerts={len(alerts)}")
    for a in alerts:
        print("  ALERT:", a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
