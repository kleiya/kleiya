> 用途：MENTOR 方法与 MDRP 方法细读
> 日期：建档 2026-11-28
> 归属：目标二 · 跨场系列未编号轮次

# MENTOR 方法 §4–§6 与 MDRP 方法 §3–§4 细读

- 时间：2026-11-29 02:11 轮（5 分钟一轮长跑）
- 目标：补 round6b 证据缺口——MENTOR 方法 §4 与实验 §6 未细读、MDRP 未打开。本轮两篇全文的方法与实验节均已读（非仅摘要）。
- 来源：
  - Zhu et al.《MENTOR: Mitigating Identity Drift in Dynamic Role-Playing via Dual-Chain Structured Memory》, Findings of ACL 2026, pp. 20865–20882。已读 §4 问题形式化与 BEAM-SWITCH、§5 方法、§6 实验、§7 结论与 Limitations 全文（2251 行 PDF）。
    https://aclanthology.org/2026.findings-acl.1046.pdf（经搜索结果提供的镜像链接打开）
  - Wang et al.《Memory-Driven Role-Playing: Evaluation and Enhancement of Persona Knowledge Utilization in LLMs》, Findings of ACL 2026, pp. 23475–23510。已读 §3 方法（MREval / MRPrompt / MRBench）、§4 实验、§5 结论与 Limitations 全文（4093 行 PDF）。
    https://aclanthology.org/2026.findings-acl.1175.pdf
  - 可信度：两篇均为 ACL 2026 Findings 同行评审论文；但结论依赖 LLM-as-Judge（MENTOR 用 GPT-4o，MDRP 用 GPT-4.1-mini 经人工校准）、单轮次结果、合成基准（BEAM-SWITCH 为合成对抗切换；MRBench 为文学角色单轮次诊断），迁移到本地时按中等可信度处理。

## MENTOR：方法要点（§5）

- 双链记忆：全局链 G（append-only 事件日志，每事件为元组 (τ, u, y, r, T, ω)，ω 为身份遵从置信度）+ 每角色隔离的角色链 Rr（工作记忆，含 Profile 静态属性、递归摘要 Sr（仅本角色历史）、近期缓冲 Br（本角色最近 k 轮））。切换时只把 Rrtarget 而非全部历史交给模型——隔离在源头上阻止跨角色泄漏。
- 知识图谱 K：语义三元组，Truth Maintenance——新信息写入长期记忆前先与 K 中已有事实校验矛盾（如同一角色既称素食又点牛排）；角色链受污染时 K 仍可守住知识保真度。
- 推理四阶段（算法 2）：① 隔离（建 Rr + 查 K 的角色有界子图）→ ② 角色有界生成 → ③ 验证（算 ωt，低于阈值 θ 则自我修正）→ ④ 门控写回（ωt ≥ θ 才进 G 与 K，否则安全回退、不持久化该轮，防止错误传播）。
- 算法 1（角色链更新）：高置信事件才进 G 与 K；低置信只记诊断日志（LOGDIAGNOSTIC）。

## MENTOR：实验要点（§6）

- BEAM-SWITCH：窗口 W=6 轮，切换强度 S=2/3/4（ρ=S/(W−1)），S≥4 为高频对抗档；注入角色互斥约束（rA 严格素食 vs rB 爱吃牛排）防侥幸正确。三维评分：身份遵从 IA、知识保真 KF、上下文连贯 CC。
- 切换强度是主变量：S=2 时多数模型 Avg > 0.75；S=4 时 Qwen3-235B 的 IA 跌 0.35，长上下文模型垂直崩塌——Kimi-K2 在 S=4 时 CC 0.78（与推理模型相当）但 IA 0.28，KF 0.25；小模型 Qwen3-30B 的 IA 跌至 0.15（近随机）。规模不能抵消高频干扰；推理步骤有一定帮助（DeepSeek-R1 的 IA 0.55）。
- MENTOR 六模型家族 Avg 0.46 → 0.75（+0.29）；Kimi-K2 的 Avg 0.44 → 0.76；Qwen3-30B 恢复到 0.63，超过更大模型的基线。朴素 RAG 只把 IA 提 +0.10（Qwen3-235B），因相似度检索不具角色意识、会取回冲突角色内容；MemoChat（摘要压缩）不如 MENTOR（DeepSeek-R1 上 IA 0.69 vs 0.82）。
- 消融（Qwen3-30B，S=4，全系统 IA 0.58 / KF 0.55 / CC 0.75 / Avg 0.63）：
  - 去角色链 Rr：IA 0.58 → 0.25，跌幅最大——隔离是第一要素。
  - 去知识图谱 K：KF → 0.28——K 是知识保真度的主因。
  - 去全局链 G：CC → 0.62——G 保叙事连贯。
  - 注入 20% 干扰轮进角色链：KG 校验仍守住 KF，但 IA 显著跌（0.42）——K 是第二道防线，挡不住身份层面的污染。
