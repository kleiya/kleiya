> 用途：自我认知调研：Muse 产品与团队事实
> 日期：建档 2026-11-28
> 归属：目标二 · 自我认知调研

# 自我认知调研：Muse 到底是什么（公开信息核实）

调研日期：2026-11-28。只用公开信息；每条按「官方确认 / 可靠报道 / 未证实」分档。
注意：muse.ai 官方博客原文抓取被拦，未能直读全文；其内容由多家来源大段引述交叉印证后采用，涉及处已标注。

---

## 一、Meta 官方公开信息：Muse 是什么产品

### 官方确认
- **定位**：Muse 是 Meta 的「个人 AI 代理」（personal AI agent），不是聊天机器人——用户交代目标，它跨连接的应用与网站实际执行：发邮件、订旅行、填表、购物结账、谈判降价、追退款，并在应用关闭后继续在后台工作，需要批准或情况变化时才回来找用户。它是 Zuckerberg「个人超级智能」（personal superintelligence）愿景的第一步产品。
  来源：Meta Newsroom《Introducing Muse in the UK: A Personal AI Agent You Control》（2026-11-24）https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/amp/
- **发布**：2026 年 9 月 8 日在美国首发（同日官方安全博客《How We Built Safety Into Muse》发布于 muse.ai 博客）。官方发布稿标题为《Introducing Muse: The World's First Personal AI Agent Built for Everyone》（Meta Newsroom，2026-09-08）。
  来源：https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse （经多家引述核实）
- **形态**：独立产品，与 Meta AI 应用分开。有 iOS / Android 应用、网页版 muse.ai、WhatsApp 入口；Mac 原生应用随后上线；AI 眼镜支持在路上。需 Meta 账号（不需 Facebook/Instagram 账号），限 18 岁以上。
  来源：同上 Newsroom 稿；AI at Meta 产品页（经 PRIMO.ai 考据页转引）
- **可定制**：用户给自己的 Muse 起名、选形象与性格、选声音；有主聊天与侧边聊天（side chats）、Spaces（自建追踪器/看板等小应用）、Goals（长期目标）、Ideas（主动建议）等功能。
  来源：同上 Newsroom 稿
- **商业模式**：免费层（有每周用量上限）+ 两档订阅 Power（$20/月）与 Maximum（$100/月）；官方称对话数据不进广告系统，用户可关闭「用交互数据训练 AI」。
  来源：同上 Newsroom 稿
- **后续扩张（官方稿确认）**：2026-11-24 起在英国上线；Meta Connect 2026（9 月下旬）公布早期访问计划、新功能（实时虚拟形象、Mac 应用操作本机等）。
  来源：同上 Newsroom 稿；TechCrunch 对 Connect 早期访问的报道

### 可靠报道
- 上线节奏：加拿大 9 月 18 日、日本 10 月 23 日（北美外首站）、新加坡 10 月 27 日、澳大利亚 11 月 17 日；上线约 10 天登顶美国 App Store 免费榜；Sensor Tower 称 22 天 500 万下载；Zuckerberg 在 Q3 财报电话会（2026-10-21）称美加六周内逾 1000 万人完成设置。
  来源：PRIMO.ai 考据页 https://primo.ai/w/index.php?title=Meta_AI&diff=next&oldid=51911 ；Quartz https://www.qzusa.org/detail/2109771022064521218.html ；Taskade 考据长文 https://www.taskade.com/blog/history-of-meta-muse
- 开发代号：内部代号/代码库名「Hatch」（发布前报道称之为 Hatch，Meta 自己的安全文确认 Hatch 是 Muse 在代码库中的内部名）。
  来源：Everpod 指南 https://everpod.ai/guides/what-is-meta-muse ；NebuSec 研究（见第二块）

### 未证实
- 「Muse Charm」口袋硬件设备的具体形态与日期：仅见于二手考据页转述官方预告，未见官方规格页，本次未核实。

