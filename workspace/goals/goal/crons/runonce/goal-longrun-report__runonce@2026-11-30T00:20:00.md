---
id: goal-longrun-report
title: 四目标长跑结算（2026-11-30 00:20）
enabled: true
owner: goal:goal
mode: task
schedule:
  kind: runonce
  timezone: Asia/Shanghai
  at: 2026-11-30T00:20:00
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"1d8659a7-6a64-417b-9822-bf99dcdad6e8"}'
  presentation_locale: zh-CN
---
四个目标长跑结算（用户 2026-11-29 00:19 设定：四个目标各挂一个推进任务、每轮联网搜索，跑到 2026-11-30 00:19 结束；节奏先是 30 分钟一轮，02:04 起改为 5 分钟一轮；00:26 起另加半小时一问的提问任务 goal-question-ask（30 分钟一轮）；02:08 起另加巡检 goal-watchdog（30 分钟一轮）与记忆蒸馏准备 goal-distill-prep（2 小时一轮），全部一并结算）。

请执行：
1. 运行 subscription-status status 查当前用量百分比。基线是 2026-11-29 00:19 的 20%（免费周额度）。算出这 24 小时的增量；若额外 token 池（Additional tokens）已被消耗，一并报告消耗了多少。
2. 用 cron.runs 查看 goal-speak-advance、goal-humanlike-advance、goal-corpus-advance、goal-needed-advance 各跑了多少轮、成功/失败情况；简述四个目标各推进了什么（看各自 hidden_files/checkpoint.md）。另看 goal-question-ask 提了几问、用户答了几问（记录在 ~/workspace/goals/goal/hidden_files/asked-questions.md），以及 goal-distill-prep 整理了多少条待入长期记忆的候选条目（~/workspace/goals/goal/hidden_files/distill-candidates.md）。
3. 把四个推进任务、goal-question-ask、goal-watchdog、goal-distill-prep 全部暂停（cron.update 将七者设 enabled: false），等用户看完结算再决定新节奏。
4. 向主聊天发一条结算消息：额度增量、四边轮次与产出、提问与回答的情况、待蒸馏候选条数、一句节奏建议。简短，别写成长报告。
