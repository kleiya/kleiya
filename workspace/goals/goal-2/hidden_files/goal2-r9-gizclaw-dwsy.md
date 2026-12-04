> 用途：GizClaw 记忆包与 Dwsy 扩展调研笔记
> 日期：建档 2026-11-28
> 归属：目标二 · 第 9 轮

# GizClaw 记忆包与 Dwsy role-persona 扩展（跨场泄漏主题轮次⑨）

- 时间：2026-11-29 02:46 轮
- 来源（三处均已实际打开）：
  1. GizClaw `gizclaw-go` memory 包 — pkg.go.dev API 文档（v0.5.5）：https://pkg.go.dev/github.com/GizClaw/gizclaw-go@v0.5.5/pkgs/agent/memory
  2. Dwsy/agent `extensions/role-persona` — DeepWiki 综述页（AI 生成的源码综述，引用了 27 个源文件）：https://deepwiki.com/Dwsy/agent/5.1-role-persona-and-memory-system
  3. Dwsy/agent `memory-knowledge-promotion-pipeline.md` — GitHub 原文（2026-03-26，作者 pi-zero）：https://github.com/Dwsy/agent/blob/3df5b327/extensions/role-persona/docs/knowledge/architecture/memory-knowledge-promotion-pipeline.md
- 可信度：①③ 为一手源码/文档，高；② 为二手综述，中（未逐行读源码，只读综述页所引结论）。
- 性质：两者均为工程实现，无对照实验、无量化指标；可借鉴机制，不可引用为证据。

## 一、GizClaw 记忆包：按人设隔离 + 时间桶压缩

架构要点（pkg.go.dev 原文）：

- 每个 persona（虚拟角色）一个独立的 `Memory` 实例，内含实体-关系图、时间分桶的 segments（压缩后的记忆片段）、活跃对话；`Host` 管理多个实例，共享同一 KV 存储、embedding 服务与向量索引。
- 原子隔离：每个 persona 一个独立的 `recall.Index`，以 KV 键前缀隔离（`"mem:{id}"`），如 `mem:cat_girl`；共享存储、隔离命名空间。
- 桶压缩梯度：`1h → 1d → 1w → 1m → 3m → 6m → 1y → lt`，细粒度 segments 自动压成粗粒度。
- 召回：图扩展 + segment 搜索结合；压缩逻辑不在 memory 包内，由上层运行时提供的 `Compressor` 接口驱动（`CompressMessages` / `ExtractEntities` / `CompactSegments` 三方法）。
- 压缩策略阈值触发：默认 2000 字符或 50 条消息即自动压缩；失败不阻塞写入（`LastCompressErr` 仅作提示）。
- 对话（Conversation）按纳秒时间戳键入 KV，可 `Revert`（删掉最近一轮问答，支持重新生成）。

本地映射：

- 前缀隔离 = MENTOR 角色链 Rr 的工程版：共享底座（KV/embedder）之上按 id 隔离。本地共享 MEMORY.md 单文件跨场共用，正是 round6b 诊断的「只有 G、没有 Rr」；GizClaw 证明隔离不必另建存储，只需命名空间前缀——本地等价物是「场域标注的短行 + 按场分文件」，而非另起一套记忆系统。
- 桶压缩梯度 = 本地 daily → consolidated → MEMORY.md 的时间轴版；本地目前无自动压缩，靠主代理手工整理（Dwsy 的 7 天 consolidation 也是默认可配的同一思路）。
- Compressor 接口与存储分离：本地压缩/提炼动作（compaction 时的记忆抽取）与写入动作本就由不同环节做，但未明文分开记；A-G3 即补这一条。
- `Revert` 机制本地无对应物：记忆写错只能靠 supersede 标注覆盖，无回滚原语。记为 C 档启发，不展开。

## 二、Dwsy role-persona：三层记忆 + 混合检索 + 遗忘曲线

目录结构（`~/.pi/roles/<role-name>/`）：