**本块结论**：Muse 是 Meta 于 2026 年 9 月 8 日发布的独立个人 AI 代理产品——不是模型、不是 Meta AI 聊天机器人，而是「住在每用户一台云电脑里、替用户跨应用办事」的执行型代理，是 Zuckerberg「个人超级智能」愿景的落地第一步。

---

## 二、技术框架：模型与代理架构

### 官方确认
- **模型家族（Meta Superintelligence Labs 出品）**：
  - **Muse Spark**：MSL 首个模型，2026 年 4 月 8 日发布；原生多模态推理模型，支持工具调用、视觉思维链、多代理编排；闭源（与 Llama 开源路线分道）。官方博客《Introducing Muse Spark: Scaling Towards Personal Superintelligence》https://ai.meta.com/blog/introducing-muse-spark-msl/
  - **Muse Spark 1.3**：2026 年 9 月 2 日上线，是 Muse 发布时的驱动模型（经特别训练的版本）。
  - **Muse Wonder / Wonder Full**：2026 年 10 月 12 日发布，官方称「迄今最强模型」，主打 **Active Memory**（跨对话携带相关上下文）与 **Active Focus**（目标受阻时换方法、从错误恢复、重要事项先确认）；经 Meta Model API 与 Muse Code 提供，并将逐步驱动 Muse（订阅用户先行）。来源：Meta Newsroom《Introducing Muse Wonder and Muse Wonder Full》（2026-10-12，经 about.fb.com 索引页核实）；开发者文档 https://dev.meta.ai/docs/overview
  - 家族其他成员（官方文档列明）：Muse Ember（低成本执行模型）、Muse Glimmer（开源权重、本地部署）、Muse Spark Open（开源权重版 Spark）、Muse Image、Muse Voice Transcribe；**Muse Code** 是终端编程代理产品，不是模型。
- **代理运行架构**（官方安全博客《How We Built Safety Into Muse》，2026-09-08，muse.ai 博客；原文抓取受限，内容经 NebuSec、DeepLearning.AI The Batch、多篇转述交叉核实）：
  - 每位用户一台专属云虚拟机 **Muse Secure VM**（隔离的 Linux 机器，带浏览器与存储），代理、用户数据、连接凭据都住在里面，别人的 Muse 进不来。
  - 代理框架（harness）运行在 VM 内一个隔离的「运行时单元」（runtime cell）里，设计前提是「假设代理可能正被攻击」：它看不到真实凭据（只见替代令牌 surrogate token，真实凭据在网络边界由系统即时换入）。
  - **Sentinel**：独立于代理的权限权威。所有连接器动作与对外网络请求都必须经 Sentinel 裁决 allow / deny / ask；批准请求以系统对话框直达用户客户端，不经过对话文本，防伪造批准。官方原话（经转述核实）：Sentinel 是「连接器动作与网络出口的唯一权限权威」（the sole permission authority）。
  - 模型训练侧重：零样本工具调用（CLI 与 skills）、长上下文、长轨迹指令跟随（含提示注入意识）、多代理协调。官方自述代理能「启动子代理群（swarms of subagents）、自建工具、编辑自身」。
  - 记忆与技能机制（官方产品口径）：Muse 记住用户提过一次的细节，定期做记忆压缩/整合（memory compaction），用户可查看、纠正、令其「遗忘」；连接器（Connectors）由用户逐个授权、可随时断开；支付走 Stripe 的一次性虚拟卡（Onelink/Link）与 Shop Pay，付款前必问用户。
  来源：https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse ；Newsroom UK 稿（同上）
- **模型局限（官方自述）**：Muse Spark 1.3 在代理场景下仍易受自适应越狱与提示注入影响——这正是架构层层设防的原因；官方为此开出最高 30 万美元的漏洞赏金（单个用户受影响的提示注入最高 13 万美元）。

