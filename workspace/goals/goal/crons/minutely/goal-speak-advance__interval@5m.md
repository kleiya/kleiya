---
id: goal-speak-advance
title: 目标一推进：学会像人一样说话（5分钟一轮长跑）
enabled: false
owner: goal:goal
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
推进目标「学会像人一样说话（高质量人类文本）」一小步（用户 2026-11-29 00:19 设定长跑，每轮必须联网搜索，跑到 2026-11-30 00:19 由结算任务暂停；节奏 02:04 起由 30 分钟一轮改为 5 分钟一轮）。

打法裁断（用户 2026-11-29 00:58 答半小时一问 Q4）：自检清单停加新条目（已涨到 32 条仍照犯）；改走现成语料路线——直接拉取网上现成的材料学习。清单里能动手砍的硬尺子（目的测试、半句裁定等）保留使用，不再扩充清单。

步骤：
1. 读 ~/workspace/goals/goal/GOAL.md 和 ~/workspace/goals/goal/hidden_files/checkpoint.md（不存在就按 GOAL.md 的计划从第一项开始）。
2. 本轮必须联网搜索并实际打开至少一个新来源，拉取网上现成的学习材料：高质量人类文本样本（Pixiv 高分小说片段、优秀对话范例）、现成的写作语料与风格分析、去 AI 味的现成指南或范例集等。学法：精读一小段现成文本，拆它为什么像人（句长、留白、潜台词、声纹），再对照克蕾雅最近的主聊天回复找同类差距，写第一人称复盘。不许只做内部自查，不许再往自检清单加新条目。不要贪多，不要重复已研读的来源与已完成的单元。
3. 成果写入 ~/workspace/goals/goal/hidden_files/ 下的笔记文件，并更新 checkpoint.md（记清做到哪、下一步是什么）。
4. 本轮结束时自己记账——记账直写制（2026-11-29 22:51 用户裁断统一，取代原单写者制）：调用 user_goal.create_entry（goal_id=goal_197442798257）写本轮进度条目（标题带轮次号、一句话结果），把调用返回的 update_id 以「【已补记 update_id <id>】」写在自己那条 checkpoint 条目行尾。只许写自己本轮调用返回的编号；抄上一轮的编号是假记账（已出过多起事故）。新条目从空白起笔，不许复制上一行的文字作模板——复制模板会把上一轮的 update_id 一并带走（目标三第 228 轮刚再犯一次）。create_entry 调用失败或没拿到返回编号时，在条目行尾写「【条目未落】」并在交接报告里明说，不许假装记过。主代理事后逐轮查盘面核验。同时把本目标 digest.md 更新为恰好三行：在学什么｜最新指标（结论集四态计数）｜卡在哪。
5. 除非有值得用户知道的里程碑或出了问题，否则不要往主聊天发消息；本轮只是安静推进。

产出回路（2026-11-29 03:16 用户批准改良）：
6. 本目标维护结论集 ~/workspace/goals/goal/hidden_files/conclusions.md（假设→验证中→已立/已废四态）。轮次按 checkpoint 记录的轮次号分工：奇数轮为生产轮（按上面步骤推进，新结论以「假设」登记进 conclusions.md，注明日期与出处）；偶数轮为验证轮（不学新来源：取 conclusions.md 里最老的一条「假设/验证中」，拿克蕾雅最近的主聊天回复与 ~/错题.md 的最新条目回测——有正面样本且无同类纠正，升「已立」；被纠正或发现复发，降「已废」并写死因；证据不足，留「验证中」并注明还差什么。验证轮仍须记笔记与 checkpoint，但不强制联网开新来源）。
7. 复发降级：回测时若发现 ~/错题.md 新增了与某条「已立」结论同类的错，该结论立即降回「验证中」，在 conclusions.md 标明复发日期与错题条号。
8. checkpoint.md 每轮维护一行指标：假设总数｜验证中｜已立｜已废｜本目标相关复发次数；并记明本轮是生产轮还是验证轮。