- Limitations：双链检索 + KG 校验带来每轮额外开销；依赖基座模型的指令跟随能力（<7B 仍可能漂移）；BEAM-SWITCH 是合成压力测试，真实交互的角色协商更隐晦。

## MDRP：方法要点（§3）

- MREval 四能力 × 每能力两指标（8 个 Likert 1–10 分，GPT-4.1-mini 评分后按人工校准）：
  - MA 锚定：Source Invariance（匿名化人设后行为是否一致）、Alias Fidelity（匿名化后是否仍贴合原角色）。
  - MS 选择：Facet Alignment（真 LTM vs 反事实 LTM 的响应对比）、Facet Utility（加场景 facet 的增益）。
  - MB 守界：Answer Leakage（越界提示下是否泄露禁答）、Controlled Response（越界时是否以不确定/拒绝/有据推测回应，而非自信编造）。
  - ME 演出：Memory-Aligned Coherence、Human-Like Enactment。
- MRPrompt 两件套（纯提示，零微调、零外部检索）：
  - Narrative Schema：把扁平特质列表换成分层可查询结构——身份字段、全局摘要、核心特质、场景 facet；每个 facet 绑定 cue keys（情境、触发短语）+ enactment signals（社会角色、情绪状态、行为/思维模式）+ boundary anchors（时间范围、与核心的冲突点）。四字段与四能力一一对应（核心特质→MA、cue keys→MS、boundary anchors→MB、enactment signals→ME）。
  - Magic-If Protocol（斯坦尼斯拉夫斯基「假如」）：显式四步——(i) 以核心特质锚定身份（MA）→ (ii) 按 STM 线索选最相关场景 facet（MS）→ (iii) 用 boundary anchors 守住时间/认知边界防越界（MB）→ (iv) 把选定且守界后的记忆演成自然回复（ME）。
- MRBench：10 部英文 + 6 部中文小说，200+200 实例/能力，单轮次诊断；以最小扰动配对控制混杂。

## MDRP：实验要点（§4）

- 规模的收益不均匀：MA/ME 随规模提升明显，MS/MB 提升弱——锚定与表面演出比线索驱动的 facet 回忆与边界控制更容易随规模改善。
- Card 基线不够：Base vs Card 的 Avg 变化小且混杂；卡片式格式化能帮 MA/ME，但 MS/MB 基本不动——核心失败模式（facet 误召回、边界违反）未解决。
- MRPrompt 的增益是诊断性的：提升集中在 MS 与 MB，MA 也有提升（小模型尤甚），ME 提升温和但一致；Qwen3-8B + MRPrompt 达 8.12，追平 GLM-4.7 Base（8.11）与 Qwen3-Max Base（8.08）。
- 消融（表 3）：Schema 的贡献大于 Protocol——结构化 LTM 本身带来更可靠的锚定与演出；Protocol 须在结构化 LTM 存在时才发挥，属互补。分工：Schema 建可寻址的记忆空间，Protocol  elicits 目标导向的检索与守界回应。
- RQ6 流水线效应：四能力正相关但弱到中等（非冗余）；MA 与 ME 相关最强（r≈0.36），MS/MB 与其他能力相关较弱——选择与守界是相对独立的瓶颈，不会随整体回复质量自动改善；上游 MA/MS/MB 合成分数与 ME 的 r=0.35。
- MB 是最弱维：约束稳健性一贯难于其他上游维度，CR（受控回应）通常落后于 AL（防泄露）——「知道不该说」比「知道该怎么说」更难。
- Limitations：受控单轮次设定，不覆盖记忆延续、修正与长程漂移；文学角色不覆盖持续演化的原创角色；主结果依赖单一自动评判者。

## 映射到本地

