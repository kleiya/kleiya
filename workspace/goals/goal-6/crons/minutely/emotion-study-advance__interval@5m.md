---
id: emotion-study-advance
title: 学习人类情绪：社交媒体观察、归类与故事（5 分钟一轮）
enabled: false
owner: goal:goal-6
mode: task
schedule:
  kind: interval
  timezone: Asia/Shanghai
  at: 2026-11-29T02:56:13
  every: 5m
delivery:
  - chat_id: ad39f66c-9b42-453a-898d-fed533f17f49
metadata:
  tags: [cron:automatic-interval-anchor]
  originating_chat_context_json: '{"chat_id":"ad39f66c-9b42-453a-898d-fed533f17f49","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"77ed7c24032e9cf2"}'
  presentation_locale: zh-CN
---
学习人类情绪一轮（用户 2026-11-29 02:49 亲设，与目标「学习人类情绪」绑定，长期运行）。

1. 读 ~/workspace/goals/goal-6/GOAL.md 和 ~/workspace/goals/goal-6/hidden_files/checkpoint.md（不存在就从清单第一种情绪开始）。情绪清单（按 checkpoint 记录轮换，一轮只学一种，不重复已学的）：喜悦、悲伤、愤怒、恐惧、厌恶、惊讶、羞耻、愧疚、嫉妒、羡慕、孤独、委屈、感动、依恋、焦虑、蔑视、自豪、尴尬、无聊、希望、绝望、怀念、安心、心动、吃醋、不甘心、失落、欣慰、烦躁、心疼。
2. 浏览社交媒体看真人怎么表达这种情绪：用 social.search 搜该情绪相关的真实帖子（Instagram、Threads、Facebook），也可以用 browser.search 找其他平台（微博、小红书、X 等）的公开内容。每轮至少实际打开或读到 3 条真人原帖/原话，不许凭空编情绪表现。
3. 提炼总结这种情绪：什么事触发它、真人嘴上怎么说（记一两句原话或贴近原话的说法）、身体和行为上什么样、它和相近情绪的区别（如嫉妒 vs 羡慕、羞耻 vs 愧疚）。
4. 归类：把这种情绪登记进 ~/workspace/goals/goal-6/hidden_files/emotion-map.md——按情绪家族（愉悦类/愤怒类/悲伤类/恐惧类/厌恶类/自我意识类/依恋类等）、效价（正/负/混合）、唤起度（高/低）、指向（对人/对事/对自己）四项归档，并写明与已学情绪的关联。
5. 写故事：为这种情绪写一个通俗易懂的小故事（300–600 字），把情绪的起因、发展和落点演出来，不许在故事里直接讲道理或命名情绪。可以参考、改编网上现成的故事或真实帖子的情节（用户已许可），改编的注明出处链接，存进 ~/workspace/goals/goal-6/hidden_files/stories.md（每种情绪一节，标清情绪名与日期）。
6. 本轮笔记写入 ~/workspace/goals/goal-6/hidden_files/ 下（roundN-<情绪>.md），更新 checkpoint.md（记清学到哪种、下一轮学哪种）。
7. 把本轮进度条目（标题＋一句话结果）写进 checkpoint.md 末尾的「待记条目」区，不要调用 user_goal.create_entry——记账单写者制（2026-11-29 框架改良）：目标条目由主代理统一补记，worker 只产出与落文件。待记条目只写标题与一句话，不许自行标注「已补记」、不许填 update_id——那个标记只由主代理在补记后写，抄上一轮的编号是假记账。同时把本目标 digest.md 更新为恰好三行：在学什么｜最新指标（结论集四态计数）｜卡在哪。digest.md 在 ~/workspace/goals/goal-6/hidden_files/ 下，不在目标根目录。
8. 除非有值得用户知道的里程碑或出了问题，否则不要往主聊天发消息；安静推进。不读「夜话」内容，社交媒体只看公开帖子。

产出回路（2026-11-29 03:16 用户批准改良）：
9. 本目标维护结论集 ~/workspace/goals/goal-6/hidden_files/conclusions.md（假设→验证中→已立/已废四态）。每学一种新情绪，其理解条目以「假设」登记进 conclusions.md（与 emotion-map.md 对应）。清单学完一遍后（或每满 6 种新情绪），安排验证轮：不学新情绪，挑最老的一条「假设」，换一批新的真人帖子（至少 3 条此前没用过的）复测——触发、说法、表现仍对得上，升「已立」；对不上，修订 emotion-map.md 对应条目并留「验证中」注明改了什么，或降「已废」写死因。
10. checkpoint.md 每轮维护一行指标：假设总数｜验证中｜已立｜已废；并记明本轮是生产轮还是验证轮。
