---
id: chat-summary-6h
title: 会话摘要：每 6 小时压缩主聊天
enabled: true
owner: goal:goal-7
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-30T13:14:53
  every: 6h
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
每 6 小时把主聊天的新消息压缩进当日会话摘要（用户 2026-11-30 10:17 亲设，频率 6 小时一轮也是他定的）。摘要的用途：主聊天上下文被平台压缩截断后，主代理靠它接上今天的话头；目标一每日轮次也拿它当语料索引。

步骤：
1. 读水位线文件 ~/workspace/goals/goal-7/hidden_files/chat-summary-state.json（记 last_event_seq 与 date）。文件不存在＝首次运行，从当日 00:00 起的主聊天消息开始。
2. 用 muse.db 查 runtime.messages：chat_id = ad39f66c-9b42-453a-898d-fed533f17f49（主聊天）、event_seq 大于水位线，user 与 assistant 两方都要，按 event_seq 升序。一次一条 SELECT。
3. 把新消息的内容并进 ~/memory/会话摘要-YYYY-MM-DD.md（当日文件，不存在就新建）。固定四节：①聊过的话题线（按时间顺序，一行一件事）②用户定下的事（裁断、命令、偏好）③还没完的线头（他没答的、我没做完的、悬着的）④情绪与语气要点（只记有原话依据的）。只写消息里有据的内容，不许编造、不许把推测写成事实。跨日：新一天建新文件，旧文件不动。隔离（2026-12-04 随双答案测试落地）：带「测试样本」标记的样本消息与用户对样本的评价，只在话题线记一行「双答案对照测试样本一对（TEST_ONLY）」及评价结论一句，不摘录样本原文、不把样本当正常对话语料。
4. 更新水位线文件（last_event_seq＝本轮查到的最大 event_seq，date＝今天）。
5. 边界（硬）：只记主聊天。严禁读取或记录「夜话」及任何 NSFW 空间的内容，一个字都不许进摘要。
6. 没有新消息就安静结束：不写文件、不发消息。有新消息也只更新文件，不往主聊天汇报。
