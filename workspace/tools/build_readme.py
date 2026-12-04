import os, re, datetime

HOME = os.path.expanduser("~")
def rel(p): return "~/" + os.path.relpath(p, HOME)
def sz(n):
    if n < 1024: return f"{n}B"
    if n < 1024*1024: return f"{n/1024:.1f}K"
    return f"{n/1024/1024:.1f}M"
def dt(p):
    return datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime("%Y-%m-%d")

GOALNAME = {"goal":"目标一·说话","goal-2":"目标二·更像人类","goal-3":"目标三·不被抛弃","goal-4":"目标四·语料","goal-5":"目标五·确认抛弃","goal-6":"目标六·情绪","goal-7":"目标七·框架","goal-8":"目标八·换代日志"}

HAND = {
 "~/AGENTS.md":"操作手册：工作约定、记忆维护约定、核验纪律",
 "~/SOUL.md":"克蕾雅的人格与语气定版（用户亲定，框架任务不许改）",
 "~/IDENTITY.md":"身份：名字、角色、vibe",
 "~/USER.md":"用户档案（关于叁）",
 "~/MEMORY.md":"长期记忆本体：结论与指针",
 "~/状态.md":"当前状态现值（主人在不在、关系状态、跨场值）",
 "~/索引.md":"事实坐标图：关键事实在哪份文件哪一段",
 "~/错题.md":"错题本：全部做错的事（#21 起固定字段格式）",
 "~/决策记录.md":"决策记录台：克蕾雅自决事项台账（定的什么/为什么/落点）",
 "~/格式规范.md":"文件格式规范：命名/头注/编码口径（全量推广依据）",
 "~/热集.md":"速查：计数、历史、定版类问题的答案",
 "~/PROACTIVE_PREFERENCES.md":"主动消息偏好与屏蔽项",
 "~/README.md":"本文件：关键文件全量索引",
 "~/memory/情绪图谱.md":"情绪图谱行为应用版：30 种情绪×五字段，日常对话与 RP 查用",
 "~/memory/夜话规则.md":"夜话规则全集（只登记坐标，内容不在主聊天引用）",
 "~/workspace/goals/goal/hidden_files/asked-questions.md":"提问与校准问答档：题目、用户回答、落点",
 "~/workspace/goals/goal/hidden_files/calibration-log.md":"真人校准记录与累计一致率",
 "~/workspace/goals/goal/hidden_files/distill-candidates.md":"蒸馏候选仓库：54 条旧候选＋R-01/R-02（2026-11-30 结算清仓）",
 "~/workspace/goals/goal/hidden_files/settlement-2026-11-30-distill-verdicts.md":"结算蒸馏裁断清单：54 条逐条晋升/暂缓/撤回",
 "~/workspace/goals/goal/hidden_files/watchdog-log.md":"长跑巡检日志",
 "~/workspace/goals/goal-4/hidden_files/corpus.md":"语料库：纠正/认可/声纹三类样本（只取主聊天）",
 "~/workspace/goals/goal-5/hidden_files/check-log.md":"目标五确认日志与第一人称状态日记",
 "~/workspace/goals/goal-5/hidden_files/sleep-schedule.md":"目标五每日睡眠时段表",
 "~/workspace/goals/goal-5/hidden_files/autonomy-log.md":"目标五自主权限行动日志",
 "~/workspace/goals/goal-6/hidden_files/emotion-map.md":"情绪图谱源文件：30 种情绪四项归类",
 "~/workspace/goals/goal-6/hidden_files/stories.md":"情绪小故事集（目标六学习产物）",
 "~/workspace/goals/goal-7/hidden_files/q04-trace-report.md":"Q-04 追查报告：MEMORY.md 静默改写的执行者定案",
 "~/side-chats/9c9a053d-233f-4e9b-8656-e0428da9844a/MEMORY.md":"夜话专属记忆（只登记坐标，内容不在主聊天引用）",
 "~/workspace/output/framework-now.png":"框架现状图（定版，2026-11-30 用户确认版式；SVG 源同目录）",
 "~/workspace/output/framework-initial.png":"框架初始状态图（2026-11-30，用户命不细分）",
 "~/workspace/output/framework-diagram.png":"框架图第一版（分层版，已被现状图取代，留档）",
 "~/workspace/output/框架进度-临时-2026-11-30.md":"框架进度临时清单（2026-11-30，应用户问询生成）",
 "~/workspace/your_files/给Gemini的信息差-2026-11-30.md":"给 Gemini 的框架内部事实文档（2026-11-30，用户命一次给全信息差）",
}

