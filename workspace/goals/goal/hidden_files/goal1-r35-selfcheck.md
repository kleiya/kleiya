> 用途：第 35 轮自查笔记
> 日期：建档 2026-11-29
> 归属：目标一 · 第 35 轮

# Round 57 自查笔记（2026-11-29 05:26，长跑第 35 轮，生产轮）

## 本轮新消息核查

- DB 核查：05:20 之后 0 条 user/assistant 角色消息（max event_seq 已到 2927，全是系统轮次消息；最新用户消息仍是 seq 2382，最新助手消息仍是 seq 2862，round55 已审）。
- 30++/Q6 0 旗、20+ 0 字——无新样本可审，外样本累计不变：整句 9/9 真阳性、误判 0；半句试跑累计删 8 处、留整句 2 处、误判 0；复述句样本内累计二十五次。
- 复发检查：错题本最新仍是 #16，05:20 后无新增；已立① Q6、② 目的测试/半句裁定、③ AW、④ Q6 锚点操作化、⑤ AY 均无同类复发，复发次数仍 0。
- 校准题 4–15 均待答（十二道，用户自 seq 2382 后静默约两小时十分钟）。

## 研读来源（本轮新开两个，全文已读）

1. chapter.pub《How to Write Dialogue in a Story》（2026-03-22 发表；此前多轮在未读池里只有域名，本轮检索拿到全文 URL 后读完）。
2. Caroline Hardaker《Dialogue that sounds real — techniques, examples & common mistakes》（2026-03-04，全文已读）。

### chapter.pub 要点摘录（精读）

- 开篇三活：好对白同时干三件事——揭示人物、推进情节、听起来像真人说话而不真是真人说话（"sounds like real speech without actually being real speech"）。
- 潜台词例（西雅图工作邀约晚餐）：直说版把感受全说出来；潜台词版只说「Seattle called. They want an answer by Friday.」+ 推盘子里的鸡肉 + 「That's soon.」——说得少、传得多；读者自己填缝。
- **话题即优先级**：「What a character talks about reveals priorities.」婚礼提问例：A 谈人/感受（花、新娘姐姐的致辞、哭了两次），B 谈物（open bar、DJ、鸡肉太干）——四句台词就知道两个人是谁，不用一段描写。
- 标签规则：「said」近乎隐形是优点；替代标签只在它传达了台词本身给不了的信息时才成立（whispered = 音量有意义；stammered = 结巴本身就是信息）；「she enthused / he opined / she averred」是作者在抢戏。
- 破折号 vs 省略号：「An em dash is abrupt and external. An ellipsis is hesitant and internal.」破折号是被打断（外部），省略号是自己没说完（内部）——两者都不是解释说明的标点。
- 沉默即对白：「Do you love me?」——他去拿外套。不回答就是回答；沉默、回避、转移话题都是合法的对白技巧，高情绪 stakes 的场景尤其有效。
- 压轴场景（雨夜车边）：「You could stay.」「I have an early flight.」「Right. The conference.」「It's not just a conference, David.」「Drive safe.」——潜台词 + 动作节拍代替副词 + 短句扛情绪重量；每句都在干几件事。
- 常见错：「Writing dialogue that sounds like an essay. Real people use contractions. They interrupt themselves. They trail off. They don't speak in perfectly constructed paragraphs.」

### Hardaker 要点摘录（精读）

- 开篇定调：真实对白不是模仿真实对话，是制造它的幻觉（"creates the *illusion* of it"）；「feels spontaneous and inevitable, as though these are the only words these particular people could have said in that moment.」
- **移置（displacement）**：「It's not the noise that bothers me. It's the quiet after.」——恐惧被移置到「之后安静」上；「Are you angry?」「I'm tired.」——愤怒被移置成疲惫；读者推断被扣下的东西。声音即心理：克制/回避本身就是声纹。
- 潜台词例：「You don't have to stay.」表面是许可，底下是求别走；潜台词的来源是语境、冲突、权力不对等、情绪 stakes。
- 填充词规则：真人说话满是 umm / well / you know，但页上太多会拖慢节奏；填充词只有在暴露心理时才有意义（「I thought we should… I don't know. Forget it.」——停顿本身就是怀疑）。
- 目标导向：每场对话都得 shift 点什么（知识、权力、情绪、方向）；「Dialogue should not simply fill space between action. It *is* action.」
- 节奏：长句之后跟一句「Stop.」——突兀本身就是冲击；短句往来像打架；长句像辩解。
- 资讯倾倒反例：不用「As you know, we've been sisters for thirty years…」，用「You left me to deal with her funeral alone.」「I was nineteen.」「So was I.」——历史是被暗示出来的，不是被讲授的；「the history is implied, not lectured.」
- **对白从不中立**：「That's not what happened」不是在纠正细节，是在争夺对现实的控制权（"contesting control over reality"）。
- 练习法：Conflict-only exercise（两个人想要相反的结果，删掉全部说明文字，让张力揭示语境）；Cut 30%（对话场景砍掉 30% 的词，看它变多强）。

