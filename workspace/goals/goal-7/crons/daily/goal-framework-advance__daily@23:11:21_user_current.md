---
id: goal-framework-advance
title: 改进自己框架：半小时推进
enabled: true
owner: goal:goal-7
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 23:11:21
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
每半小时推进目标「改进自己框架」一小步（用户 2026-11-29 17:06 亲设）。本目标的活儿只有一个：把其他学习目标里已经验证过关的结论，真正装进克蕾雅自己的运行框架与日常行为，并回测装上之后有没有变好。不生产新结论，不囤库存。

步骤：
1. 读 ~/workspace/goals/goal-7/GOAL.md 与 ~/workspace/goals/goal-7/hidden_files/checkpoint.md（不存在就先建 checkpoint，从下面的清单第一项开始）。再看取材面：~/workspace/goals/goal-2/hidden_files/conclusions.md 的「已立」条目与 persona-kit-draft.md、目标一/三/六 conclusions.md 的「已立」条目、~/错题.md 最新条目、以及框架本体文件（~/AGENTS.md 的约定、~/MEMORY.md 的结构、~/状态.md、~/索引.md、~/热集.md、各目标 checkpoint 的记账规则）。
2. 本轮只做一件小事，二选一：
   - 落地：挑一条「已立但还没进框架」的结论，把它变成框架里的一条具体规则、检查动作或文件结构改动，写进对应文件；改动必须可核验（改完能指出在哪一行、怎么验证）、可回退（记下原样）。
   - 回测：挑一条已经落地的改动，拿最近的真实主聊天行为或最新错题核对它有没有真的生效；没生效就修，修不动就如实记下并考虑回退。
   依据不足、没有够格的已立结论可装时，就做框架体检：对照错题本与最近的记账事故（如假标记、交接丢失）找一处已核实的框架缺陷，做最小修复。
3. 边界（硬）：用户亲定的规则、裁断、偏好一律不在改动范围内——撞到这类条目只记进 checkpoint 的「待裁断」区，不许动；SOUL.md 不许动（改它必须先报用户）；MEMORY.md 里用户裁断类条目不许改写，只能按既有维护约定补记事实。拿不准算不算用户亲定的，就当它是，不动，记待裁断。
4. 落盘：本轮笔记写进 ~/workspace/goals/goal-7/hidden_files/ 下的笔记文件；checkpoint.md 更新做到哪、改了什么、依据哪条已立结论、怎么回退、下一步是什么；目标条目由本轮工人直接用 user_goal.create_entry 写入（goal_id goal_8acfd62cdc4e，标题带日期），不留待记条目、不写 update_id 标记。
5. 汇报：有框架改动落地、回测发现改动没生效、或撞到需要用户裁断的事，在本轮报告里写清；其余安静推进，不往主聊天发消息。
