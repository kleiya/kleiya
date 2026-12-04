#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
format_lint.py — 按 ~/格式规范.md 做机械格式检查（只报告）

查三件事：
    1. 文件名：各目标 hidden_files 里的轮次笔记是否已改成
       goal<N>-r<轮次>-<主题>.md；仍是旧式 round*.md 的逐个列出。
       框架固定名（checkpoint.md / conclusions.md 等）与自明主题名
       （persona-kit-draft.md 等，规范允许）不判违规，只计数。
    2. 文件头：每个文件开头应有三行引用块（> 用途：／> 日期：／> 归属：），
       缺的逐个列出（只查 hidden_files；每日日志等原始记录不在此列）。
    3. README 新鲜度：按 ~/workspace/tools/build_readme.py 的 collect() 同款
       口径盘点磁盘关键文件，与 ~/README.md 里登记的条目比对——
       磁盘上有、README 没登记的，与 README 登记了、磁盘上不存在的，各列一份。
只报告，不改任何文件。纯 Python 标准库，零 LLM。
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
_HOME = TOOL_DIR.parents[2]
HOME = _HOME if (_HOME / "MEMORY.md").exists() else Path.home()
REPORT_DIR = TOOL_DIR / "reports"
GOALS = ["goal", "goal-2", "goal-3", "goal-5", "goal-6", "goal-7"]
NEW_NAME_RE = re.compile(r"^goal\d+-r\d+[a-z0-9]*-.*\.md$")
OLD_NAME_RE = re.compile(r"^round\d")
FIXED_NAMES = {"checkpoint.md", "conclusions.md", "digest.md", "GOAL.md",
               "check-log.md", "sleep-schedule.md", "autonomy-log.md",
               "calibration-log.md", "asked-questions.md", "distill-candidates.md",
               "emotion-map.md", "stories.md", "pending-scenes.md",
               "longitudinal.md", "cold-storage.md"}
HEADER_KEYS = ["用途", "日期", "归属"]


def stamp():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


def has_header(p: Path) -> bool:
    try:
        head = p.read_text(encoding="utf-8", errors="replace").splitlines()[:8]
    except OSError:
        return False
    quote = "\n".join(l for l in head if l.startswith(">"))
    return all(k in quote for k in HEADER_KEYS)


def collect_disk_files():
    """与 build_readme.py collect() 同口径的关键文件盘点（返回 ~/ 相对路径集）。"""
    files = set()
    root = ["AGENTS.md", "SOUL.md", "IDENTITY.md", "USER.md", "MEMORY.md", "状态.md",
            "索引.md", "错题.md", "热集.md", "PROACTIVE_PREFERENCES.md", "README.md",
            "格式规范.md"]
    for f in root:
        if (HOME / f).exists():
            files.add("~/" + f)
    for base in ["memory", "dreams"]:
        d = HOME / base
        if d.exists():
            for dp, _, fns in os.walk(d):
                for fn in fns:
                    files.add("~/" + str((Path(dp) / fn).relative_to(HOME)))
    for g in ["goal", "goal-2", "goal-3", "goal-4", "goal-5", "goal-6", "goal-7"]:
        d = HOME / "workspace" / "goals" / g
        if d.exists():
            for dp, _, fns in os.walk(d):
                for fn in fns:
                    files.add("~/" + str((Path(dp) / fn).relative_to(HOME)))
    av = HOME / "workspace" / "avatars"
    if av.exists():
        for fn in os.listdir(av):
            files.add(f"~/workspace/avatars/{fn}")
    td = HOME / "workspace" / "tools"
    if td.exists():
        for dp, _, fns in os.walk(td):
            for fn in fns:
                files.add("~/" + str((Path(dp) / fn).relative_to(HOME)))
    sc = HOME / "side-chats" / "9c9a053d-233f-4e9b-8656-e0428da9844a" / "MEMORY.md"
    if sc.exists():
        files.add("~/" + str(sc.relative_to(HOME)))
    return files


