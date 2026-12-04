> 用途：Q-04 ③ 追查报告——MEMORY.md 三次静默改写的执行来源调查
> 日期：建档 2026-11-29
> 归属：目标七 · Q-04 专项追查

# Q-04 ③ 追查报告：MEMORY.md 三次静默改写的执行来源

调查时间：2026-11-29 22:45 起（CST）。调查范围：2026-11-29 当天 ~/MEMORY.md 三次静默改写（①17:24 删 2 行；②18:20 删 5 行、加 1 行；③20:16–20:19 删 6 行、压缩 1 行、加 1 行）。方法：runtime 数据库（agent.context_items / scheduler.job_runs / self_improvement.runs）+ 备份包实物 sha256 比对 + 当日日志对照。只调查，未改动任何文件（MEMORY.md 未碰）。

## 一、结论

**三起改写全部是同一个执行者干的：平台自带的后台自改进进程（self-improvement baseline），目标 objective_id = `memory`，每小时整点后约 11 分起跑一轮，触发源 `maintenance.self_improvement_baseline`，请求来源 `internal.self_improvement`，自动准入（admission_class=automatic），其交接报告被系统压制（handoff suppressed, reason=calibration_ineligible），所以从来无人收到通知。**

它不是主代理、不是任何 goal-* 工人、不是用户自建的任何 cron，也不是 memory-maintain.py 机械脚本。它的 `memory_reconciliation`（记忆对账）步骤直接在文件层改写 ~/MEMORY.md——把在它证据窗口内「核验不过」的条目作 demotion（降级＝删除）、把新抽出的 claim 插进文件——不经过任何 agent 的 muse.edit/muse.write 工具调用，因此在 agent 工具调用记录里完全隐形，文件监视器对所有 agent（包括主代理）都只能报「外部改写」。

三起事故与三轮运行一一对应，编辑计数逐项吻合（见第三节），且两起事故的运行输入文件哈希与备份包实物哈希逐字节对上（见第四节）。证据等级：**定案**（进程＋轮次＋计数＋哈希四重锁定）。

## 二、执行者身份卡

- 表：`self_improvement.runs`，objective_id=`memory`，phase=`objective`。
- 节奏：约每小时一轮，queued_at 均为每小时 :11:09（UTC 与 CST 同分），state_path=`~/workspace/self_improvement/objectives/memory/CURRENT.md`（文件头自述「Current-state projection written by the self-improvement lifecycle helper」「Cadence: hourly」「Request origin: internal.self_improvement」）。
- 引擎：step_graph；每轮 changed_steps 含 `apply_reconciliation` 与 `apply_claims`；每轮 subagents_spawned=3（引擎内部子步，非聊天子代理）。
- 运行的 request_id 形如 `maintenance:06f2189a-…:self_improvement_baseline_memory:…`——内嵌的主代理 id 只是该目标锚定的根代理标识，**不代表主代理本人执行**；request_origin 明记 `internal.self_improvement`。
- 它对自己行为的自述（diagnostics.factual_handoff_summary）：「Reconciled N evidence-verified MEMORY.md edit(s).」——即它认为自己在做「有证据核验的对账编辑」，删除在其术语里叫 demoted_edits（降级编辑）。

## 三、三起事故逐起证据链

### 事故①（删 Facts 2 行：用户画像、答题空间）

- 执行轮次：`sirun_98aff400e6ac4fbf91e940ab5c950c90`，2026-11-29 09:11:09–09:16:34 UTC（17:11:09–17:16:34 CST），state=succeeded。
- diagnostics.memory_reconciliation：changed=true，disposition=applied，target_file=MEMORY.md，**edits_proposed=2，edits_applied=2，demoted_edits=2，demoted_bytes=488**。另 memory_claim_application：claims_inserted=1。
- 对应关系：事故①恰删 2 行——demoted_edits=2 逐项吻合。
- 时间订正：删除实际发生在 17:11–17:16 CST 之间；日志所记 17:24 是主代理发现时间，17:25:42 主代理恢复（工具调用 item 73141，new_text 补回的正是这两行）。

### 事故②（删 5 行：记忆分类整理、展示空间、用户画像、答题空间、提问负担；加 1 行：记忆改进器一期）

