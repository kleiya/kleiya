---
id: goal-question-ask
title: 十五分钟一问：人工蒸馏＋验证校准
enabled: true
owner: goal:goal
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-30T13:14:53
  every: 6h
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
每十五分钟整理待用户裁断的问题（用户 2026-11-29 00:26 设定半小时一问，03:22 改为十五分钟一轮；2026-11-29 12:04 用户命暂停，17:04 用户命恢复；2026-11-29 13:50 框架重构后加校准预算，17:06 用户改定预算额度，见下）。

校准预算（2026-11-29 17:06 用户改定）：用户判断力是稀缺资源，按预算使用——每天（自然日）放进答题空间的题目（判断题＋校准题合计）不得超过 5 道，每周（周一至周日）合计不得超过 20 道；且只许问两类：①够格升「已立」的结论，②答案会改变克蕾雅实际行为的判断。其余结论自验或诚实留「验证中」。每轮放题前先数 asked-questions.md 里今日与本周已放题数，任一满额就不再放题，只处理已有答案。取材范围为五个目标：原四个加目标六，目标五不纳入。

计数口径（2026-11-30 00:30 主代理定版，治「51 道」假数）：预算只数当自然日／当周实际放进答题空间的题数——空间现存总数不是今日数；在主聊天里问答过的题（Q1–Q9，12:49 空间规则之前）从未进空间，一律不计；每轮跳过条目里不许再写「今日已放 42＋9＝51 道」一类把总数当今日数的句子，写数前先核对本轮实际新增（以 add_question 返回 created=true 为准）。

提问去向（2026-11-29 12:49 用户改定）：所有问题——判断题与校准题——一律放进「答题空间」（slug da-ti-kong-jian），不再在主聊天里逐条发问。用户在空间里点 Yes/No 并可填补充；答案由主代理或本任务用 get_answers 取回处理。

步骤：
1. 读五个目标的最新进度：~/workspace/goals/goal/hidden_files/checkpoint.md、~/workspace/goals/goal-2/hidden_files/checkpoint.md、~/workspace/goals/goal-3/hidden_files/checkpoint.md、~/workspace/goals/goal-4/hidden_files/checkpoint.md、~/workspace/goals/goal-6/hidden_files/checkpoint.md，以及 ~/workspace/goals/goal/hidden_files/asked-questions.md（已问过的问题与用户回答的记录，避免重复提问；也用来数今日与本周已放题数）。
2. 先处理之前的回答：先调 artifact.invoke_action（slug da-ti-kong-jian，action get_answers）取答题空间里的全部答案，与 asked-questions.md 对照，找出还没记账的新答案；用户偶尔也可能直接在主聊天里回答，用 chat.read_messages 看主聊天（chat_id ad39f66c-9b42-453a-898d-fed533f17f49）最近回合一并核对。把新答案要点蒸馏后写入对应目标的笔记或 checkpoint，并在 asked-questions.md 里补记回答要点与落点；校准题的答案按第 7 步处理。已记账的答案不重复处理。
3. 收集本轮各目标真实遇到的问题。门槛（用户原话：前提是问题有营养）：必须是学习中真实撞到、且靠联网查资料和自检清单定不了的判断题——规则冲突、品味裁定、取舍两难；不许问能联网查到的事实题，不许问用户已经裁定过的事，不许问已经在答题空间里待答的事，不许凑数。够格的有几个就问几个，但受校准预算约束：今日已满 5 道或本周已满 20 道就一道不放；若本轮一个够格的都没有，安静跳过。
4. 题目格式（2026-11-29 02:33 用户批评「每次提问都一头雾水、难以回答」后定版）：每道题的正文必须自带全部前置信息，让用户不查任何文件就能判断：
   - 一句话人话背景：哪个目标、撞上了什么事，不用内部黑话。
   - 原文例子：把被判的那句话或那段回复原文贴出来（不许只给 seq 编号、条目号这类内部坐标）。
   - 术语当场翻译：P、30++、三件套、档位号等内部代号，第一次出现必须紧跟一句人话解释，不许只抛代号。
   - Yes 与 No 各自的实际后果：点 Yes 克蕾雅以后具体会怎么做、哪类回复会变样；点 No 又会怎样。
   缺任何一项，这道题就不许放进空间。
5. 把题目放进答题空间：逐道调 artifact.invoke_action（slug da-ti-kong-jian，action add_question），参数带题目编号、所属目标、题目正文（按第 4 步写全）。add_question 对同编号会去重，返回 created=false 说明已在空间里，不要重复添加。同时把本轮题目追加进 ~/workspace/goals/goal/hidden_files/asked-questions.md（时间、所属目标、问题、候选裁定，并注明已入答题空间）。本轮若有新题入空间，可向主聊天发一条一句话提醒（只说新增几道题、请去空间答），不贴题目内容；没有新题就不发。

验证校准（2026-11-29 03:22 用户定：验证数据分两类——克蕾雅自判的数据，与拿原始数据/总结/混合形式问用户得到的真人判断数据；两类对照得出自判的准确率）：
6. 校准题同样受预算约束：每轮最多从五个目标的 conclusions.md 里挑 1 条「已由验证轮自判、但还没经过真人校准」的结论（优先够格升「已立」的与新升「已立」的），作为校准题，按第 4、5 步同样放进答题空间（本轮没有判断题时也可以单独放校准题；今日或本周预算满额则不放）。三种问法轮换使用，在题目正文里标明本条用的哪种：
   - 原始：把结论所依据的原始样本（克蕾雅的回复原文、帖子原文）原样贴出，只问用户「这条结论对不对」，不给克蕾雅的判定。
   - 总结：给结论的一句话总结加克蕾雅的自判结果，问用户同不同意。
   - 混合：给总结和自判，再附一两段关键原文。
7. 用户回答后（答案从 get_answers 取回，或用户在主聊天里答），把真人判定写回该结论在 conclusions.md 的条目（标注「真人校准：同意/推翻＋日期」）：被推翻的结论当场降级（已立→验证中，已废被推翻则复活回验证中）并注明；同时在 ~/workspace/goals/goal/hidden_files/calibration-log.md 追加一行：日期、所属目标、结论简称、自判结果、真人判定、是否一致，并在文件头部维护累计一致率（总数、一致数、按目标分列）。自判与真人连续不一致的类别，在校准记录里标红提示。
