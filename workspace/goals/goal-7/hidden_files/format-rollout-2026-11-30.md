> 用途：格式规范全量推广（目标二之外其余范围）总报告——改名/头注/核验/lint 前后/跳过与遗留
> 日期：建档 2026-11-30
> 归属：目标七 · 格式规范推广（用户 2026-11-30 10:12 批准执行）

# 格式规范全量推广总报告（2026-11-30）

## 一、范围与做法

- 范围：目标一（goal）、目标三（goal-3）、目标五（goal-5）、目标六（goal-6）、目标七（goal-7）各自 hidden_files 的笔记文件，加上根文件补头注。做法与目标二试点同一套：轮次以各目标 checkpoint 记载为准、笔记正文自述为旁证、冲突不猜；改名前 sha256 存档，改后逐字节核验「新文件 = 头注字节 + 原文件全部字节」；每目标一份映射表；引用只在本目录内更新，跨目录报回中央处理。
- 分四批并行执行（目标七+目标五+根文件／目标六／目标一／目标三），中央收尾由主执行者完成。

## 二、各目标结果

| 目标 | 改名 | 加头注 | 正文核验 | 文件数（前→后） | 映射表 |
|---|---|---|---|---|---|
| 目标一 | 164 | 168 | 172/172（含引用替换后终验） | 172 → 173 | goals/goal/hidden_files/rename-map-2026-11-30.md |
| 目标三 | 239 | 245 | 245/245（另快照独立复验） | 247 → 248 | goals/goal-3/hidden_files/rename-map-2026-11-30.md |
| 目标五 | 0 | 1（sleep-schedule） | — | 3 → 3 | 无改名，无映射表 |
| 目标六 | 111 | 115 | 115/115 | 117 → 118 | goals/goal-6/hidden_files/rename-map-2026-11-30.md |
| 目标七 | 32 | 33 | 37/37（含根文件） | 35 → 36 | goals/goal-7/hidden_files/rename-map-2026-11-30.md |
| 根文件 | 0 | 3（状态/索引/热集） | 含上行 37 内 | — | — |
| **合计** | **546** | **565** | **全部通过** | **只增不减** | |

- 目标一陷阱已实证处理：checkpoint 自记「文件号 = 长跑轮次 + 22」，全程以条目内「长跑第 N 轮」+指标行+笔记 H1 三方裁定。round140-selfcheck.md → goal1-r118-selfcheck.md；round162-selfcheck.md → goal1-r140-selfcheck.md（裁定过程写入映射表）。141 个长跑轮次认领无重复无缺号；编号前 22 个走 r0 条款。
- 目标三无陷阱冲突：235 个三方全对，round114/197 靠条目正文补证；第 168 轮 checkpoint 自记无落盘，非遗漏。
- 目标六：文件名数字/正文 H1/checkpoint 三方全一致；中文主题段原样保留（不译不转写）；round61–65 有记录无笔记，非缺失。
- 目标七：r1–r32 三方全一致，无冲突。
- 引用更新（各目录内）：目标一 157 处、目标三 242 处、目标六 63 处、目标七/五 40 处，替换后各目录内除映射表与下述保留项外旧名零残留。

## 三、lint 前后（format_lint.py 实测）

| 指标 | 改前（2026-11-30 09:03 基线） | 改后（推广完成时） |
|---|---|---|
| 旧式 round 名 | 546 | **0** |
| 缺文件头 | 575 | **13** |
| README 登记已失效 | 3 | **0** |
| README 未登记 | 82（当日早间读数） | 1（见遗留问题） |

- 改后缺头注的 13 个全部是按试点现状刻意不加的：五个目标各自的 checkpoint.md 与 conclusions.md（目标二试点即无头注，照此办理；目标七无 conclusions.md）、目标一 calibration-log.md 与 watchdog-log.md（原始记录日志）、目标五 check-log.md 与 autonomy-log.md（见跳过清单）。
- README 已重跑 build_readme.py 重建：登记 1,361 个文件，全部旧名索引行自动换新名。

