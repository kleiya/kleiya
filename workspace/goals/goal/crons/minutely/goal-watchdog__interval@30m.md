---
id: goal-watchdog
title: 长跑巡检：任务健康与额度监控
enabled: false
owner: goal:goal
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-29T02:23:41
  every: 30m
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
长跑巡检（用户 2026-11-29 02:08 授权克蕾雅自主增设，与四个目标的长跑并行，2026-11-30 00:20 由结算任务一并暂停；2026-11-29 02:56 用户命把目标六也纳入巡检范围，目标五不纳入）。

每轮：
1. 用 cron.runs 查 goal-speak-advance、goal-humanlike-advance、goal-corpus-advance、goal-needed-advance、goal-question-ask、emotion-study-advance 的最近运行：有无失败、是否长时间无成功运行。
2. 运行 subscription-status status 查免费周额度与额外 token 池（Additional tokens）的用量。
3. 只在以下情况向主聊天发一条短消息：任一任务连续失败 ≥2 次；任一推进任务超过 20 分钟没有成功运行（疑似卡死）；免费周额度 ≥90%；额外 token 池开始被消耗（只报第一次）。其余情况安静。
4. 每轮把检查结果一行记进 ~/workspace/goals/goal/hidden_files/watchdog-log.md（含额外 token 池是否已开始消耗的标记，防重复报告）。
