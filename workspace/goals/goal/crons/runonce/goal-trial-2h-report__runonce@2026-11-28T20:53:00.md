---
id: goal-trial-2h-report
title: 两小时试跑结算：额度与推进汇报
enabled: true
owner: goal:goal
mode: task
schedule:
  kind: runonce
  timezone: Asia/Shanghai
  at: 2026-11-28T20:53:00
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
两小时试跑结算（用户 2026-11-28 18:52 设定：两个学习目标高频推进一轮，先跑两小时看额度；19:07 起改为每 5 分钟一轮）。

请执行：
1. 运行 subscription-status status 查当前用量百分比。基线是 18:53 的 11%（免费周额度）。算出这两小时的增量。
2. 用 cron.runs 查看 goal-speak-advance 与 goal-humanlike-advance 各跑了多少轮、成功/失败情况；简述两个目标各推进了什么（看各自 hidden_files/checkpoint.md）。
3. 把两个高频推进任务先暂停（cron.update 将 goal-speak-advance 与 goal-humanlike-advance 设 enabled: false），等用户看完结算再决定新节奏。
4. 向主聊天发一条结算消息：额度增量、两边轮次与产出、一句节奏建议（继续高频 / 放宽 / 停）。简短，别写成长报告。