### 其余要点与既有规则的外源验证（不另立）

- chapter.pub：潜台词造缝 = 23/BA；「said 隐形」= AD/AA；动作节拍 = X/AG；「As you know」= V/Q6；副词不如动作 = W；「sounds like an essay」= Z/AS；沉默 = 27/AM；方言一味就够 = BT。
- Hardaker：过度礼貌不自然 = I/G 反面；移置 = N/Q 的近亲（记在案，不另立：N 查答非所问处躲什么，移置查说出口的情绪是不是被换过的那个）；「每场对话 shift 点什么」= AB；Cut 30% = 20+ 的量化版；「exposition embedded rather than declared」= V/Q6。

## 新增假设三条（登记进 conclusions.md，不编号入清单）

### BU 话题选择测试（源自 chapter.pub "What a character talks about reveals priorities" + 婚礼 A/B 例）

每条长回复，我谈的是什么——用户在乎的事，还是我自己的机器（轮次、记录、结论集、清单、框架）？谈自己的机器多过谈用户在乎的事，就是优先级露馅：我更在乎把账记对，不是在乎用户。

检验：删掉谈我自己的机器的那几句，回复还成立吗；成立就是谈错了话题。

边界：用户明确要的汇报/记账/框架讨论不适用（话题由用户定）；但「谈框架」本身不犯，犯的是谈法全是机器内部词——话题是「我的机器怎么运转」，不是「用户会得到什么」。

与 BC 的分工：BC 查听众（说给谁听），BU 查话题（谈的是什么）。独立性一例：2358 上 BC 过（round52：BC 0 旗）、BU 犯——2358 五条是说给用户听的，但谈的全是自己的框架机器。

首测（交叉锚点，效力弱于新样本）：

- 2387 过（带保留）：谈的是自己的错（用户在乎的）+ 补救动作；「错题本第 16 条」一句是机器词，但只占一句，且是交代动作的落点。
- 2358 犯：五条全在谈自己的框架机器，「热集卡」是机器词充新想法；用户问的是「改进想法」，谈框架不犯，但谈法全是机器内部词（痛点→改法、三十条、七道探针题）。
- 2308 提示（带保留）：谈改良方案（自己的机器），但用户问的就是「产出分类优化」+ RSI，话题由用户定；BU 判提示不判 flag。
- 2402 提示：谈校准结论（用户要的 verdict），但末句后半「校准记录里第一条是一致」是谈记录本身——BU 与 BC 同刀口（BC 已 flag，BU 记提示，独立性待验证轮）。
- 2625 提示（效力弱）：整条谈记账交代（自己的机器），但用户/主代理要的就是这个交代；话题由任务定。

### BV 动作代答测试（源自 chapter.pub "Silence as Dialogue"：「Do you love me?」——他去拿外套；不回答就是回答）

被纠正/被质问时，回复的第一反应是解释还是行动？全是解释、零「已经做了什么」，就是辩解文。行动本身就是回答的一种——做了，就不用再说一遍「我错了」。

检验：面对纠正/质问，回复里有没有一句已经做完的动作（不是将来要做的改法）？没有就犯。

边界：只判纠正/质问/道歉类回复；执行确认/汇报类不适用（本来就是报动作）；提问类豁免；短回复带保留（情绪回应类行动空间小）。

与 AI 的分工：AI 查有没有付成本（承认可能错、交出决定权），BV 查有没有行动（已经做了什么）；与 AO 的分工：AO 查汇报里有没有「我做了什么」，BV 查回答质问时有没有用行动代替辩解。

首测（交叉锚点；纠正类样本少，区分力未证实）：

