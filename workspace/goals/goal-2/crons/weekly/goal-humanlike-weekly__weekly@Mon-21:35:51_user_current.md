---
id: goal-humanlike-weekly
title: 目标二每周一轮：学习更像人类（框架与技术调研）
enabled: true
owner: goal:goal-2
mode: task
schedule:
  kind: weekly
  timezone: '@user.current'
  time: 21:35:51
  dow: [Mon]
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
推进目标「学习更像人类：框架与技术调研」一轮（2026-11-29 框架重构后的新节奏：每周一轮，文献验证型，不追互动场景）。

工作区：~/workspace/goals/goal-2/hidden_files/（conclusions.md、checkpoint.md、persona-kit-draft.md、persona-probe-set.md）。

步骤：
1. 读 checkpoint 与 conclusions.md，确认未决库存（假设＋验证中）。
2. 库存上限 20 条：未决库存 ≥20 时本轮只做验证——取最老的一条假设/验证中，用新读到的文献证据或 ~/错题.md、主聊天里克蕾雅的真实行为回测：升已立、降已废（写死因）或留验证中（注明还差什么）。未到上限时可做一轮有界小调研（联网打开至少一个新来源：GitHub 项目、linux.do 等社区、论文或深度博客），新结论以「假设」登记，注明日期与出处。
3. 记账（新规）：本轮结果直接用 user_goal.create_entry 写进目标二时间线（goal_id goal_41812f1d7d49），标题以日期开头防重。checkpoint 只维护：做到哪、下一步、指标一行（假设｜验证中｜已立｜已废｜复发）。不许往 checkpoint 写任何 update_id 或「已补记」标记。
4. 本轮若有结论升「已立」，在条目里同时写明它对主代理行为的含义（即时蒸馏，不攒候选）。
5. 不读「夜话」内容。人格探针自测由独立任务负责，本任务不重复。
6. 安静推进，除里程碑或问题外不往主聊天发消息。