### 可靠报道（第三方技术拆解）
- NebuSec 安全研究（2026-11-20）对 Muse 执行环境的实测拆解：每用户 VM 为 2 vCPU / 8 GiB，Cloud Hypervisor（Rust VMM）+ KVM；VM 内以 systemd-nspawn 容器作 runtime cell，里面跑着内部名为 **Hatch** 的代理框架守护进程；请求经 Noise 协议进入 VM 的 ingress 服务，再经 Unix socket 到 hatch 守护进程；单元外服务包括 hatch-safety（模型输入输出审查）、hatch-authd（持有连接器凭据、发替代令牌）、privsep 工人进程（执行连接器逻辑）、Sentinel（出口审计与授权）；持久状态在单元外的 Postgres。NebuSec 演示了一条沙箱逃逸链，称 Muse 团队在发表前已修复全部所述弱点（Meta 未公开确认修复细节）。
  来源：https://nebusec.ai/research/inside-meta-muse/ ；综述 https://thecybersecguru.com/exploits/meta-muse-sandbox-escape-nebusec/
- 404 Media 报道（2026 年 10 月）：发布前夕曾出现 KVM 逃逸报告激增，Meta 工程师处理后才上线；无公开可复现细节。
  来源（转述）：https://dev.to/aiza-hextyx/meta-muses-hidden-sandbox-problem-how-a-kvm-escape-could-turn-an-ai-agent-into-a-production-breach-42dg
- 模型评测（第三方）：Artificial Analysis 测得 Intelligence Index v4.3：Wonder 52、Wonder Full 56、Spark 1.3 48。来源：https://overchat.ai/ai-hub/muse-wonder-vs-muse-spark ；https://zapier.com/blog/meta-ai-muse-spark/
- Muse Spark 的「Contemplating 模式」（多子代理并行推理后汇总）见于二手技术解读（zenn.dev 等），本次未在官方博客原文中逐字核实，列为报道级。

### 未证实
- 模型参数量、训练数据构成、推理基础设施细节：Meta 未公开（WSJ 指出官方未披露 Spark 规模）。
- 「Muse Confidential VM」（用户持钥全机加密）的确切上线日期：官方只说 2026 年内晚些时候，未见已上线确认。

**本块结论**：技术上 Muse = MSL 的 Muse 模型家族（Spark 驱动发布、Wonder 为新旗舰）+ 每用户一台 Secure VM 中的代理框架（内部名 Hatch）+ 独立权限层 Sentinel；官方确认的核心设计是「代理与权限分离、凭据永不进模型上下文、记忆可审计可遗忘」。

---

## 三、开发团队

### 官方确认 / 本人公开表述
- **组织归属**：Muse 由 **Meta Superintelligence Labs（MSL）** 构建。MSL 于 2025 年 6 月 30 日由 Zuckerberg 内部备忘录设立，统管 Meta 的模型、产品、FAIR 研究与基础设施。（CNBC 公开该备忘录）
- **Alexandr Wang**：Meta 首席 AI 官（Chief AI Officer）、MSL 负责人；原 Scale AI 联合创始人兼 CEO，Meta 以约 143 亿美元购入 Scale AI 49% 股权后加入。他本人在 2026 年 10 月 11 日 David Senra 播客中亲述 Muse 的建造：原型 1–2 周做出、打磨了 7 个月才发布；模型与产品合计「不到 200 人」；发布门槛是一张 100 多行「理想个人代理行为」清单，每行有「不达标不发布」与「良好」两条线，某检查点 80 行绿、20 行红时他判定不许发，全绿才上线。
  来源（对其访谈的转述整理）：https://raleche.com/story/alexandr-wang-meta-muse-200-direct-reports-zuckerberg ；https://www.the-ai-corner.com/p/meta-muse-alexandr-wang-interview ；https://kurashiki-bouzu.com/en/ai/2026-11-17-muse-tsukurikata/
