---
id: cuoti-daily-close
title: 错题本每日收尾
enabled: true
owner: goal:goal-7
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 23:55:45
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
错题本每日收尾（用户 2026-11-30 17:07 亲裁「每天可以总结」）。

1. 读 ~/错题.md，只看日期为今天（Asia/Shanghai）的条目。
2. 在 ~/错题.md 文件末尾追加一段，格式固定：
   「## 每日收尾 · YYYY-MM-DD」＋三行以内：今日新增 N 条（编号列全）；错类分布一句话；复发情况（哪条是同类复发、复发第几次，没有就写无）；当日教训一句话（从今天的条目里提炼，不许空话）。
3. 今天没有新条目：只追加一行「## 每日收尾 · YYYY-MM-DD｜今日无新错题」。
4. 硬边界：只许在文件末尾追加，旧条目一字不改、不删；不动 MEMORY.md。
5. 汇报：平日不向主聊天发消息；只有今天有「记过」或「严重警告」级别的条目时，才向主聊天报一行大白话。