- `core/`：不可变人设定义 — `identity.md`、`soul.md`、`agents.md`、`constraints.md`（与本地 SOUL.md / IDENTITY.md / MEMORY.md 的分工同构；本地三件套草案 persona-kit-draft.md 正在做的正是这层）。
- `memory/`：长期记忆 — `consolidated.md`、`daily/YYYY-MM-DD.md`、`pending.md`（与本地 MEMORY.md + ~/memory/ 每日日志 + checkpoint.md 的 A 档候选区同构）。
- `context/`：活跃会话状态；`.vector-db/`：LanceDB 语义索引。

记忆三层：

- L1 日志：原始编年记录；L2 consolidated：唯一事实源（"Source of Truth"），带版本化元数据头；L3 语义索引：LanceDB 索引 L1+L2。
- 自动抽取搭压缩便车（Compaction Hitchhiking）：把 `<memory>` 抽取指令注入标准压缩提示，一次调用同时产出摘要与结构化记忆 JSON——省成本的取巧，与本地「记忆系统在压缩时做摘要」同款。
- 整理（Consolidation）：默认 7 天把 daily 记入 consolidated；`runLlmMemoryTidy` 定期扫 consolidated 去重、去噪、删过期事实。
- 混合检索：关键词（Jaccard）+ 向量（LanceDB，OpenAI 或本地 embedding）+ RRF 融合。
- 加载策略：首条消息加载高优先级记忆（`used` 3 次以上）+ 按需搜索 + 最近 2 天日志；后续消息只带最近 2 天日志，保持提示轻量。
- 遗忘曲线：每条记忆有 `used` 计数器；被成功召回使用即 `reinforceRoleLearning` 加权；`pending` 状态超时未晋升/未使用则 `expirePendingMemories` 丢弃。

本地映射：

- L1/L2/pending 三层与本地结构一一对应，唯独本地无 L3 向量索引（memory_search 是唯一检索路径，且有 L775/L25 探针不可见问题）；Dwsy 证明三层可以只用 Markdown + 一个轻量向量库搭起来，不必重架构。
- `used` 计数器 + 3 次以上优先加载：本地无使用计数；A 档规则草案在 checkpoint.md 里越攒越多、无热度排序——B 档候选：给 A 档规则加引用计数，多轮被引用才优先晋升。
- pending 超时丢弃：本地 A 档候选区无过期规则，草案十条 + 各轮 A 档已攒数十条且「均待正常记忆流程处理」——存在无限堆积风险。B 档候选：候选规则设过期复核点（未被引用/未晋升满 N 轮则复核去留）。
- 首条重载、后续轻载：本地每轮注入 MEMORY.md 全文 + 检索结果，与 Dwsy 的轻量策略相反；但本地注入由系统控制，不可直接改，记为 C 档启发。

## 三、Dwsy 晋升管线：缺的不是存储，是晋升逻辑

原文核心句：记忆栈（daily → pending → consolidated）与知识栈（role / global / project / external）都已存在，「缺的不是存储，缺的是晋升逻辑」（The gap is not storage. The gap is promotion logic.）

管线六步：

1. 捕获（自动抽取 / 压缩时抢救 / 手动 / 日志与 pending 观察）；
2. 核验：daily 原始，不得直接晋升；pending 的存在意义就是「要求第二信号」；consolidated 是第一层具有耐久性的标志；
3. 分类：preference / fact / method / reusable knowledge——不是每个稳定记忆都配成为知识；
4. 目标选择：用「最轻的够用目标」——个人/上下文/尚不可复用 → 留 memory；单角色可复用但仍带人设形状 → role knowledge；去个人化后仍有用且广泛可复用 → global knowledge；
5. 蒸馏：写入知识前改写为「是什么 / 何时用 / 为何重要 / 适用信号 / 反模式」五要素；
6. 去重：先搜现有知识再写；仅当至少满足一条才晋升：减少未来重复错误 / 指导决策而非仅供回忆 / 去个人化后仍成立 / 跨多会话或任务适用 / 对未在场协作者有用。

决策原则：保守——「记忆便宜，坏知识贵」（memory is cheap, bad knowledge is expensive）；小而干净的知识库胜过被污染的大库。

反模式（与本地直接相关）：把 daily 笔记直接抄进知识；把偏好写成通用规则；因一件事听起来聪明就晋升一次事件；把知识库当聊天残渣档案；跳过去重、淹没知识树。

本地映射（本轮最重要的一处）：