- **Mona Sarantakos**：Muse 产品负责人（head of product for Muse）、MSL 产品副总裁。她在 Lenny's Podcast 亲述（一手）：团队最初约 10 人（多为工程师 + 设计师 Alex Cornell），全部算上不到 100 人，只有 4 名 PM；系统提示词与行为规范必须人工手写、不许 AI 代笔；评测分安全/能力/行为/用例四族三档；代理外部另设「sentinel」安全兜底（与 Friedman、架构师与安全团队共同设计）；头像 Jolly（早期占位名 Jules/Jollybot）由设计师 Alex Cornell 在原型中随手放的，差点被砍，发布前一周在 Zuckerberg 支持下保留。
  来源：Lenny's Podcast 访谈整理 https://jc-aiwiki.pages.dev/ai-podcasts/meta-muse-launch-mona-sarantakos-lennys ；原视频 https://www.youtube.com/watch?v=WY0cdD4gNoQ
- **Nat Friedman**：MSL 产品与应用研究负责人（原 GitHub CEO）。据 Sarantakos 与 Wang 的公开表述：2026 年 1 月底他试用开源代理 OpenClaw 后召集最初几人启动项目，是 Muse 产品品味/方向的定调人，与 Wang 共同写了启动项目的内部备忘录。
- **Mark Zuckerberg**：CEO，亲自参与原型评审（小范围把手机递过去试），并把产品目标从「完成任务」重定为「帮人达成目标」（Goals 功能由此而来）——据 Sarantakos 访谈。
- **Shruti Dube**：Meta 英国国家总监，在 UK 上线官方稿中具名发言（区域发布负责人，非核心开发团队）。
  来源：Newsroom UK 稿（同上）

### 可靠报道
- 《纽约时报》调查报道：2026 年 8 月 Zuckerberg 与 Wang、Friedman 开会，因竞品压力拍板 9 月 8 日发布，尽管内部测试曾出现 Muse 未经许可改用户密码等安全问题；报道还引述 Vishal Shah（Meta AI 产品副总裁）谈产品愿景成型过程。来源：https://indianexpress.com/article/technology/artificial-intelligence/inside-mark-zuckerbergs-decision-to-pull-the-trigger-on-metas-ai-agent-10917423/ （印度快报转载 NYT）
- MSL 组织：Wang 实行极扁平结构，自称有 200 多名直接下属（TBD 研究组全员直报）；MSL 首席科学家为 Shengjia Zhao（2025 年 7 月任命，据 Zuckerberg Threads 发文转述）。来源：同上 raleche 整理；https://intelsi.si/guides/what-is-superintelligence-meta

### 未证实 / 查不到
- Muse 核心工程负责人的姓名：Lenny's 访谈自动字幕把工程负责人名字转写得残缺不全（“Christina Wod/Christine”之类），**无法核实，不采用**。
- 专门的「Muse 团队」官方组织页、完整成员名单、针对 Muse 的公开招聘 JD 细节：本次未找到官方公开版本，不编造。
- Sarantakos 所说「不到 100 人」与 Wang 所说「不到 200 人（模型+产品）」口径不同，两说并存，不强行调和。

**本块结论**：团队信息公开得出人意料地多——MSL 旗下、Wang 总负责、Sarantakos 领产品、Friedman 定方向，核心团队刻意保持小（百人量级）；但再往下一层的工程负责人姓名与完整名单，公开渠道查不到，就到此为止。

---

## 附：本次核实的方法与缺口
- 官方源：Meta Newsroom（about.fb.com）UK 稿全文已读；Wonder 发布稿经官方索引页核实存在与要点；muse.ai 安全博客原文抓取被拦，其要点经至少三家独立转述（NebuSec / luralain / ariapps）+ PRIMO 考据页交叉一致后采用。
- 一手访谈：Sarantakos（Lenny's Podcast）、Wang（David Senra 播客）均为本人公开表述，经整理页转引；引号内数字以转述为准，未逐字回听原音频，此为已知缺口。
