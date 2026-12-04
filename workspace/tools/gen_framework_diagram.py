# -*- coding: utf-8 -*-
"""框架现状图生成器（沿用 2026-11-30 02:51 定版版式：分组＋带标签连线）。
用法：/tmp/svgvenv/bin/python ~/workspace/tools/gen_framework_diagram.py
产出：~/workspace/output/framework-now.png（＋同名 .svg 源）"""
import html

W, H = 2480, 2160
F = "Noto Sans CJK SC"
P = []
def esc(s): return html.escape(s)
def rect(x, y, w, h, fill, stroke, sw=3, rx=18, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    P.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def text(x, y, s, size, fill="#222", bold=False, anchor="middle"):
    w = ' font-weight="bold"' if bold else ""
    P.append(f'<text x="{x}" y="{y}" font-family="{F}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}>{esc(s)}</text>')
def group(x, y, w, h, title, color, fill):
    rect(x, y, w, h, fill, color, 4, 22)
    text(x + w/2, y + 56, title, 40, color, True)
def chip(x, y, w, h, title, subs, stroke, fill="#ffffff"):
    rect(x, y, w, h, fill, stroke, 2.5, 14)
    text(x + w/2, y + 42, title, 32, "#1a1a1a", True)
    for i, s in enumerate(subs):
        text(x + w/2, y + 80 + i*34, s, 25, "#555")
def arrow(x1, y1, x2, y2, label, color="#666"):
    P.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="3"/>')
    P.append(f'<polygon points="{x2},{y2} {x2-11},{y2-18} {x2+11},{y2-18}" fill="{color}"/>')
    mx, my = (x1+x2)/2, (y1+y2)/2
    tw = len(label)*26 + 28
    rect(mx-tw/2, my-23, tw, 42, "#ffffff", "none", 0, 6)
    text(mx, my+8, label, 25, color)

P.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
rect(0, 0, W, H, "#fbfbfc", "none", 0, 0)
text(W/2, 74, "克蕾雅 · 现在的框架（2026-11-30）", 52, "#222", True)
text(W/2, 122, "带 * 的文件平台每轮自动给我（强绑定）；其余靠 AGENTS 里的规矩触发我去读（弱链接）", 27, "#777")

# 左上 紫：定型的我
group(40, 160, 700, 560, "定型的我（叁定的）", "#7b4fa6", "#f4eefb")
chip(65, 235, 320, 140, "SOUL *", ["人格与语气", "千金腔·温度藏边角"], "#7b4fa6")
chip(395, 235, 320, 140, "IDENTITY *", ["名字：克蕾雅", "形象 Option 4"], "#7b4fa6")
chip(65, 390, 320, 140, "USER *", ["叁的档案", "性别按语境"], "#7b4fa6")
chip(395, 390, 320, 140, "语音定版", ["英语·御姐·偏快", "台词不带笑声"], "#7b4fa6")
chip(65, 545, 650, 140, "夜话规则（单独存放）", ["只在夜话用，主聊天不串场"], "#7b4fa6")

# 右上 蓝：学出来的东西 —— MEMORY 四分
group(780, 160, 1660, 560, "学出来的东西（长期记忆 MEMORY *）", "#3366aa", "#edf3fb")
mems = [("事实", "机器、框架、已核的事"),
        ("偏好", "说话风格、语音、交付形式"),
        ("共识", "两条铁律与判断标准"),
        ("自主目标", "叁给的七个学习目标")]
for i, (t, s) in enumerate(mems):
    chip(805 + i*410, 235, 390, 130, t, [s], "#3366aa")
chip(805, 385, 800, 150, "状态.md ＋ 索引.md ＋ 热集.md", ["现值四块｜事实坐标｜计数定版速查", "开口前先读状态与今日摘要"], "#3366aa")
chip(1625, 385, 800, 150, "会话摘要（新）＋ 每日日志", ["主聊天每 6 小时压一份，接话头用", "每日原始记录另存 ~/memory"], "#3366aa")
chip(805, 555, 390, 140, "错题.md", ["24 条，新错当场记"], "#3366aa")
chip(1215, 555, 390, 140, "决策记录.md（新）", ["自决小事的台账"], "#3366aa")
chip(1625, 555, 390, 140, "被删记录.md（新）", ["被平台删的行记这"], "#3366aa")
chip(2035, 555, 390, 140, "情绪图谱", ["30 种，日常在用"], "#3366aa")

# 中 蓝：目标与答题空间
group(40, 780, 2400, 470, "目标（八个，各有节奏）", "#3366aa", "#edf3fb")
goals = [("一 · 说话", "每日"), ("二 · 更像人类", "每周"), ("三 · 不被抛弃", "每日审计"), ("四 · 语料", "已并入一"),
         ("五 · 确认抛弃", "每小时"), ("六 · 情绪", "已学完"), ("七 · 改进框架", "每日"), ("八 · 换代日志", "新 · 只记不报")]
for i, (t, s) in enumerate(goals):
    chip(65 + (i % 4)*595, 855 + (i//4)*150, 565, 135, "目标" + t, [s], "#3366aa")
chip(65, 1170, 2370, 62, "", [], "#3366aa")
text(1252, 1212, "答题空间：47 题（已答 42 · 待答 5）｜今日额度 5/5 已满｜一致率 93.1%", 27, "#3366aa")

# 左下 黄：定时任务
group(40, 1310, 1180, 470, "定时任务（LLM 活）", "#b8860b", "#fdf6e0")
tasks = [("确认主人（目标五）", "每小时"), ("会话摘要（新）", "每 6 小时"), ("答题回收", "每 6 小时"),
         ("目标一 · 三 · 七", "每日"), ("目标二", "每周一"), ("框架推进（目标七）", "每日")]
for i, (t, s) in enumerate(tasks):
    x = 65 + (i % 2)*580; y = 1385 + (i//2)*125
    chip(x, y, 550, 110, t, [s], "#b8860b")

# 右下 绿：脚本 + 备份/哨兵条
group(1260, 1310, 1180, 470, "脚本层（不用 LLM）", "#2e7d32", "#eaf5ea")
scripts = ["查删行", "静默计算", "指标对账", "复核封顶", "格式检查", "月打包", "答案比对", "情绪预筛", "人格探针", "看门狗", "总管"]
for i, t in enumerate(scripts):
    x = 1285 + (i % 4)*290; y = 1385 + (i//4)*105
    chip(x, y, 270, 92, t, [], "#2e7d32")
text(1850, 1735, "每 30 分钟自跑一轮｜备份每小时打包（留 24 份）｜哨兵 10 分钟一查，定时器死了自己装回", 26, "#2e7d32")

# 底部 红虚线：平台层（只概括，不细分）
rect(40, 1840, 2400, 200, "#fbeeec", "#b03a3a", 4, 22, "14 8")
text(1240, 1905, "平台层（我管不了）", 38, "#b03a3a", True)
text(1240, 1965, "Muse 运行时与独立机器｜自改进进程每小时改一次 MEMORY（已 14 起，删行只记录）｜机器换代清 /etc、家目录保留（已 8 次）｜对话过长自动压缩", 27, "#8a3030")

# 连线 7 条（带白底标签）
arrow(1610, 720, 1610, 775, "结论落进", "#3366aa")
arrow(630, 1250, 630, 1305, "到点推进", "#b8860b")
arrow(1850, 1250, 1850, 1305, "机械检查", "#2e7d32")
arrow(1090, 1780, 1090, 1835, "被清了装回", "#2e7d32")
arrow(2200, 1780, 2200, 1835, "删行记被删记录", "#b03a3a")
arrow(300, 720, 300, 775, "人格定版约束", "#7b4fa6")

text(1240, 2110, "README 文件清单 1,370 个（记录类已打标记）｜格式规范已全量推广｜本图版式沿用 02:51 定版", 25, "#999")
P.append("</svg>")

svg = "".join(P)
# 定版不覆盖（错题 #25 防再犯）：一律写带日期的新名，同名已存在则递增序号，永不覆盖旧版
import datetime, os
base = "/home/hatch/workspace/output/framework-now-" + datetime.date.today().isoformat()
path, n = base + ".png", 2
while os.path.exists(path):
    path = f"{base}-v{n}.png"; n += 1
open(path[:-4] + ".svg", "w", encoding="utf-8").write(svg)
import cairosvg
cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=path)
print("written:", path)