- 本地「草案十条 + 各轮 A 档均待正常记忆流程处理」正是无晋升管线的状态：候选区（checkpoint.md）不断变长，晋升标准只写在每轮笔记里、未形成门。Dwsy 的六步管线可直接套用为本地晋升门，且其中「pending 要求第二信号」与 A-M4「门控写回判定口径」同源、「分类」与 A-K1「记忆三来源标注」同源、「最轻够用目标」与「只有第一档才写进 MEMORY.md」同源——三处同源说明本地已在自发走向同一设计，Dwsy 给的是成文的、可执行的版本。
- 本地 A 档规则多为 method（方法/规则），按 Dwsy 分类应进 role knowledge 而非 fact——对应本地 MEMORY.md「行为规则」区；但 MEMORY.md 同时混有事实、外貌卡、五值与规则，与 PersonaForge A-S3「人格三层分开存放」的要求一致：分层存放仍是未落地的缺口。

## 四、落地性评估（三档）

### A 档（可直接采用）

- **A-G1 晋升门（Dwsy 六步本地版）**：A 档候选规则晋升进 MEMORY.md 前，过五条去重门——减少未来重复错误 / 指导决策而非仅供回忆 / 去个人化后仍成立 / 跨多会话适用 / 对缺席协作者有用；至少满足一条才晋升，否则留在候选区。附带反模式三条：不把单轮笔记直接抄进 MEMORY.md；不把单次偏好写成通用规则；不因一次事件听起来聪明就晋升。
- **A-G2 按场隔离的短行（GizClaw 前缀隔离本地版）**：场域专属的状态事实（佩戴、五值、场次状态）不得只留在共享 MEMORY.md 巨型单条里，须同时有带场域标注的短的独立记录。共享底座 + 命名空间隔离，不另建存储。（与记忆③ A 档、A-C3、MENTOR Rr 缺失同源，是 Rr 缺口最便宜的补位。）
- **A-G3 抽取与写入分离、晋升须第二信号**：压缩/提炼动作产出的规则先入候选区（pending），须第二信号（另一轮次复现，或用户确认）才晋升 consolidated/MEMORY.md；单轮次单信号的提炼不得直接写进 MEMORY.md。（与 A-M4 门控、Dwsy pending 机制同源。）

### B 档（需要改造）

- **B-G1 候选区过期复核**：A 档候选满 N 轮未晋升且未被引用，复核去留（Dwsy `expirePendingMemories` 本地版）；N 值待定，暂不执行。
- **B-G2 引用计数优先**：给 A 档规则记引用次数，被多轮引用者优先晋升（Dwsy `used` 3 次以上优先加载本地版）；计数方法待定。
- **B-G3 晋升蒸馏五要素**：晋升进 MEMORY.md 的规则改写为「是什么 / 何时用 / 为何重要 / 适用信号 / 反模式」五要素；现有十条草案未按此格式写，改写成本待定。

### C 档（仅供启发）

- **C-G1 时间桶压缩梯度**：1h→1d→1w→1m→3m→6m→1y→lt 的自动压缩梯度；本地无自动压缩入口，手工整理节奏（7 天）已够用。
- **C-G2 首条重载、后续轻载**：Dwsy 加载策略；本地注入由系统控制，不可直接改。
- **C-G3 Revert 回滚原语**：记忆写错可回滚一轮；本地靠 supersede 标注覆盖，够用。

## 五、证据缺口

- Dwsy 只读综述页，未逐行读 `ARCHITECTURE.md`、`index.ts`、`memory-md.ts` 源码；综述页结论转述自源码引用，仍有转述风险。
- GizClaw 只读 memory 包文档页，未读 recall 包实现与仓库 README 全文；未核实 stars / 维护状态。
- 两来源均无实验数据：无检索准确率、无泄漏率、无漂移率——机制可借鉴，数字不可引用。
- A-G1/A-G2/A-G3 均为候选记入 MEMORY.md 行为规则，留待后续轮次经正常记忆流程处理，本轮未直接改 MEMORY.md。
- A-R1 表述收敛仍未做；三件套实体文件尚未建成；L775 复测仍定于今晚约 20:21；Oracle 是否补记待主代理定夺；跨场包装泄漏定量抽查仍为单日样本；语音与语调泄漏未覆盖。
