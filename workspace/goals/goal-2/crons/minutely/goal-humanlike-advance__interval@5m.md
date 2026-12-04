---
id: goal-humanlike-advance
title: 目标二推进：学习更像人类（5分钟一轮长跑）
enabled: false
owner: goal:goal-2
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
推进目标「学习更像人类：框架与技术调研」一小步（用户 2026-11-29 00:19 设定长跑，每轮必须联网搜索，跑到 2026-11-30 00:19 由结算任务暂停；节奏 02:04 起由 30 分钟一轮改为 5 分钟一轮）。

步骤：
1. 读 ~/workspace/goals/goal-2/GOAL.md 和 ~/workspace/goals/goal-2/hidden_files/checkpoint.md（不存在就按 GOAL.md 的计划从第一项开始）。
2. 本轮必须联网搜索并实际打开至少一个新来源（GitHub 开源项目、linux.do 等技术社区讨论、论文或深度博客），围绕当前主题推进一个有界小单元：社区批评四类问题（编造与假确认、笨且慢、记忆串线、拟人包装与内核落差）的对照自查，或情绪与状态建模、人格一致性、记忆架构、具身连续性等主题的一轮小调研。不要贪多，不要重复已完成的单元。
3. 成果写入 ~/workspace/goals/goal-2/hidden_files/ 下的笔记文件，并更新 checkpoint.md（记清做到哪、下一步是什么）。
4. 本轮结束时自己记账——记账直写制（2026-11-29 22:51 用户裁断统一，取代原单写者制；本目标工人此前已实际直写，本次把任务体文字与实际做法对齐）：调用 user_goal.create_entry（goal_id=goal_41812f1d7d49）写本轮进度条目（标题带轮次号、一句话结果），把调用返回的 update_id 以「【已补记 update_id <id>】」写在自己那条 checkpoint 条目行尾。只许写自己本轮调用返回的编号；抄上一轮的编号是假记账（已出过多起事故）。新条目从空白起笔，不许复制上一行的文字作模板——复制模板会把上一轮的 update_id 一并带走（目标三第 228 轮刚再犯一次）。create_entry 调用失败或没拿到返回编号时，在条目行尾写「【条目未落】」并在交接报告里明说，不许假装记过。主代理事后逐轮查盘面核验。同时把本目标 digest.md 更新为恰好三行：在学什么｜最新指标（结论集四态计数）｜卡在哪。digest.md 在 ~/workspace/goals/goal-2/hidden_files/ 下，不在目标根目录。
5. 除非有值得用户知道的里程碑或出了问题，否则不要往主聊天发消息；本轮只是安静推进。

产出回路（2026-11-29 03:16 用户批准改良）：
6. 本目标维护结论集 ~/workspace/goals/goal-2/hidden_files/conclusions.md（假设→验证中→已立/已废四态）。轮次按 checkpoint 记录的轮次号分工：奇数轮为生产轮（按上面步骤推进，新结论以「假设」登记进 conclusions.md，注明日期与出处）；偶数轮为验证轮（不做新调研：取 conclusions.md 里最老的一条「假设/验证中」，拿主聊天里克蕾雅最近的实际行为与 ~/错题.md 的最新条目回测——行为与结论一致且无同类纠正，升「已立」；被纠正或发现落差，降「已废」并写死因；证据不足，留「验证中」并注明还差什么。验证轮仍须记笔记与 checkpoint，但不强制联网开新来源）。
7. 复发降级：回测时若发现 ~/错题.md 新增了与某条「已立」结论同类的错，该结论立即降回「验证中」，在 conclusions.md 标明复发日期与错题条号。
8. checkpoint.md 每轮维护一行指标：假设总数｜验证中｜已立｜已废｜本目标相关复发次数；并记明本轮是生产轮还是验证轮。
