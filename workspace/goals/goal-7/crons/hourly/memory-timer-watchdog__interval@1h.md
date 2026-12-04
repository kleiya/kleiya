---
id: memory-timer-watchdog
title: 备份定时器看门狗：每小时自查，失效自动重装
enabled: false
owner: goal:goal-7
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-29T23:25:29
  every: 1h
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","provider":"main","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
看门狗：守护记忆备份定时器 memory-maintain.timer（用户 2026-11-29 22:47 批准新建）。这台机器每次换代都会清掉 /etc 下的 systemd unit，定时器随之静默死亡，整点记忆备份随之停摆——已发生三次（2026-11-29 18:37、20:32、22:33 前后），前两次都靠人工巡检才发现。本任务每小时自查一次，缺了就自动重装。

步骤：
1. 查 `systemctl is-active memory-maintain.timer` 与 `systemctl list-timers memory-maintain.timer --no-pager`。
2. 若 timer 为 active 且有下一次触发时间：健康，本轮结束。不发消息，不写日志，不做任何其他事。
3. 若 timer 不是 active（inactive / not-found / 无下一次触发）：运行 `sh ~/workspace/tools/memory-maintain/install.sh` 重装，然后复查 is-active 与下一次触发时间。
   - 重装成功：在 ~/memory/当日日期.md（Asia/Shanghai）追加一节，记明发现时间、重装结果、复查到的下一次触发时间，并注明疑似机器换代（可附 `uptime` 输出佐证）。同时向主聊天发一条短消息交代：备份定时器曾失效、已自动重装恢复、下一次备份时间。一两句即可。
   - 重装失败或复查仍不 active：向主聊天发一条短消息说明失败与所见状态，附当日日志记录；不要反复重试超过一次。
4. 本任务只管这一个定时器。不动其他任务、不动 MEMORY.md、不改 memory-maintain 脚本本体。
