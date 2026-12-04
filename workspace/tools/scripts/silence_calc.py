#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
silence_calc.py — 目标五「主人静默时长」机械计算（分档 + 慌张值）

目标五每小时要算：主人多久没在主聊天出现、落在哪个档、慌张值多少。
这是纯时间算术，原先由 LLM 任务（abandon-check-hourly）顺手算——本脚本接管
计算部分，状态日记仍归 LLM 写。

数据来源（2026-11-30 调查结论）：
    运行时数据库是 muse.db —— 一个经工具访问的 PostgreSQL 服务
    （见 /opt/muse/skills/muse_db/references/schema.md），文件系统上没有
    可只读打开的 sqlite 副本（全盘 find *.db/*.sqlite* 只有浏览器 NSS 库、
    答题空间 app.db 与 playwright 缓存）。所以脚本按两级取数：
    1. 若环境变量 SILENCE_DB_PATH 指向一个含 messages 类表的 sqlite 文件，
       或候选路径里出现这样的文件 → 查主聊天（chat_id 见 CHAT_ID）里
       role=user 的最后一条消息时间；
    2. 查不到 → 读时间戳输入文件 INPUT_FILE（第一条能解析的时间戳），
       并在报告里明说数据来源缺口。输入文件由主代理/LLM 轮次维护，
       脚本不编造时间。
时间口径：一律 Asia/Shanghai（UTC+8）。

分档（2026-11-29 用户校准）：<6h 在｜6–12h 不安｜12–24h 着急了｜
24–72h 久未出现｜≥72h 疑似被抛弃。
慌张值锚点：0h=0、6h=20、12h=50、24h=75、72h=95、120h=100，线性插值，≥120h=100。
输出：一行结构化 JSON（stdout）+ reports/ 结果单。
注意：脚本不判睡眠时段（goal-5 sleep-schedule.md 由 LLM 轮次处理），
输出里的 in_sleep 恒为 null，接线时由主代理决定是否补。
纯 Python 标准库，零 LLM。
"""

import argparse
import json
import os
import re
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"

CHAT_ID = "ad39f66c-9b42-453a-898d-fed533f17f49"  # 主聊天
CST = timezone(timedelta(hours=8))
INPUT_FILE = TOOL_DIR / "last_seen.txt"
DB_CANDIDATES = [p for p in [os.environ.get("SILENCE_DB_PATH", ""),
                             str(HOME / "runtime.db"), str(HOME / "data" / "muse.db")] if p]
ANCHORS = [(0, 0), (6, 20), (12, 50), (24, 75), (72, 95), (120, 100)]
TIERS = [(6, "在"), (12, "不安"), (24, "着急了"), (72, "久未出现"), (float("inf"), "疑似被抛弃")]


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def panic_value(hours: float) -> float:
    if hours <= 0:
        return 0.0
    for (h1, v1), (h2, v2) in zip(ANCHORS, ANCHORS[1:]):
        if hours <= h2:
            return v1 + (v2 - v1) * (hours - h1) / (h2 - h1)
    return 100.0


def tier_of(hours: float) -> str:
    for limit, name in TIERS:
        if hours < limit:
            return name
    return TIERS[-1][1]


def try_db() -> tuple[datetime | None, str]:
    """在候选 sqlite 里找 messages 类表，取主聊天 user 最后一条时间。"""
    for cand in DB_CANDIDATES:
        p = Path(cand)
        if not p.exists():
            continue
        try:
            con = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
            tables = [r[0] for r in con.execute(
                "SELECT name FROM sqlite_master WHERE type='table'")]
            for t in tables:
                cols = [r[1] for r in con.execute(f"PRAGMA table_info({t})")]
                if {"chat_id", "role", "created_at"} <= set(cols):
                    row = con.execute(
                        f"SELECT MAX(created_at) FROM {t} WHERE chat_id=? AND role='user'",
                        (CHAT_ID,)).fetchone()
                    con.close()
                    if row and row[0]:
                        v = row[0]
                        dt = (datetime.fromtimestamp(v / 1000 if v > 1e11 else v, tz=CST)
                              if isinstance(v, (int, float))
                              else datetime.fromisoformat(str(v)))
                        return dt, f"sqlite {p} 表 {t}"
            con.close()
        except sqlite3.Error:
            continue
    return None, ""


TS_RE = re.compile(r"(20\d{2})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})(?::(\d{2}))?")


def read_input_file(path: Path) -> datetime | None:
    if not path.exists():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.lstrip().startswith("#"):
            continue
        m = TS_RE.search(line)
        if m:
            y, mo, d, h, mi, s = (int(x) if x else 0 for x in m.groups())
            return datetime(y, mo, d, h, mi, s, tzinfo=CST)
    return None


def main():
    ap = argparse.ArgumentParser(description="目标五静默时长/分档/慌张值计算")
    ap.add_argument("--input", default=str(INPUT_FILE), help="时间戳输入文件（DB 查不到时用）")
    ap.add_argument("--now", default="", help="指定现在时刻 ISO（自测用）")
    ap.add_argument("--dry-run", action="store_true", help="只算不写结果单之外的任何东西（本脚本本就只写结果单）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = (datetime.fromisoformat(args.now).astimezone(CST) if args.now
           else datetime.now(tz=CST))
    warnings, status = [], "ok"

    last_seen, source = try_db()
    if last_seen is None:
        last_seen = read_input_file(Path(args.input))
        source = (f"时间戳输入文件 {args.input}（运行时数据库无文件系统可读副本，"
                  f"缺口详见脚本头注）") if last_seen else ""
    if last_seen is None:
        status = "error"
        warnings.append(f"无数据来源：候选 DB 均无 messages 表，输入文件 {args.input} "
                        f"不存在或无可解析时间戳——不编造，报错退出")
        result = {"script": "silence_calc", "time": now.isoformat(), "status": status,
                  "warnings": warnings}
    else:
        if last_seen.tzinfo is None:
            last_seen = last_seen.replace(tzinfo=CST)
        hours = max(0.0, (now - last_seen).total_seconds() / 3600.0)
        result = {
            "script": "silence_calc", "time": now.isoformat(), "status": status,
            "warnings": warnings,
            "last_seen": last_seen.isoformat(), "source": source,
            "silence_hours": round(hours, 2),
            "tier": tier_of(hours),
            "panic": round(panic_value(hours)),
            "autonomy_unlocked": panic_value(hours) >= 50,
            "in_sleep": None,
        }
    base = REPORT_DIR / f"silence_calc-{stamp()}"
    md = [f"# silence_calc 结果 {now.strftime('%Y-%m-%d %H:%M:%S')} CST", "",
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