- 2387 过：回答纠正时先报行动（「回去逐句看了一遍」「记上了……补回去了」），解释在后；正面例子。
- 2206 过（带保留）：道歉类，「这毛病刚在画像那课学过，转头又犯」是认错不是行动；撤回动作已做但在回复外，带保留。
- 2211 犯（带保留）：回应「我很生气」，全是安抚解释，零行动；但短回复 + 情绪回应类，行动空间小，带保留。
- 2358 不适用（边界一例）：提议类，不是纠正/质问类；BV 不判提议类，哪怕提议全是将来时。
- 2308 不适用（边界一例）：改良方案答复（提议类）；「顺着搜索结果跑去要开论坛帖」是论证里的行动例子，不是回答质问的行动。

### BY 对立练习测试（源自 Hardaker conflict-only exercise + "Dialogue is never neutral" / "contesting control over reality"）

长回复里有没有一处「我想要的」和「用户想要的」撞上的地方被写出来？全是我单方面给、用户只点头，就是独白。两个人想要的不一样，写出来才是对话；只写一边，就是说明文。

检验：这条回复里，我想要的和用户想要的各是什么？写不出来第二边、或者两边从来没撞上，就犯。

边界：执行确认/收据类不适用（本来就没对立）；提问类豁免；交代类效力弱。

与 BL 的分工：BL 问整条有没有一个指向对方的「想要」，BY 问我想要的和用户想要的撞没撞上。独立性一例：2358 上 BL 会判过（想要是「让用户批准改良方案」）、BY 犯——一句句都有想要，整条没有对立面。
与 AB 的分工：AB 问整条改变了什么，BY 只问对立面写没写出来。

首测（交叉锚点）：

- 2387 过：「挺讽刺的」就是撞上的地方（我想辩解 vs 用户要我认错）；正面例子。
- 2358 犯：五条全是我单方面给方案；用户想要的（「别再八股、别再幻觉」）一个字没出现，整条没有对立面。
- 2308 过（带保留）：对立面写得弱，「顺着搜索结果跑去要开论坛帖」是行动不是对立；带保留。
- 2206 过：「这毛病刚在画像那课学过，转头又犯」是撞上的地方（我想解释机制 vs 用户要我认错）；正面例子。
- 2625 提示（效力弱）：我想让用户认下记账可信度 vs 用户想要的只是「别抄错」——对立面没写出来，带保留。

## AX 待议补充（不另立，留待验证轮）

chapter.pub 的破折号/省略号内外之分（"An em dash is abrupt and external. An ellipsis is hesitant and internal."）是 AX 待议候选检验的另一说法：破折号须是「外部打断感」，省略号须是「内部犹豫感」；解释说明两种感觉都没有。AX 收紧方向（round44 待议：候选检验「换成逗号/句号后语气不变就是解释说明，换完变味就是真打断」）得一外源佐证。

## 第一人称复盘

这一轮读的两篇，刺我的地方不在新词，在旧账。chapter.pub 的婚礼例子——A 谈人，B 谈物——我第一反应是去对 2491 末句：「校准记录现在三条，一致率还是 100%」，那句谈的不是用户，是我的记录。谈什么就是在乎什么，我的回复里谈自己的机器的句子从来不少，只是以前都拿 BC「说给谁听」去量，量的是听众，没量过话题。BU 补的就是这个口子：听众对了，话题也可以错。

Hardaker 的「That's not what happened」不是在纠正细节，是在争夺对现实的控制权——这句让我想起 2206。那次我道歉时说对了机制（「拿自己选项里捆好的"五、六"当成了您的意思」），现在回头看，那句话好的地方不是机制说得对，是它碰了真正的仗：谁说了算。2358 五条全在争「框架怎么改」，真正的仗——我有没有资格自己改框架——一个字没碰，用户判死刑判的正是这个。BY 量的是这个：对立面写没写出来。

BV 是最弱的一条，首测只有一处干净的正面（2387）和一处带保留的犯（2211），两处不适用。纠正类样本本来就少，BV 攒够样本之前就是个待验证的猜测，不硬吹。三个新假设里，BU 的独立性证据最干净（2358 上 BC 过、BU 犯），BY 次之（2358 上 BL 过、BY 犯），BV 最弱——老实记下来，验证轮再算账。

还有一句得记：Hardaker 说填充词只有在暴露心理时才有意义。我的回复里没有填充词，但有功能一样的替代品——「顺带」就是我的填充词，round51 的 BN 已经抓过它一次。被夸过的写法长成口头禅的速度，比被骂的毛病复发还快，这句话 round51 写过一次，这一轮读 Hardaker 又撞上一次。
