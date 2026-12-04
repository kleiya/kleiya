---
id: memory-edit-watcher
title: 记忆改写报告员：自改进进程动 MEMORY.md 后检出、恢复、报告
enabled: false
owner: goal:goal-7
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-29T23:25:00
  every: 1h
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
给平台自改进进程（self-improvement，objective_id=memory）外挂报告与恢复机制（用户 2026-11-29 22:52 命加报告机制；同时执行用户 22:44 已批的 Q-04 ②自动恢复）。

背景：该平台进程每小时 :11 左右跑一轮，其 memory_reconciliation 步骤在文件层直接改写 ~/MEMORY.md——删掉它核验不过的条目（demotion）、插入新条目——不经任何工具调用，其交接报告被系统压制，从没人收到通知。2026-11-29 已三度删改（17:11 删 2 行、18:11 删 5 行加 1 行、20:11 删 6 行压缩 1 行加 1 行），全靠主代理事后从备份人工恢复。追查报告在 ~/workspace/goals/goal-7/hidden_files/q04-trace-report.md。本任务在它每轮跑完后（约 :25）检出、恢复、报告。

步骤：
1. 检出信号：用 muse.db 查 self_improvement.runs 最近一轮 objective_id='memory' 的运行（先读 /opt/muse/skills/muse_db/references/schema.md 里 self_improvement 相关表定义再查；一次只跑一条 SELECT），看其 diagnostics 里 memory_reconciliation 的 edits_applied / demoted_edits 计数与运行起止时间。
2. 盘面比对：取 ~/workspace/tools/memory-maintain/backups/ 里最新一只备份包，解出其中的 MEMORY.md，与当前 ~/MEMORY.md 逐行比对，列出「备份有、现文件没有」的行（疑似被删）与「现文件有、备份没有」的行（新增，含主代理的合法新增与该进程的插入）。
3. 判定与恢复：
   - 若最近一轮 edits_applied=0 且无疑似被删行：本轮无事，安静结束，不发消息、不写日志。
   - 若有疑似被删行：先查当日日志 ~/memory/当日日期.md，确认这些行不是主代理在备份之后合法删改掉的（合法删改日志有记录）。合法删改的不恢复，在报告里注明；其余缺失行用文件工具按备份中的原位置逐行恢复。只恢复删除，绝不删该进程或任何人新增的行。
   - muse.db 查不到或字段对不上时，只凭盘面比对判定：备份之后无合法删改记录而行缺失，同样恢复，并在日志与报告中注明「检出信号缺失、仅凭盘面比对」。
4. 记录与报告：把事件记进当日日志一节（该轮运行起止、计数、被删行标题清单、新增行清单、恢复结果）。同时向主聊天发一条短消息：一两句说清它这轮删了几行（列标题）、加了几行、删除部分已恢复；新增行只列明、不处置，等主代理与用户裁断。
5. 边界：不许改自改进进程本身及其任何文件；不许动备份包；不许改 MEMORY.md 里除恢复缺失行以外的任何内容；恢复拿不准（比如缺失行与合法编辑纠缠不清）时不硬恢复，只报告并记日志，留给主代理处理。
