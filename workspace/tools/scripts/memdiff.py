#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
memdiff.py — MEMORY.md 与最新备份包的逐行比对（+ 可选恢复被删行）

用途：后台自改进进程曾多次静默删改 ~/MEMORY.md（2026-11-29 六起，
见 goal-7 q04-trace-report.md）。原先靠每小时一个 LLM 任务（memory-edit-watcher）
逐行比对、补回被删行——这是纯机械活，本脚本接管：
    1. 取 ~/workspace/tools/memory-maintain/backups/ 里最新的 memory-*.tar.gz，
       读出包内 MEMORY.md，与当前 ~/MEMORY.md 逐行比对；
    2. 列出「被删的行」（备份有、当前无）与「新增的行」（当前有、备份无）；
    3. --restore 时把被删行按原位置附近补回。只补删、永不删新增行
       （新增行可能是合法新记，只能列明、由人处置——Q-04 裁断 ② 口径）。
默认 dry-run（只报告）。--restore 动手前先把当前文件复制一份到 reports/ 留底。
纯 Python 标准库，零 LLM。结果单写 reports/memdiff-<时间戳>.md + .json。
"""

import argparse
import difflib
import json
import shutil
import sys
import tarfile
from datetime import datetime
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]  # ~/workspace/tools/scripts → ~
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
BACKUP_DIR = HOME / "workspace" / "tools" / "memory-maintain" / "backups"
DEFAULT_CURRENT = HOME / "MEMORY.md"


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def latest_backup() -> Path | None:
    # 按文件 mtime 取最新，不按文件名排序：backups/ 里曾混入建包期工人手工跑出的
    # CST 命名测试包（memory-20261129-181031/181132/183415，内含 82/83 行旧 MEMORY.md），
    # 文件名排序会误取它们当最新基线（2026-11-30 02:09 一轮即因此误报 deleted=1/added=20；
    # 真实基线应为 01:50 定时包 175003，added=1/deleted=0）。见 goal-7 round19 笔记。
    packs = BACKUP_DIR.glob("memory-*.tar.gz")
    return max(packs, key=lambda p: (p.stat().st_mtime, p.name), default=None)


def read_backup_memory(pack: Path) -> list[str] | None:
    with tarfile.open(pack, "r:gz") as tar:
        for m in tar.getmembers():
            if m.name.rstrip("/").endswith("MEMORY.md") and "archive" not in m.name:
                f = tar.extractfile(m)
                if f:
                    return f.read().decode("utf-8", errors="replace").splitlines()
    return None


def diff_lines(backup_lines, current_lines):
    """返回 (deleted, added, opcodes)。
    deleted: [(备份行号1起, 行内容)]；added: [(当前行号1起, 行内容)]。
    以备份为 a、当前为 b：delete/replace 的 a 侧 = 被删；insert/replace 的 b 侧 = 新增。"""
    sm = difflib.SequenceMatcher(a=backup_lines, b=current_lines, autojunk=False)
    deleted, added = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ("delete", "replace"):
            deleted += [(i + 1, backup_lines[i]) for i in range(i1, i2)]
        if tag in ("insert", "replace"):
            added += [(j + 1, current_lines[j]) for j in range(j1, j2)]
    return deleted, added, sm.get_opcodes()


def restore_lines(backup_lines, current_lines, opcodes):
    """按 opcode 把被删行插回当前文本对应位置；当前文本一行不删。"""
    out = []
    for tag, i1, i2, j1, j2 in opcodes:
        if tag == "equal":
            out += current_lines[j1:j2]
        elif tag == "insert":
            out += current_lines[j1:j2]
        elif tag == "delete":
            out += backup_lines[i1:i2]          # 补回被删行
        elif tag == "replace":
            out += backup_lines[i1:i2]          # 先补回被删行
            out += current_lines[j1:j2]         # 新增行原样保留
    return out


def main():
    ap = argparse.ArgumentParser(description="MEMORY.md 与最新备份逐行比对")
    ap.add_argument("--current", default=str(DEFAULT_CURRENT), help="当前文件路径（默认 ~/MEMORY.md）")
    ap.add_argument("--backup-tar", default="", help="备份包路径（默认取 backups/ 最新）")
    ap.add_argument("--restore", action="store_true", help="把被删行补回（默认只报告）")
    ap.add_argument("--dry-run", action="store_true", help="只报告（默认行为，显式写出更清楚）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    warnings, status = [], "ok"
    current_path = Path(args.current)
    pack = Path(args.backup_tar) if args.backup_tar else latest_backup()

    rep = [f"# memdiff 报告 {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    data = {"script": "memdiff", "time": now.isoformat(), "status": "ok",
            "warnings": warnings, "counts": {}}

    if pack is None or not pack.exists():
        status = "error"
        warnings.append(f"找不到备份包（{BACKUP_DIR}）")
        rep.append(f"- ⚠ {warnings[-1]}")
    elif not current_path.exists():
        status = "error"
        warnings.append(f"当前文件不存在：{current_path}")
        rep.append(f"- ⚠ {warnings[-1]}")
    else:
        backup_lines = read_backup_memory(pack)
        if backup_lines is None:
            status = "error"
            warnings.append(f"备份包 {pack.name} 内没有 MEMORY.md 成员")
            rep.append(f"- ⚠ {warnings[-1]}")
            backup_lines = []
        current_lines = current_path.read_text(encoding="utf-8", errors="replace").splitlines()
        deleted, added, opcodes = diff_lines(backup_lines, current_lines)
        data["counts"] = {"backup_lines": len(backup_lines), "current_lines": len(current_lines),
                          "deleted": len(deleted), "added": len(added)}
        rep += [f"- 备份包：{pack.name}（{len(backup_lines)} 行）",
                f"- 当前文件：{current_path}（{len(current_lines)} 行）",
                f"- 被删行：{len(deleted)}｜新增行：{len(added)}", ""]
        if len(backup_lines) == 0:
            status = "warn"
            warnings.append("备份包内 MEMORY.md 解析为 0 行，疑似空包")
            rep.append(f"- ⚠ {warnings[-1]}")
        rep.append("## 被删的行（备份有、当前无）")
        rep += [f"- 备份第 {n} 行：{line[:120]}" for n, line in deleted] or ["- 无"]
        rep += ["", "## 新增的行（当前有、备份无，只列明不处置）"]
        rep += [f"- 当前第 {n} 行：{line[:120]}" for n, line in added] or ["- 无"]

        if args.restore and deleted:
            safety = REPORT_DIR / f"memdiff-safety-{stamp()}.md"
            shutil.copyfile(current_path, safety)
            merged = restore_lines(backup_lines, current_lines, opcodes)
            current_path.write_text("\n".join(merged) + "\n", encoding="utf-8")
            rep += ["", "## 恢复执行",
                    f"- 动手前留底：{safety.name}",
                    f"- 已补回 {len(deleted)} 行，现共 {len(merged)} 行；新增行一行未删。"]
            data["restored"] = len(deleted)
        elif args.restore:
            rep += ["", "## 恢复执行", "- 无被删行，未改动文件。"]
        else:
            rep += ["", "（dry-run：未改动任何文件。补回被删行加 --restore。）"]

    data["status"] = status
    base = REPORT_DIR / f"memdiff-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"status={status} " + " ".join(f"{k}={v}" for k, v in data.get("counts", {}).items())
          + (f" warnings={warnings}" if warnings else ""))
    return 0 if status != "error" else 1


if __name__ == "__main__":
    sys.exit(main())