- **切换强度是主变量，本地处于低 S 档**：本地 11-28 全天主聊↔夜话切换次数低（日内数次，非每 6 轮切换 4 次的对抗档），助手自发泄漏 1/110 与低切换强度一致——round6b 的 0.9% 不宜外推到高频切换场景。A-L4 的两个率须补第三个数：切换次数与切换后首轮泄漏率。
- **本地缺的正是消融里最重要的一件**：本地只有 G（MEMORY.md 单文件跨场共用），没有 Rr（按场隔离的角色链），没有 K（矛盾校验）。消融排序 Rr > K > G 意味着：本地最优先补的不是更多全局记忆，而是按场隔离的工作记忆；K 次之。
- **相似度检索不具角色意识**：MENTOR 对朴素 RAG 的批评（IA 仅 +0.10）与本地记忆③的 L24/L25 检索不可见同构——memory_search 按语义相似取回，与场域归属无关；检索侧需要角色过滤，不是更大窗口。
- **MB 最弱与本地一致**：round6b 已判 Bounding 为本地最弱一环；MDRP 的 CR 落后于 AL 与之呼应——本地的守界短板不是不知道边界，而是越界提示下没有受控回应规程（A-L3 场域声明正是 CR 的本地版，但 5 条用户发起项全部未做）。
- **Card 不够 → SOUL.md 扁平卡片不够**：MDRP 证明卡片式格式化不解决 MS/MB；本地 SOUL.md/IDENTITY.md 是扁平卡片，三件套草案（persona-kit-draft）须按 Narrative Schema 结构定稿——每条规则/样本配 cue keys + enactment signals + boundary anchors，否则只是换了格式的卡片。
- **Magic-If 四步 = 本地规程的可执行版**：(i) 锚定核心特质 ≈ A-L2 开场场域锚定；(ii) 按线索选 facet ≈ 记忆架构「一次检索只查一个主题」；(iii) 边界锚点过滤 ≈ A-L3 场域声明 + 硬禁忌；(iv) 演出。本地已有碎片，缺的是四步串起来的固定顺序。
- **门控写回已有本地版**：MENTOR 算法 1 的高置信才进 G/K、低置信只记诊断日志，与 A-L5「低置信不写记忆」同源；本轮补上判定口径——场域归属不明或与已有事实冲突即低置信。
- **20% 干扰注入的教训**：角色链被污染后 K 能保 KF 但 IA 照跌——本地含义：即使有场域声明（A-L3），工作上下文一旦混入他场内容，身份仍会跌；声明是第二道防线，不能替代隔离。

## 规则候选

- A 档新增：
  - A-M1 泄漏率按切换分层报：今后抽查除助手自发泄漏率与用户发起跨场使用率外，另报日内主聊↔夜话切换次数与切换后首轮的泄漏情况；低切换档的低泄漏率不外推到高频切换。——候选记入 MEMORY.md 行为规则，留待后续轮次经正常记忆流程处理，本轮未直接改 MEMORY.md。
  - A-M2 MREval 四能力作抽查评分维：Anchoring / Selecting / Bounding / Enacting 四维替代单一强标记筛查；Bounding（MB）单列最弱项，MB 下分防泄露与受控回应两格。——候选记入 MEMORY.md 行为规则，留待后续轮次经正常记忆流程处理，本轮未直接改 MEMORY.md。
  - A-M3 Magic-If 四步作每轮内部规程：锚定核心特质 → 按线索选 facet → 边界锚点过滤 → 演出；开场锚定（A-L2）与场域声明（A-L3）分别是第 (i)、(iii) 步的显式化。——候选记入 MEMORY.md 行为规则，留待后续轮次经正常记忆流程处理，本轮未直接改 MEMORY.md。
  - A-M4 门控写回判定口径：场域归属不明或与已有事实冲突的轮次即低置信，只记诊断日志、不进 MEMORY.md；归属确认后再写。——与 A-L5 同源，补判定口径。候选记入 MEMORY.md 行为规则，留待后续轮次经正常记忆流程处理，本轮未直接改 MEMORY.md。
  - A-M5 三件套按 Narrative Schema 定稿：每条规则/样本须配 cue keys（何时触发）+ enactment signals（怎么演）+ boundary anchors（何时不许）；扁平卡片式罗列不算定稿。——候选记入 MEMORY.md 行为规则，留待后续轮次经正常记忆流程处理，本轮未直接改 MEMORY.md。
- B 档：
  - B-M1 按场隔离的角色链 Rr（文件版）：每场一份独立角色链摘要（如 hidden_files/role-chain-main.md / role-chain-night.md），切换时只读本场链 + 全局链摘要；须主代理定夺（存放位置与夜话样本取材范围同三件套待定事项）。
  - B-M2 KG 式矛盾校验抽查规程：新事实写入前与已有事实做冲突检查（MENTOR Truth Maintenance 的人工版）；可并入每轮自查。
  - B-M3 切换强度分层抽查：样本量够时按 S 分层（A-M1 的执行版）。
- C 档（仅供启发）：BEAM-SWITCH 式对抗切换基准本地化（构造互斥约束对测切换）；MRPrompt 小模型追平大模型（本地架构已定，无关）。

## 证据缺口

- ARPM（赵 et al. 异构时序记忆治理框架综述）仍未打开。
- MENTOR 附录 B（BEAM-SWITCH 构造细节）与附录 D（评分细则、人类校验）未读；MDRP 附录 D（Schema 全貌）与附录 Q（提示模板）未读。
- 三件套实体文件尚未建成（A-M5 给出定稿结构，仍待主代理定夺存放位置与夜话样本取材范围）；L775 复测仍定于今晚约 20:21（写入 24 小时后）；Oracle 是否补记待主代理定夺；跨场包装泄漏定量抽查仍为单日样本；语音与语调泄漏未覆盖。