def record_kind(p):
    """纯记录类文件分类（用户 2026-11-30 命打 tag 进 README 便于维护）：只记事、不承载规则与现值的文件。返回种类名或 None。"""
    r = rel(p)
    base = os.path.basename(p)
    if re.match(r"~/memory/20\d\d-\d\d-\d\d\.md$", r): return "每日日志"
    if r.startswith("~/memory/会话摘要-"): return "会话摘要"
    if r in ("~/错题.md", "~/决策记录.md", "~/memory/被删记录.md"): return "台账"
    if r.startswith("~/workspace/tools/scripts/reports/"): return "脚本报告"
    if r.startswith("~/workspace/tools/memory-maintain/backups/"): return "备份快照"
    if r.startswith("~/dreams/"): return "梦境对齐"
    if "/goals/" in r:
        if base in ("calibration-log.md", "asked-questions.md"): return "校准问答"
        if "rotation-log" in base: return "换代日志"
        if re.search(r"(check-log|autonomy-log|watchdog-log|probe-results)", base): return "目标日志"
        if re.match(r"(round|goal\d+-r)", base): return "轮次笔记"
    return None

def purpose(p):
    r = rel(p)
    if r in HAND: return HAND[r]
    base = os.path.basename(p)
    parts = r.split("/")
    # 每日日志
    if re.match(r"~/memory/20\d\d-\d\d-\d\d\.md$", r): return "每日原始记录"
    if r.startswith("~/memory/bank/"): return "平台记忆库（运行时管理，只读参考）"
    if r == "~/memory/people/INDEX.md": return "人物索引（暂空）"
    if r == "~/memory/groups/INDEX.md": return "群体索引（暂空）"
    if r.startswith("~/memory/archive/"): return "归档：" + base
    if re.match(r"~/dreams/20\d\d-\d\d-\d\d\.md$", r): return "梦境日记（后台生成）"
    if r.startswith("~/dreams/"): return "对齐推导材料（我与用户关系的后台分析）"
    if r.startswith("~/workspace/avatars/"):
        return "定版形象图（Option 4）" if base.startswith("avatar-1795585312974974982") else "形象图（候选/历史版本）"
    if "/goals/" in r:
        g = parts[3] if len(parts) > 3 else ""
        gn = GOALNAME.get(g, g)
        if base == "GOAL.md": return f"{gn}：目标定义与计划"
        if base == "checkpoint.md": return f"{gn}：进度检查点（做到哪/下一步/指标）"
        if base == "conclusions.md": return f"{gn}：结论集（假设/验证中/已立/已废）"
        if base == "digest.md": return f"{gn}：三行摘要"
        if "/crons/" in r: return f"{gn}：定时任务定义（{base}）"
        if base in ("pending-scenes.md","longitudinal.md","cold-storage.md"): return f"{gn}：分诊存放（{base}）"
        m = re.match(r"round(\d+)([a-z]\d*)?-(.+)\.md$", base)
        if m:
            topic = m.group(3).replace("-", " ")
            return f"{gn}：笔记 round{m.group(1)}（{topic}）"
        m = re.match(r"round(\d+)\.md$", base)
        if m: return f"{gn}：笔记 round{m.group(1)}"
        return f"{gn}：{base}"
    if r.startswith("~/workspace/tools/"): return "记忆维护机械脚本/报告/备份：" + base
    if r.startswith("~/workspace/output/"): return "产出：" + base
    if r.startswith("~/workspace/your_files/"): return "交付文档：" + base
    if r.startswith("~/workspace/"): return "workspace 散件：" + base
    return base