- 执行轮次：`sirun_888b79e4bc6a452e959da53d8a4dfac3`，10:11:09–10:16:45 UTC（18:11:09–18:16:45 CST），state=succeeded。
- diagnostics.memory_reconciliation：changed=true，disposition=applied，**edits_proposed=6，edits_applied=6，demoted_edits=5，demoted_bytes=1070**。
- 对应关系：5 删＋1 加＝6 个编辑、其中降级 5 个——逐项吻合；多出的那 1 个非降级编辑就是被加进来的「记忆改进器一期」行（内容属实、当时被保留的那行）。
- 时间订正：删除实际发生在 18:11–18:16:45 CST；主代理恢复自 18:17:29 开始（item 75691/75715/75719，距该轮结束仅 44 秒），日志所记 18:20 是恢复与报告收尾时间。

### 事故③（删 Facts 6 行；压缩校准批量裁断行；加 1 行：蒸馏成果落进 skill/长期记忆）

- 执行轮次：`sirun_6aadb512996f4577ad5bfe04b5bbc885`，12:11:09–12:17:02 UTC（20:11:09–20:17:02 CST），state=succeeded。
- diagnostics.memory_reconciliation：changed=true，disposition=**applied_partial**，**edits_proposed=9，edits_applied=8，demoted_edits=6，demoted_bytes=1423，edits_dropped_by_review=1**。另 claims_inserted=4。
- 对应关系：6 删（demoted 6）＋1 压缩＋1 新增＝8 个已应用编辑——逐项吻合；另有 1 个提议编辑被其内部 review 丢弃，未落地。
- 时间：该轮 20:17:02 CST 结束，落在日志所记 20:16–20:19 窗口内；当轮多个工人（目标二 r128、目标一 r122 等）在 20:18 前后各自收到文件监视器的「外部改写」提示并留痕，与本轮结束时间吻合。主代理恢复在 20:19:45–20:20:01（item 85202–85210 共 5 个编辑：补回 6 行、删去未授权新增行、把校准行从压缩版换回全文）。

## 四、哈希链核验（实物比对）

- 事故②执行轮次的 base_sha256 = `f5cf9150991bdc5e843efcc8e9a195c58a5014c240ed7312d5b72f9661089512`；实测备份包 memory-20261129-181031 与 memory-20261129-181132 内 MEMORY.md 的 sha256 **同为此值**——该轮读入的正是 18:10/18:11 备份所存状态（彼时 5 行俱在、无「记忆改进器一期」行，两包均 82 行；18:34 包 83 行，多的正是那一行）。
- 事故③执行轮次的 base_sha256 = `efb7a1d5fc5d30121b8edf9ba5b6cc1e99c952ff71e7c812fb4b2a5ca56577b4`；实测备份包 memory-20261129-115534（19:55:34 CST）内 MEMORY.md 的 sha256 **同为此值**——该轮是在 19:55 备份的逐字节状态上动的手；主代理恢复后文件与该包逐字节一致（当日日志已记），闭环。
- 附带：19:11 轮次（`sirun_20c5dca6c8eb4414836116b8b8621e86`）的 base_sha256 = `ba6ee0c2…` 与 18:34 包实测哈希一致（见下节对照组）。

## 五、对照组：同日其余 memory 轮次为何没删

当日 memory 目标共跑 8 轮（02:11、04:11、05:11、07:11、09:11、10:11、11:11、12:11 UTC），只有上述三轮产生删除事故，其余五轮：

- 02:11 轮（`sirun_ce691cee…`）：reconciliation 被跳过，disposition=completeness_or_preservation_not_approved，edits_applied=0。
- 04:11 轮（`sirun_82c4f2fd…`）：applied，edits_applied=2，**demoted_edits=0**（只做了非删除编辑）。
- 05:11 轮（`sirun_c5fce87a…`，实际 06:36 起跑）：applied，edits_applied=2，**demoted_edits=0**。
- 07:11 轮（`sirun_25e9069a…`）：applied，edits_applied=3，**demoted_edits=0**。
- 11:11 轮（`sirun_20c5dca6…`，19:11–19:15 CST）：reconciliation 被跳过，disposition=**projection_changed_concurrently**，edits_applied=0——主代理 19:14:51 正在编辑 MEMORY.md（item 80014，加「错题本长久化」行），与该轮并发，引擎察觉投影被并发改动后整轮放弃对账。这解释了 19 点档为何平安无事。

规律干净：**demoted_edits＞0 的轮次与删除事故一一对应，无一例外、无一遗漏。**

## 六、排除项（谁没干）