## 四、中央收尾（跨目录引用）

- goal7-r16-retest.md 中两处跨目标旧名引用已更新：round240-validation-h127.md → goal3-r240-validation-h127.md；round163-selfcheck.md → goal1-r141-selfcheck.md。
- 其余跨目录旧名引用按规范保留（对照表与历史日志许留旧名），逐类登记：每日日志 ~/memory/2026-11-29.md、2026-11-30.md 及 ~/memory/bank/reflections.md（原始记录，永不改）；目标一 distill-candidates.md 与 settlement-2026-11-30-distill-verdicts.md 内的目标六旧名各 60 处及指向目标二试点旧名的引用（结算历史记录，靠各目标映射表追溯）；目标六笔记正文内旧名引用 4 处、目标二 goal2-r67 笔记正文 1 处（正文一字不改先例）；~/workspace/tools/scripts/reports/ 历史脚本报告、~/workspace/agents/** 平台转录、self_improvement 历史快照、proactivity 工作文件（均非自维护现行文件）。

## 五、跳过清单及原因

- **强绑定文件不改名、不加头注**：MEMORY.md、SOUL.md、AGENTS.md、USER.md、IDENTITY.md——动它们须用户亲批，本次只登记跳过。
- **平台/生成文件**：TOOLS.md、HEARTBEAT.md、PROACTIVE_PREFERENCES.md（平台管理）；README.md（脚本生成，本次已重建）；~/memory/bank、~/memory/index（运行时管理，未碰）；平台运行文件全域未碰。
- **根文件**：错题.md——原始记录（规范 §一：错题本旧条目为原始记录）且自带格式节，不加头注；格式规范.md——规范本体，已有用途/日期引用块（第三行为「状态」非「归属」），未动。
- **目标五**：check-log.md 正被 abandon-check-hourly 每小时追加写；autonomy-log.md 为目标五任务所写日志——两者跳过一切改动。
- **各目标 checkpoint.md / conclusions.md 不加头注**：照目标二试点现状（该两文件在目标二即无头注），只更新其中旧名引用；calibration-log.md、watchdog-log.md 为原始记录日志，同样不加。
- **goal-7/gemini-distill-2026-11-30.md**：非轮次自明文档不改名；已自带三行引用块头注，未叠加第二份。

## 六、事故记录（如实）

- 目标六批执行中，首轮脚本类型错误曾把 digest.md 一度截断为 0 字节；当场按改名前 sha256 存档核对恢复，全文重构后哈希与存档全值一致，逐字节无损，之后才加头注并通过 115/115 核验。其余文件未受影响。

## 七、遗留问题（待主代理/用户裁）

1. 目标三 4 个文件（round125、round175、round176、round227）按系统性一致证据裁定改名（checkpoint 未记文件名，正文自述=文件名数字，全量普查 235/239 零冲突），映射表单列一节，不认此口径可单独回滚。
2. 目标一 round37-selfcheck.md → goal1-r15-selfcheck.md 证据较弱（checkpoint 无第 15 轮条目，靠自述+前后轮夹逼+全链无缺口），映射表已标明，可单独回退。
3. 目标一 distill-candidates.md / settlement 文件中指向目标二试点旧名（round6x-*）的引用未动——属结算历史记录，若要现行化需单独裁定。
4. format_lint 报 README 未登记 1 项：~/格式规范.md 本身。build_readme.py 的登记口径未收此文件（与本次推广无关的生成器旧口径），留待裁定是否修生成器。
5. 目标六 checkpoint.md 中 round66 引用已更新、emotion-map.md 62 处已更新；目标六第 61–65 轮无笔记文件系 checkpoint 原状，非本次遗漏。

## 八、结论

目标二之外的全部在管范围已按规范完成：旧式 round 名清零（546 → 0），缺头注从 575 降至 13（全部为刻意保留项），正文逐字节核验全数通过，文件只增不减，四份映射表齐备可追溯。
