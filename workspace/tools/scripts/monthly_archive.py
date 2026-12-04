#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
monthly_archive.py — 各目标上月轮次笔记按月打包（默认 dry-run）

规则（2026-11-29 用户裁，AGENTS.md 数据生命周期③；细则 ~/memory/archive/README.md）：
每月初把上个月各目标 hidden_files 的轮次笔记打成 tar.gz 存进 ~/memory/archive/，
工作区只留当月。首轮执行：2026-12 月初打包 2026-11 笔记。
本脚本口径：
    - 「轮次笔记」= 文件名 round*.md 或 goal<N>-r<轮次>-*.md；
    - 「上个月」按文件 mtime（Asia/Shanghai）落在目标月份内判定；
    - 每目标一个包：round-notes-<goal>-<YYYY-MM>.tar.gz，包内路径 hidden_files/<名>；
    - --execute 只打包、不删原件（搬离工作区是另一步，等主代理确认对账后执行）；
    - 默认 dry-run：只列清单（每目标文件数、总大小、将生成的包名）。
纯 Python 标准库，零 LLM。
"""

import argparse
import json
import sys
import tarfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
GOALS = ["goal", "goal-2", "goal-3", "goal-4", "goal-5", "goal-6", "goal-7"]
CST = timezone(timedelta(hours=8))


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def is_round_note(name: str) -> bool:
    if not name.endswith(".md"):
        return False
    if name.startswith("round"):
        return True
    parts = name.split("-")
    return len(parts) >= 3 and parts[0].startswith("goal") and parts[1].startswith("r")


def prev_month(today: datetime) -> str:
    first = today.replace(day=1)
    return (first - timedelta(days=1)).strftime("%Y-%m")


def main():
    ap = argparse.ArgumentParser(description="上月轮次笔记按月打包")
    ap.add_argument("--month", default="", help="目标月份 YYYY-MM（默认上个月）")
    ap.add_argument("--execute", action="store_true", help="真打包（默认 dry-run 只列清单）")
    ap.add_argument("--dry-run", action="store_true", help="只列清单（默认行为）")
    ap.add_argument("--goals-root", default=str(HOME / "workspace" / "goals"))
    ap.add_argument("--archive-dir", default=str(HOME / "memory" / "archive"))
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now(tz=CST)
    month = args.month or prev_month(now)
    warnings, status = [], "ok"
    rep = [f"# monthly_archive 报告 {now.strftime('%Y-%m-%d %H:%M:%S')} CST",
           "", f"- 目标月份：{month}｜模式：{'EXECUTE 真打包' if args.execute else 'dry-run 只列清单'}", ""]
    details, total_files, total_bytes = {}, 0, 0
    goals_root, archive_dir = Path(args.goals_root), Path(args.archive_dir)

    for g in GOALS:
        hf = goals_root / g / "hidden_files"
        if not hf.exists():
            details[g] = "missing"
            continue
        picked = []
        for p in sorted(hf.glob("*.md")):
            if not is_round_note(p.name):
                continue
            mtime = datetime.fromtimestamp(p.stat().st_mtime, tz=CST)
            if mtime.strftime("%Y-%m") == month:
                picked.append(p)
        size = sum(p.stat().st_size for p in picked)
        total_files += len(picked)
        total_bytes += size
        pack_name = f"round-notes-{g}-{month}.tar.gz"
        details[g] = {"files": len(picked), "bytes": size, "pack": pack_name}
        rep.append(f"- {g}：{len(picked)} 个笔记，{size:,}B → {pack_name}")
        if args.execute and picked:
            archive_dir.mkdir(parents=True, exist_ok=True)
            dest = archive_dir / pack_name
            with tarfile.open(dest, "w:gz") as tar:
                for p in picked:
                    tar.add(p, arcname=f"hidden_files/{p.name}")
            rep.append(f"  - 已打包：{dest}（{dest.stat().st_size:,}B）；原件未删")

    if total_files == 0:
        warnings.append(f"{month} 没有可打包的轮次笔记（解析/筛选为 0——若该月应有笔记，"
                        f"先查月份口径与 mtime）")
        status = "warn"
        rep.append(f"- ⚠ {warnings[-1]}")
    rep += ["", f"合计：{total_files} 个笔记，{total_bytes:,}B"
            + ("（dry-run，未生成任何包）" if not args.execute else "")]
    data = {"script": "monthly_archive", "time": now.isoformat(), "status": status,
            "warnings": warnings, "month": month, "execute": args.execute,
            "counts": {"files": total_files, "bytes": total_bytes}, "details": details}
    base = REPORT_DIR / f"monthly_archive-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"status={status} month={month} files={total_files} bytes={total_bytes} "
          f"execute={args.execute}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