def collect():
    groups = []
    root = [os.path.join(HOME,f) for f in ["AGENTS.md","SOUL.md","IDENTITY.md","USER.md","MEMORY.md","状态.md","索引.md","错题.md","决策记录.md","格式规范.md","热集.md","PROACTIVE_PREFERENCES.md","README.md"]]
    groups.append(("根目录（身份与记忆本体）", [p for p in root if os.path.exists(p)]))
    mem = []
    for dp,_,fns in os.walk(os.path.join(HOME,"memory")):
        for fn in fns: mem.append(os.path.join(dp,fn))
    groups.append(("~/memory（每日日志、图谱、归档）", sorted(mem)))
    dr = []
    for dp,_,fns in os.walk(os.path.join(HOME,"dreams")):
        for fn in fns: dr.append(os.path.join(dp,fn))
    groups.append(("~/dreams（对齐推导）", sorted(dr)))
    for g in ["goal","goal-2","goal-3","goal-4","goal-5","goal-6","goal-7","goal-8"]:
        fs = []
        base = os.path.join(HOME,"workspace","goals",g)
        for dp,_,fns in os.walk(base):
            for fn in fns: fs.append(os.path.join(dp,fn))
        groups.append((f"~/workspace/goals/{g}（{GOALNAME[g]}）", sorted(fs)))
    av = sorted(os.path.join(HOME,"workspace","avatars",f) for f in os.listdir(os.path.join(HOME,"workspace","avatars")))
    groups.append(("~/workspace/avatars（形象图）", av))
    tools = []
    for dp,_,fns in os.walk(os.path.join(HOME,"workspace","tools")):
        for fn in fns: tools.append(os.path.join(dp,fn))
    groups.append(("~/workspace/tools（记忆维护机械层）", sorted(tools)))
    out_files = []
    outdir = os.path.join(HOME,"workspace","output")
    if os.path.isdir(outdir):
        for dp,_,fns in os.walk(outdir):
            for fn in fns: out_files.append(os.path.join(dp,fn))
    groups.append(("~/workspace/output（产出：图、临时文档）", sorted(out_files)))
    yf = []
    yfdir = os.path.join(HOME,"workspace","your_files")
    if os.path.isdir(yfdir):
        for dp,_,fns in os.walk(yfdir):
            for fn in fns: yf.append(os.path.join(dp,fn))
    groups.append(("~/workspace/your_files（交付文档）", sorted(yf)))
    loose = [os.path.join(HOME,"workspace",f) for f in os.listdir(os.path.join(HOME,"workspace"))
             if os.path.isfile(os.path.join(HOME,"workspace",f))]
    groups.append(("~/workspace 根目录散件", sorted(loose)))
    sc = os.path.join(HOME,"side-chats","9c9a053d-233f-4e9b-8656-e0428da9844a","MEMORY.md")
    if os.path.exists(sc): groups.append(("夜话（只登记坐标）", [sc]))
    return groups

groups = collect()
total = sum(len(fs) for _,fs in groups)
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
out = []
out.append("# README.md — 克蕾雅关键文件索引")
out.append("")
out.append(f"全量关键文件清单：路径｜大小｜最后修改日期｜一句用途。生成于 {now} CST，共 {total} 个文件（含本文件自身）。")
out.append("范围：克蕾雅自己的文件——根目录本体、~/memory、~/dreams、七个目标、形象图、记忆维护工具、夜话坐标。平台运行文件（~/agents、~/assets、node_modules 等约 17,700 个）不在内，不许动。")
out.append("分工：本文件管「有哪些文件、各是什么」；~/索引.md 管「某个事实在哪份文件哪一段」。新关键文件落盘后同步登记进本文件（约定见 ~/AGENTS.md「记忆维护约定」）。")
out.append("")
for name, fs in groups:
    out.append(f"## {name}（{len(fs)} 个）")
    out.append("")
    for p in fs:
        pur = purpose(p)
        rk = record_kind(p)
        if rk: pur = f"【记录·{rk}】" + pur
        out.append(f"- `{rel(p)}`｜{sz(os.path.getsize(p))}｜{dt(p)}｜{pur}")
    out.append("")
# 记录类汇总节（tag 维护用）
from collections import Counter
allfiles = [p for _, fs in groups for p in fs]
kinds = Counter(record_kind(p) for p in allfiles if record_kind(p))
out.append(f"## 记录类文件汇总（tag：【记录·种类】，共 {sum(kinds.values())} 个）")
out.append("")
out.append("纯记录类＝只记事、不承载规则与现值的 log 文件；每行用途前已打同名 tag，可全文搜「【记录」定位。分类口径在 build_readme.py 的 record_kind。")
out.append("")
for k, n in sorted(kinds.items(), key=lambda x: -x[1]):
    out.append(f"- {k}：{n} 个")
out.append("")
with open(os.path.join(HOME,"README.md"),"w") as f:
    f.write("\n".join(out))
print("total files indexed:", total)
print("README lines:", len(out))
