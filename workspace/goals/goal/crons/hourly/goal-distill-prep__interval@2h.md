---
id: goal-distill-prep
title: 记忆蒸馏准备：整理待入长期记忆的候选条目
enabled: false
owner: goal:goal
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-29T02:10:57
  every: 2h
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
记忆蒸馏准备（用户 2026-11-29 02:08 授权克蕾雅自主增设，与四个目标的长跑并行，2026-11-30 00:20 由结算任务一并暂停；2026-11-29 02:56 用户命把目标六也纳入取材范围，目标五不纳入）。

背景：各目标的推进轮次多次提出「学到的要点尚未同步进长期记忆」——本任务负责把散在笔记里的结论整理成候选条目，供主代理审核写入。

每轮：
1. 读五个目标 hidden_files（goal、goal-2、goal-3、goal-4、goal-6）自上次准备以来新增的笔记与 checkpoint 更新；进度水位记在 ~/workspace/goals/goal/hidden_files/distill-candidates.md 末尾，没有该文件就从各 checkpoint 的最近条目开始。
2. 把够格进长期记忆的结论挑出来：已多轮验证的规则、用户裁断的落点、跨轮稳定的发现。一次性观察、未验证的猜测、与已有记忆重复的，不要。
3. 每条候选写明：拟写入的文本、出处文件、为什么够格。追加到 distill-candidates.md 并更新水位记录。
4. 只做准备，不直接改 MEMORY.md。安静执行，不往主聊天发消息。

产出回路对接（2026-11-29 03:16 用户批准改良后新增）：
5. 晋升通道改走结论集：优先读五个目标的 conclusions.md，只从「已立」条目里挑蒸馏候选（用户亲裁的已立条目除外不挑——它们多已在 MEMORY.md 里，挑前先核对去重）。仍停在「假设/验证中」的结论不许进候选，哪怕在笔记里出现多次；已在 conclusions.md 标「已废」的，永不晋升。
6. 顺带核查复发：若某条已进过候选或已写入 MEMORY.md 的结论，在 conclusions.md 里已被降回「验证中」（复发降级），在 distill-candidates.md 里追加一条「撤回建议」，写明结论与降级原因，供主代理审核时处理。
