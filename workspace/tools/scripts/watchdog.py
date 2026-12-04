#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
watchdog.py — systemd 定时器看门狗（脚本版）

背景：本机换代会清掉 /etc 下的 systemd unit，memory-maintain.timer 已三度
静默死亡。原先靠每小时一个 LLM 任务（memory-timer-watchdog）查活、重装——
查 `systemctl is-active` 加跑一个 install.sh 是纯机械活，本脚本接管。
行为：逐个查 TIMERS 里的 timer 是否 active；不活且有登记的安装脚本时，
跑安装脚本并复查。--dry-run 只查不装。
结果：每轮写 reports/watchdog-<时间戳>.md + .json，并往 watchdog.log 追加一行。
扩展：要多查 timer，往 TIMERS / INSTALLERS 两个常量里加即可。
纯 Python 标准库，零 LLM。
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
LOG_FILE = TOOL_DIR / "watchdog.log"

# ---- 监控清单（扩展点：将来查多个 timer 改这里） ----
# 两个 timer 互相看门：本脚本由 framework-scripts.timer 触发的 suite 调用，
# 查到 memory-maintain.timer 死了能跑它的 install.sh 修；framework-scripts.timer
# 自己死了本脚本没机会跑，由它对应的 install.sh 在此登记、供 suite 恢复，
# 再往外还有 LLM 看门狗 cron 兜底（主代理管，本脚本只登记链条）。
TIMERS = ["memory-maintain.timer", "framework-scripts.timer"]
INSTALLERS = {
    "memory-maintain.timer": HOME / "workspace" / "tools" / "memory-maintain" / "install.sh",
    "framework-scripts.timer": HOME / "workspace" / "tools" / "scripts" / "install.sh",
}


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def is_active(timer: str) -> tuple[bool, str]:
    try:
        r = subprocess.run(["systemctl", "is-active", timer],
                           capture_output=True, text=True, timeout=30)
        return r.stdout.strip() == "active", (r.stdout.strip() or r.stderr.strip())
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, f"systemctl 调用失败：{e}"


def next_trigger(timer: str) -> str:
    try:
        r = subprocess.run(["systemctl", "list-timers", timer, "--no-pager"],
                           capture_output=True, text=True, timeout=30)
        for line in r.stdout.splitlines():
            if timer in line:
                return line.strip()[:110]
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ""


def main():
    ap = argparse.ArgumentParser(description="systemd timer 看门狗")
    ap.add_argument("--dry-run", action="store_true", help="只查活，不重装")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    warnings, status = [], "ok"
    rep = [f"# watchdog 报告 {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    details = {}

    for timer in TIMERS:
        active, raw = is_active(timer)
        entry = {"was_active": active, "repaired": False, "now_active": active}
        if active:
            rep.append(f"- {timer}：active ✓（{next_trigger(timer)}）")
        else:
            warnings.append(f"{timer} 不活（is-active={raw}）")
            rep.append(f"- ⚠ {timer}：不活（is-active={raw}）")
            installer = INSTALLERS.get(timer)
            if args.dry_run:
                rep.append("  - dry-run：未执行重装。")
            elif installer and installer.exists():
                r = subprocess.run(["sh", str(installer)], capture_output=True, text=True, timeout=120)
                entry["repaired"] = True
                entry["install_rc"] = r.returncode
                again, raw2 = is_active(timer)
                entry["now_active"] = again
                if again:
                    rep.append(f"  - 已跑 {installer.name} 重装并复查：active ✓（{next_trigger(timer)}）")
                else:
                    status = "error"
                    warnings.append(f"{timer} 重装后仍不活（is-active={raw2}，install rc={r.returncode}）")
                    rep.append(f"  - ⚠ 重装后仍不活（is-active={raw2}）")
            else:
                status = "warn"
                rep.append("  - 无登记的安装脚本，只能报警。")
        details[timer] = entry

    if status == "ok" and warnings:
        status = "warn"
    data = {"script": "watchdog", "time": now.isoformat(), "status": status,
            "warnings": warnings, "counts": {"timers": len(TIMERS),
            "active": sum(1 for d in details.values() if d["now_active"])},
            "details": details}
    base = REPORT_DIR / f"watchdog-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(f"{now.strftime('%Y-%m-%d %H:%M:%S')} status={status} "
                + "; ".join(f"{t}:{'active' if d['now_active'] else 'DOWN'}"
                            f"{'(repaired)' if d['repaired'] else ''}" for t, d in details.items())
                + "\n")
    print(f"status={status} timers={details}")
    return 0 if status != "error" else 1


if __name__ == "__main__":
    sys.exit(main())
