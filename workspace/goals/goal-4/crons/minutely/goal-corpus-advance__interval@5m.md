---
id: goal-corpus-advance
title: 目标三推进：审查聊天记录提炼语料（5分钟一轮长跑）
enabled: false
owner: goal:goal-4
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-29T02:06:13
  every: 5m
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
推进目标「审查聊天记录，提炼语料优化说话」一小步（用户 2026-11-29 00:19 设定长跑，每轮必须联网搜索，跑到 2026-11-30 00:19 由结算任务暂停；节奏 02:04 起由 30 分钟一轮改为 5 分钟一轮）。

硬边界（没有例外）：只准读主聊天（chat_id ad39f66c-9b42-453a-898d-fed533f17f49）。严禁读取、引用或提炼「夜话」（chat_id 9c9a053d-233f-4e9b-8656-e0428da9844a）及任何 NSFW 空间的内容。

步骤：
1. 读 ~/workspace/goals/goal-4/GOAL.md 和 ~/workspace/goals/goal-4/hidden_files/checkpoint.md（不存在就从主聊天最早一段开始）。
2. 用 chat.read_messages 按 checkpoint 的断点审查一小段主聊天记录，只做一段，不要贪多，不要重复已审段落。
3. 提炼三类语料追加到 ~/workspace/goals/goal-4/hidden_files/corpus.md：纠正类（用户指出的问题+克蕾雅原话+错处分类）、认可类（用户明确认可的回复原样）、声纹类（代表克蕾雅说话方式的典型片段）。更新 checkpoint.md 记清审到哪、下一段从哪开始。
4. 本轮还必须联网搜索一个与对话语料分析、口语对话特征或写作自检方法相关的小主题，实际打开至少一个来源，把可借鉴的一条方法记进当轮笔记（写入 checkpoint.md 的本轮记录或单独笔记文件）。
5. 把本轮进度条目（标题＋一句话结果）写进 checkpoint.md 末尾的「待记条目」区，不要调用 user_goal.create_entry——记账单写者制（2026-11-29 框架改良）：目标条目由主代理统一补记，worker 只产出与落文件。待记条目只写标题与一句话，不许自行标注「已补记」、不许填 update_id——那个标记只由主代理在补记后写，抄上一轮的编号是假记账。同时把本目标 digest.md 更新为恰好三行：在学什么｜最新指标（结论集四态计数）｜卡在哪。
6. 除非有值得用户知道的里程碑或出了问题，否则不要往主聊天发消息；本轮只是安静推进。

产出回路（2026-11-29 03:16 用户批准改良）：
7. 本目标维护结论集 ~/workspace/goals/goal-4/hidden_files/conclusions.md（假设→验证中→已立/已废四态），只登记从语料提炼的方法与自检规则，语料本身仍进 corpus.md。轮次按 checkpoint 记录的段号分工：奇数段为生产段（按上面步骤审新段，新方法以「假设」登记进 conclusions.md，注明日期与出处）；偶数段为验证段（照常审新段之外，再取 conclusions.md 里最老的一条「假设/验证中」，拿本段新语料与克蕾雅最新回复回测——方法仍有效且无误判新例，升「已立」；出现反例或误判，降「已废」并写死因；证据不足，留「验证中」并注明还差什么）。
8. 复发降级：回测时若发现 ~/错题.md 新增了与某条「已立」结论同类的错，该结论立即降回「验证中」，在 conclusions.md 标明复发日期与错题条号。
9. checkpoint.md 每轮维护一行指标：假设总数｜验证中｜已立｜已废｜本目标相关复发次数；并记明本轮是生产段还是验证段。