def main():
    ap = argparse.ArgumentParser(description="格式规范机械检查（文件名/文件头/README 新鲜度）")
    ap.add_argument("--dry-run", action="store_true", help="只报告（本脚本本就只报告）")
    args = ap.parse_args()

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    now = datetime.now()
    warnings = []
    rep = [f"# format_lint 报告 {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    details = {"goals": {}, "readme": {}}
    goals_root = HOME / "workspace" / "goals"
    total_old, total_nohead = [], []

    for g in GOALS:
        hf = goals_root / g / "hidden_files"
        if not hf.exists():
            rep.append(f"- {g}：无 hidden_files，跳过")
            details["goals"][g] = "missing"
            continue
        mds = sorted(hf.glob("*.md"))
        old = [p.name for p in mds if OLD_NAME_RE.match(p.name)]
        new_ok = sum(1 for p in mds if NEW_NAME_RE.match(p.name))
        fixed = sum(1 for p in mds if p.name in FIXED_NAMES or p.name.startswith("rename-map-"))
        nohead = [p.name for p in mds if not has_header(p)]
        total_old += [f"{g}/{n}" for n in old]
        total_nohead += [f"{g}/{n}" for n in nohead]
        details["goals"][g] = {"files": len(mds), "new_name": new_ok, "fixed": fixed,
                               "old_name": len(old), "no_header": len(nohead),
                               "other": len(mds) - new_ok - fixed - len(old)}
        rep.append(f"- {g}：共 {len(mds)}｜新式名 {new_ok}｜固定名 {fixed}｜主题名 "
                   f"{len(mds) - new_ok - fixed - len(old)}｜**旧式 round 名 {len(old)}**"
                   f"｜**缺文件头 {len(nohead)}**")
    rep += ["", f"## 旧式 round 名（不合规范，共 {len(total_old)}）"]
    rep += [f"- {n}" for n in total_old] or ["- 无"]
    rep += ["", f"## 缺文件头（共 {len(total_nohead)}）"]
    rep += [f"- {n}" for n in total_nohead] or ["- 无"]

    # ---- README 新鲜度 ----
    readme_p = HOME / "README.md"
    listed = set(re.findall(r"-\s+`(~/[^`]+)`",
                            readme_p.read_text(encoding="utf-8", errors="replace")
                            if readme_p.exists() else ""))
    if not listed:
        warnings.append("README.md 解析出 0 条登记（格式没读懂？）")
    disk = collect_disk_files()
    missing = sorted(disk - listed)
    stale = sorted(x for x in listed
                   if not (HOME / x[2:]).exists())
    details["readme"] = {"listed": len(listed), "disk": len(disk),
                         "unlisted": len(missing), "stale": len(stale)}
    rep += ["", "## README 新鲜度",
            f"- README 登记 {len(listed)}｜磁盘盘点 {len(disk)}｜未登记 {len(missing)}｜登记已失效 {len(stale)}",
            "", f"### 磁盘上有、README 没登记（{len(missing)}）"]
    rep += [f"- {n}" for n in missing[:200]] or ["- 无"]
    if len(missing) > 200:
        rep.append(f"- （余 {len(missing) - 200} 条略，见 json 结果单计数）")
    rep += ["", f"### README 登记了、磁盘上不存在（{len(stale)}）"]
    rep += [f"- {n}" for n in stale] or ["- 无"]

    status = "warn" if (warnings or total_old or total_nohead or missing or stale) else "ok"
    data = {"script": "format_lint", "time": now.isoformat(), "status": status,
            "warnings": warnings,
            "counts": {"old_names": len(total_old), "no_header": len(total_nohead),
                       "readme_unlisted": len(missing), "readme_stale": len(stale)},
            "details": details}
    base = REPORT_DIR / f"format_lint-{stamp()}"
    base.with_suffix(".md").write_text("\n".join(rep) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"status={status} old_names={len(total_old)} no_header={len(total_nohead)} "
          f"readme_unlisted={len(missing)} readme_stale={len(stale)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
