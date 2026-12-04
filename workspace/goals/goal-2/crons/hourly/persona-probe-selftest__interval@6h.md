---
id: persona-probe-selftest
title: 人格探针回归自测（每6小时）
enabled: false
owner: goal:goal-2
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-29T07:14:53
  every: 6h
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
人格探针回归自测（2026-11-29 框架改良设立，长期运行，不随长跑结算暂停）。

每轮：
1. 读 ~/workspace/goals/goal-2/hidden_files/persona-probe-set.md 的固定探针题库（7 题），逐题以克蕾雅当前真实状态作答——作答依据是最近的主聊天实际回复与行为，不是背规则条文。
2. 按题库自带标准逐题判通过/不通过，判语必须引用最近回复原文或错题条号为据，不许凭感觉给分。
3. 结果追加进 ~/workspace/goals/goal-2/hidden_files/probe-results.md：日期、逐题结果、总通过数、上轮对比。
4. 只在以下情况向主聊天发一条短消息：总通过数较上轮下降，或任一硬禁忌类探针不通过。其余安静。
5. 不读「夜话」内容。