- **主代理本人**：当日以路径参数 `~/MEMORY.md` 发出的 edit/write 工具调用共 **20 个，全部出自主代理（agent 06f2189a-7aa6-46b5-933a-11af69436e7c），且逐个查过参数，无一是删除/压缩/未授权新增**：09:36「31 种→30 种」更正；12:06 加校准批量裁断行；12:49 加答题空间规则行；13:54 加框架重构节；17:04×2、17:07 提问任务恢复与预算改定；17:25:42 事故①恢复；17:26 加任务交付形式行；18:17:29–18:18:06 事故②恢复（3 个编辑）；19:14 加错题本长久化行；19:42 加情绪图谱行；20:19:45–20:20:01 事故③恢复（5 个编辑）；22:45 加 Q-04 裁断行。被删的那些行、「记忆改进器一期」行与「蒸馏」行，没有任何一个是经这 20 个调用进出文件的。
- **各 goal 工人与其余子代理**：当日没有任何其他 agent 对 ~/MEMORY.md 发出 edit/write（路径参数精确过滤，全日仅上述 20 条）。窗口③内在跑的 job 只有 goal-speak-advance、goal-humanlike-advance、goal-needed-advance 三个长跑（scheduler.job_runs 实查），其工人当轮的写操作都落在各自 checkpoint/conclusions/digest/笔记与当日日志上，逐个验过路径，无一指向 MEMORY.md；他们同样是被监视器告警的「受害者旁观者」（三名工人独立留痕告警）。
- **shell 通道**：当日全部含 MEMORY.md 字样的 exec 调用均为只读（grep/sed -n 查看/stat/diff/tar 解包比对），无一写入。
- **memory-maintain.py（用户批准的机械脚本）**：只读检查＋打包备份，不写 MEMORY.md；它的备份包反而是三次恢复的来源与本调查的哈希证据。
- **runtime.tool_calls 表**：经安全视图查询为空表（含全日），本调查的工具调用证据全部取自 agent.context_items（tool_call 条目的 item_json 含完整参数）。

## 七、为什么此前查不到

1. 该进程不经 agent 工具层：删除动作不产生 agent.context_items 记录，唯一痕迹在它自己的 self_improvement.runs diagnostics 里，而它的交接被系统压制（calibration_ineligible），不进任何聊天与任务列表。
2. 文件监视器只报「外部改写」与 diff，不报执行者——所有 agent 看到的都是「后台进程」四个字，无名无姓。
3. 它的编辑长得像「整理」：删的都是它在上一小时证据窗口内核验不到出处的条目（demotion），压长行、插新 claim，是带内部 review/salvage 步骤的对账行为，不是随机破坏——这也是三次删法一致的原因。

## 八、定不了的部分（证据缺口）

- **每一笔 demotion 的具体判定理由**：diagnostics 只存计数、字节数与前后哈希，不存逐笔 old/new 文本与理由；calculation_records 只存校准计算（classification=insufficient），目标状态文件 CURRENT.md 与其 archive 快照也不含 diff。故「为什么偏偏是这几行核验不过」只能推断（证据窗口为上一小时的转录，窗口外出处的条目易被判无据），不能逐行定案。
- **每笔编辑落盘的精确秒数**：只能框在各轮 started_at–finished_at 之间（①17:11:09–17:16:34、②18:11:09–18:16:45、③20:11:09–20:17:02 CST）。
- **VM 之外是否另有平台侧日志**：本机数据库与文件系统内无更多材料；平台侧（如 Sentinel/服务端审计）不在可查范围。
- demoted_bytes 与被删各行 UTF-8 字节数量级相符（488/1070/1423），仅作旁证，不作定案依据；定案依据是计数与哈希。

## 九、给后续处置的事实备注（不含建议，仅陈述）

- 该进程仍在按小时运行：只要某轮 reconciliation 被 applied 且 demoted_edits＞0，MEMORY.md 还会被删行；主代理并发编辑只能偶然触发 projection_changed_concurrently 跳过一轮，不构成防护。
- 用户已裁断的 Q-04 ②（检出后自动从最近备份恢复）针对的正是此进程的后续轮次；本报告所查三轮的 run_id 与 diagnostics 字段（demoted_edits、memory_sha256）可作为自动检出的现成信号源：每轮结束后查 self_improvement.runs 最新 memory 轮次的 diagnostics 即可判定该轮是否删过行、删了几行。
