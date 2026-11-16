# YiPex｜X 原生获客与分发实战方案 V1.0

> **历史版本说明（2026-11-16）**：本文件保留为 V1.0 历史研究、账号样本、英文模拟文案与审计记录；当前 X 冷启动**执行入口**已更新为 [V1.1《X 原生冷启动运营执行方案》](YIPEX_X_COLD_START_OPERATIONS_20261116_V1.1.md)。以 V1.1 的“目标账号 → 真实讨论 → 回复/Quote/原生发声 → 业务对话 → 有效 Lead”优先级为准。官网每日洞察仅作为可选证据库，不对应 X 日常发帖配额。原 V1.0 中分发和数量建议在冲突时不作为最新执行要求。**本次未执行真实 X 发布。**

> 日期：2026-11-16｜状态：PILOT PLAN（允许小规模试运营，不代表内容已对外批准或发布）  
> 目标：以 X 为独立获客渠道，通过原创内容、回复式增长（Reply-led Growth）、引用转发和社交关系，让**具有相关支付需求的企业主动联系 YiPex**，形成可识别、可交接的有效 Lead。  
> 适用：YiPex 官方 X；可选的真实业务团队成员账号。**不适用于**未经授权的自动发帖、批量营销私信、产品承诺或官网修改。  
> 负责人直接目标：有效 Lead 形成与销售交接；商机、成交、交易量是后续业务反馈，不是本策略代替销售执行的事项。

---

## 0. 一页结论：不要把 X 做成公司新闻公告栏

执行主张不是“定时发 16 条图文”，而是：

1. **别人已经讨论支付问题的地方，我们去参与。** 从真实场景、真实观点与生态合作对象寻找帖子；只在有能力贡献信息时回复。
2. **自己发有讨论价值的原生短帖。** 将行业事件的关键变化、企业支付中的实际矛盾写成读者愿意回应的一两段话；不是新闻摘要、不是千篇一律的反问句。
3. **把泛流量筛选成客户。** 具体业务场景、简洁支付流程、产品边界和真实案例承担筛选与信任任务。
4. **让想要方案的人能主动来找。** Bio、置顶、站点入口和私信流程明确“适合谁、可以问什么、下一步怎么做”。
5. **每条有效咨询进入 CRM，并能回溯 X 触点。** 不能拿粉丝数、浏览量替代有效 Lead。

**渠道打法**：原创短帖（Owned）+ 评论区互动（Reply）+ 引用转发（Quote）+ 合作伙伴联动（Partner）→ 主页/置顶/私信/官网 → 需求识别 → 有效 Lead → 销售。

本文件给出**计划动作与可用作参考的原创英文草稿**，不是已发布内容，也不是市场效果证明。

### 与已发布决策的边界

- 当前用户明确要求“尝试三栏目 + 回复式增长 + X 原生获客分发”，**优先用于本次手工运营实验**。
- D-066：X 暂用**零付费 API + 人工最终发布**；不绑卡、不购买 API、不自动发布、不把生成候选当发布成功。本方案遵守。
- D-070：现有 **YiPex 工作台中“官网文章转 X 新草稿”**只保留问题解释型 / 问答型、带官网链接的英文单帖。这是既有工作台功能规则。本计划中的“独立原创短帖、评论区回复、引用转发”是**新增人工运营路径**；**不据此修改工作台代码、覆盖 D-070 或声称已获自动化授权**。若未来要求工作台承担此方案，再单独立需求、明确覆盖范围与测试。
- D-074：YiPex **官网**已批准的公开口径仅保留 USDC，不能将旧 Deck 的 USDT 能力直接当作可在官网发布的新承诺。本手册中的**YiPex 品牌草稿默认使用 USDC**；任何具体币种、国家、时间、费用、流动性、风险控制能力必须经过实时产品及合规审核。行业讨论可以提及行业词，但不推导 YiPex 自身能力。
- 不触动官网、飞书 CRM 生产配置、工作台、任何代码和自动化。本任务的 GitHub 交付仅为策略文档及追加式 handoff。

---

## 1. 四个参考账号：我们到底学它们什么？

资料范围：2026-11-16 可访问的第三方公开帖子快照与品牌公开页面。**公开快照非完整时间线**；无法证明 X 曝光如何变成客户，不能推断真实获客成本、咨询数或转化率。帖子内容和相关页面随时可能变化。

| 账号 | 可核查样本（摘意，不冒充完整数据） | 借鉴的机制 | YiPex 不照搬 |
|---|---|---|---|
| [Anyway @anyway_sh](https://x.com/anyway_sh) | 置顶从“Agent 能思考但需要付款时卡住”切入，随后才介绍产品；还有产品演示、功能上新和创始人放大 | **一句明确业务冲突→产品入口；产品发布叙事有主角** | AI Agent 叙事与 Anyway 的商业模式不同，不能强行套用 |
| [Infini @0xinfini](https://x.com/0xinfini) | 在一位用户比较 crypto card 的帖子下，品牌回复用一句返现卖点接话；同时有卡产品场景与下载入口 | **相关讨论的及时回复 + 每次有下一步** | 抽奖、返现、加密卡用户增长≠企业支付获客，不做无根据奖励 |
| [AllScale @allscaleio](https://x.com/allscaleio) | 用户问 Claim Link 的接收方是否要开账户时，品牌直接答复；另有功能更新、创作者活动 | **问题答疑、更新可见、社群参与** | 积分、创作者空投易吸引非 ICP，不以此为默认获客 |
| [Reap @reapglobal](https://x.com/reapglobal) | 合作、Fintech 活动、支付基础设施功能；同时有回复“flying cars?”等轻松接话 | **真实 B2B 生态事件 + 日常社交化互动** | 不捏造合作、不用大额技术成本数据当 YiPex 事实 |

参考来源（用于核查，不得把第三方展示量认定成官方实时统计）：
- Anyway 公开时间线：[teapawt 快照](https://www.teapawt.org/anyway_sh)，[品牌主页](https://anyway.sh/)
- Infini 公开帖子：[Twiscan](https://twiscan.com/en/x/0xinfini)，[TwStalker](https://twstalker.com/0xinfini)
- AllScale 公开帖子：[TwStalker](https://twstalker.com/allscaleio)
- Reap 公开帖子：[Twiscan](https://twiscan.com/en/x/Reapglobal)

**对 YiPex 的组合判断**：Reap 作为整体 B2B 增长结构参考，Anyway 作为话题表达参考，Infini 作为评论区切入参考，AllScale 作为业务问答参考。**这是我们建议测试的组合，不是四家实测最佳实践的排名。**

---

## 2. ICP：先让谁在 X 上看到我们？

首轮只测试两组，不要把全部 Crypto 圈子都当客户。

### ICP-1：潜在 B2B 生态合作方（优先试）

企业类型：支付 SaaS、PSP、支付聚合平台、Fintech 钱包/企业账户平台、全球发薪 SaaS、支付/API 基础设施提供商。  
角色：Founder / Co-founder、Head of Payments、Head of Treasury、Product Lead、Partnerships、Operations。  
**问题信号**：讨论稳定币到本地法币出金、支付失败、走廊拓展、供应商/合同工付款、付款对账、流动性或合规边界。  
我们试图得到的信号：对方主动说明国家、币种、付款场景，愿意了解是否可能合作或集成。  
假设：与传统贸易企业相比，这类角色可能在 X 上更容易被观察到。**尚未由 YiPex CRM 验证**。

### ICP-2：企业支付直接使用方（并行探索，不预设 X 最优）

企业类型：有跨境付款/收款需求的服务贸易、出海企业、采购平台、国际外包团队或贸易平台。  
角色：Founder、CFO、Finance Manager、Global Operations、Treasury。  
**问题信号**：讨论供应商付款、收款币种、支付成本或失败、结算与对账。  
排除：仅投资稳定币、刷活动奖励、讨论代币价格而无企业资金需求的账号。

### 目标账号筛选卡（人工 0–8 分）

- 企业/角色可识别：0/1/2。
- 出现真实支付业务或具体工作场景：0/1/2。
- YiPex 在合规与产品范围内可能有匹配：0/1/2；未知为 0，不能脑补。
- 账号活跃且最近 30 天有相关对话：0/1。
- 有公开沟通入口或双方愿意继续对话：0/1。

**推荐优先级**：6–8 分优先讨论；4–5 分观察；0–3 分不因为粉丝多就强行参与。对合规风险、制裁、敏感地区直接进入独立核查，不凭分数放行。账号评分是触达研究，不是客户 KYC/KYB。

首批 30–40 个观察账号的建议构成：10–12 个潜在 B2B 平台及负责人、8–10 个支付/稳定币基础设施业内人士、6–8 个生态合作伙伴/活动组织者、6–10 个有明确问题的企业账号。**四个参考号是运营方法样本，不等于默认要把它们当潜在客户。**

### 现场搜索词（X 搜索框）

高意向问题：
- "USDC" "payout" "supplier"
- "stablecoin" "off-ramp" "business"
- "pay contractors" "stablecoin"
- "local payout rails"
- "cross-border payouts" "API"
- "treasury" "USDC"
- "payment reconciliation" "stablecoin"
- "settlement delay" "cross border"

行业讨论：
- "stablecoin payments" ; "onchain settlement"
- "LATAM payouts" ; "Africa payments"
- "emerging markets payments"
- "fintech partnerships" ; "payment infrastructure"

执行时切换 Latest/最新，人工识别原帖是否真实、是否近期、是否已解决。**不能用关键词自动回复。**

---

## 3. 三栏目：A 拉新，B 筛选，C 建信任

这三个是“内容目的”，不是三个互不相干的媒体频道。

| 栏目 | 用户看完的变化 | 适合原生格式 | CTA 处理 | 不应做 |
|---|---|---|---|---|
| A 支付争议与热点 | “这个人说出了行业里一个值得聊的点” | 一句话观察、简短判断、事件引用转发、轻量问题 | 通常不放硬销售 CTA；欢迎讨论 | 没查证事实就蹭新闻；把基本常识装成惊人洞察 |
| B 一个具体支付难题 | “这恰好是我的问题，YiPex 似乎懂其中环节” | 场景短帖、3–5 条 Thread、单张资金流图、产品 QA | 有强业务相关性时邀请说出市场/场景 | 虚构真实客户；未经确认就承诺某走廊能力 |
| C 产品与商业进展 | “这家公司有实际产品、人员与业务能力” | 真实产品演示、公开能力解释、授权合作/活动、用户问题答疑 | 可明确邀请业务咨询/联系团队 | 假合作、假客户、假截图、夸大费用/时间/牌照 |

**一般分发顺序**：A 或实时回复先创造接触 → B 证明理解场景 → C 建信任 → 对方私信/访问咨询。不是每个人必须按顺序看三类内容。

### A 栏目：原创英文短帖草稿（6 条，全部为模拟文案）

A1 / 链上与本地下发：
> Stablecoins can settle onchain in seconds.  
> A supplier getting paid into a local bank account? Different problem.  
> The last mile deserves more attention.

A2 / 减少概念混淆：
> A successful transaction hash is not the same thing as a completed business payment.  
> The beneficiary, currency, screening and reconciliation still matter.

A3 / 不要只看“速度”：
> Everyone talks about faster settlement.  
> Finance teams also care about predictability.  
> Knowing when a payment *won't* arrive is part of the product.

A4 / 偏思考的口吻：
> Payment infrastructure is invisible—until an important supplier doesn't get paid.

A5 / 行业讨论：
> A new stablecoin network is interesting.  
> The harder question for businesses: who connects it to compliant local payouts?

A6 / 资金运营：
> The most expensive payment is not always the one with the highest visible fee.  
> Delays, manual checks and failed payments have a cost too.

注：A 类不是因为短就自动有传播力。必须先确认目标讨论确实存在，避免 A1/A2 在一周重复 5 次成为常识口水帖。

### B 栏目：业务场景英文短帖草稿（6 条，均为假设情景）

B1 / 平台支付合同工：
> Your platform collects in USDC. Your contractors need local currency.  
> Where do screening, conversion, payouts and reconciliation happen?  
> That's the workflow worth mapping before scaling.

B2 / CFO 角度：
> Your team runs payments to suppliers in multiple markets.  
> The problem isn't just sending funds. It's knowing which payments cleared, which failed, and why.

B3 / 开发负责人：
> Building your own payout layer sounds straightforward—until every market has different banking rails, payout rules and failure cases.  
> What would you integrate vs. build?

B4 / 付款失败：
> A supplier payment failed.  
> Was it the address, compliance review, liquidity, beneficiary details, or the local rail?  
> “Try again” isn't a payment operations strategy.

B5 / 采购平台：
> Marketplace payments get complicated when one order means multiple beneficiaries.  
> Collection is one part. Allocation and reconciliation are another.

B6 / 需求引导（弱 CTA）：
> Thinking about USDC-to-local-currency payouts?  
> Start with three questions: destination, beneficiary type, and expected payment volume.  
> The right setup depends on all three.

这些都是行业/假设问题，不是 YiPex 已有客户案例。国家、币种支持范围和产品实施细节经确认后才能插入。

### C 栏目：产品与进展英文草稿（4 条；发布前需具体事实依据）

C1 / 能力展示模板（产品事实需审核）：
> What happens between a business collecting USDC and paying a supplier in local currency?  
> We mapped the steps: collection → review → conversion → payout → reconciliation.  
> Here is where each handoff matters.  
> [Insert approved graphic]

C2 / 新功能模板（不可凭空使用）：
> Product update: [approved feature name] is now available for [approved users / markets].  
> It helps teams [verified functional change].  
> Details: [approved link]

C3 / 真实活动模板（不可编造参会）：
> Great conversations at [real event name] about [one actual discussion point].  
> One recurring question: [verified question asked].  
> Here's our take: [substantive insight].

C4 / 官方专业答疑：
> A common question we hear: [verified customer question].  
> Short answer: [approved answer].  
> What it depends on: [important limitation].  
> Want to discuss your use case? [approved contact route]

注意：C2/C3/C4 **是填空模板**，没有获批具体资料时不发；C1 只能使用获批的真实能力/流程，不提供假 UI。

---

## 4. 评论区获客：不是“到处复制一句话”

**来源优先级**：

1. **真实需求帖**：对方明确问“谁能解决 / 有什么方式 / 需要哪个区域付款服务”。优先级最高。
2. **客户所在圈层的行业讨论**：支付基础设施变化、支付失败、财资管理、相关监管（先核实事实）。
3. **潜在合作方产品/活动帖**：有具体连接点才回复，促进双方认识。
4. **大号泛热点**：仅在确有独立观点、能带回支付场景时参与，不能为流量硬贴。
5. **纯炒币、政治争议、无关 Meme**：默认不参与。Reap 偶发玩笑不等于 YiPex 应全面娱乐化。

### 每条回复的决策流程（人工）

原帖链接 → 时间与上下文 → 作者身份/业务相关性 → 我们有什么新信息 → 能否用 1–3 句表达 → 是否需要产品/合规审核 → 人工发布 → 记录 URL 与后续互动。

**回复质量判定**：必须满足“与原帖强相关 + 有增量信息/明确提问 + 非模板化重复”。刚开始可以轻量玩笑，但没必要每条都提公司名/官网。对一个有需求的人，追问业务变量通常比广告式引流更有效。

### 回复示例库（12 组；触发情景均为模拟，不是已找到的真实帖子）

**R1｜对方问如何从 USDC 付当地供应商**  
对方模拟帖：Anyone handling USDC payouts to suppliers in emerging markets?  
YiPex：
> Which payout markets are you looking at?  
> Availability and the right structure depend on the local rails and compliance requirements.

下一步：对方回答市场后，核实适配；有明确兴趣时邀请 DM，不直接承诺支持。

**R2｜某大号说“稳定币解决全球付款速度”**  
YiPex：
> Onchain settlement is one part of the journey.  
> Businesses still have to deal with screening, local payouts and reconciliation at the destination.

下一步：有补充讨论就继续，没互动不强求私信。

**R3｜用户抱怨供应商付款失败**  
YiPex：
> “Failed” can hide several very different problems.  
> Was the issue at conversion, beneficiary validation, compliance review, or the local payout rail?

下一步：引导问题定位，不主动要求公开企业财务隐私。

**R4｜支付 SaaS 创始人说准备进入新国家**  
YiPex：
> Expansion gets real when you move from “we support the country” to “we can reliably pay the intended beneficiaries there.”  
> Payout coverage, limits and exception handling are worth separating.

下一步：若对方愿意探讨接入，转 DM/正式咨询。

**R5｜有人问跨境发薪的对账困难**  
YiPex：
> The payout itself is often the easy-looking part.  
> Mapping one payroll batch to individual beneficiary outcomes is where finance teams need visibility.

**R6｜有人质疑链上转账成功是否算完成企业付款**  
YiPex：
> Transaction finality tells you what happened onchain.  
> It doesn't by itself confirm that the beneficiary received local fiat.

**R7｜业内讨论企业支付最在乎什么**  
YiPex：
> Reliability and exception handling don't look exciting in a demo.  
> They matter a lot when payroll or supplier payments are on the line.

**R8｜对方说“只看最低费率选 PSP”**  
YiPex：
> The quote is one number.  
> Failed payout handling, FX execution and reconciliation create the actual operating cost.

**R9｜潜在合作方发布与支付相关的产品更新**  
YiPex：
> Interesting launch. The [specific verified feature] could make [specific workflow] easier.  
> Curious how you handle [one relevant integration or exception question].

必须阅读更新内容，替换括号，并保证真正相关；不写空洞“Great partnership!”.

**R10｜合作伙伴分享活动现场**  
YiPex：
> The discussion around [verified topic] was especially relevant to cross-border payment operators.  
> One question we'd add: how does this translate to local payout reliability?

没有参加现场，不得暗示“we were there”。

**R11｜对方只是打招呼/轻松梗，但属于紧密支付圈层**  
YiPex：
> The payment rails may be complex, but the coffee requirements are simple ☕  
> gm to everyone debugging payouts today.

偶发、轻量、情境合适才用。不是客户对话优先事项。

**R12｜对方公开要求介绍支付服务商**  
YiPex：
> Happy to learn more about the use case.  
> Which markets, beneficiary types and payment frequency are in scope?  
> We can assess fit before suggesting a route.

仅在人家确实主动找供应商时可直接表明愿意沟通；不保证适配。

### 不合格回复示例

- “Amazing project! Check out YiPex: [link]”——无贡献、只引流。
- “We can pay anyone, anywhere in 10 minutes.”——未经证实且夸大承诺。
- 同一句 USDC/本地付款评论连续回复 20 位陌生用户——易构成重复骚扰。
- 自动检测到 USDC 关键词就发营销评论——X 自动化规则明确不允许未经同意的关键词批量自动回复。
- 在公开回复索要完整钱包地址、业务合同、身份证明等——不适当收集敏感数据。

---

## 5. 引用转发（Quote Post）：比机械转发更有价值

原帖必须有可核查来源，引用转发不是隐形借用他人信誉。

**Q1｜发行方/网络宣布新进展（事实核实后）**
> Progress on settlement infrastructure is welcome.  
> For a business, the next question is still: how do funds get from that rail to the actual beneficiary?

**Q2｜合作生态发布 API/支付接入能力（核实功能）**
> This is the kind of infrastructure detail operators care about.  
> Integration matters—but so do payout exceptions and reconciliation after the API call succeeds.

**Q3｜业界讨论全球发薪**
> The easiest payroll workflow to demo is “send funds.”  
> The one finance teams live with is “who got paid, who didn't, and why?”

**Q4｜有人发布跨境支付成本对比**
> Useful comparison. I'd also want to see failure rates, FX execution, and the time to reconcile a full batch.  
> The headline fee isn't always the total cost.

引用前先阅读全文/图表，若原帖用的是有争议数字，加入来源、日期或不引用。四组都是**可改写的示例，不是已发生事件**。

---

## 6. 分发矩阵：发布前、中、后分别做什么？

| 来源/动作 | 具体入口 | 主要获得什么 | 人工操作 | 对应指标 |
|---|---|---|---|---|
| 自有原创帖（A） | YiPex 官方时间线 | 新受众接触、回复 | 每周 1–2 条观点 | 相关人员互动、主页访问 |
| 自有场景帖（B） | 官方时间线 / 单图 / thread | 高意向用户识别 | 每周 1–2 条 | 目标企业询问、资料点击 |
| 自有产品帖（C） | 官方时间线、置顶补充 | 信任及咨询 | 有证据时每周 0–1 条 | 私信 / 表单咨询 |
| 高质量回复 | 客户/行业账号的原帖评论区 | 借助已存在对话获得精准曝光 | 工作日每天找 8–10 条，选 2–4 条回复 | 目标角色回评、主页访问、后续对话 |
| Quote | 真实行业事件/合作方帖 | 让观点进入他人话题网络 | 每周 0–2 条 | 被引用方互动、目标客户访问 |
| 伙伴联动 | 已授权合作/联合活动 | 交叉受众与可信来源 | 有真实事件时执行 | 合作方参与、相关商务询问 |
| 官网/私信承接 | Bio、置顶、获批联系入口 | 线索转化 | 长期持续 | 咨询→有效 Lead |

数量是**试运营动作上限/建议**，不是对 X 算法的事实，更不是每周必须凑够的内容 KPI。

### 单条内容的 48 小时动作示例

主题：企业从 USDC 到本地付款的“最后一公里”。
- T-24h：发现 3–5 个近期相关讨论，确认并保存来源；判断这个观点是否比现有内容更有信息增量。
- T-2h：拟 A 类短帖，确认没有未经批准的公司能力/承诺；如需图，再用经审批的通用流程示意。
- T0：人工发布 A，**保存真实帖子 URL/ID**。
- T+0–2h：人工留意回复，对有意义的问题进行真实回答；**不刷评论、不刷互动**。
- T+1d：若已有具体场景问题，发布 B 场景图/Thread；没有新信息不强行延续。
- T+2d：仅在确有补充信息时引用行业讨论或制作 C 类审核通过的能力解释；否则停止。
- 期间：将对方自愿发起的商务交流记录到 CRM（销售接手后由销售跟进）。

### 什么情况下发链接？

- A 热点和普通回复：通常**不在每条都发官网链接**，避免广告感。讨论本身是完整信息。
- B 场景解释：需要深入阅读且有真实材料时，放获批相关文章或主页入口。
- C 产品、置顶、对方主动问“哪里了解”：给获批的官网商务路径。
- 链接只指向**真实可访问、与话题匹配、经过检查的页面**。不得杜撰 /contact、/demo 等路径。链接目标发布前人工 QA。

---

## 7. 主页是“迷你落地页”，不是口号墙

### Bio 建议稿（只作为待审文案）

> Stablecoin payment infrastructure for global businesses.  
> Collections · Conversion · Local Payouts · Reconciliation  
> Working on a cross-border payment flow? Tell us the markets and use case.

这是一种业务定位表达，是否能够逐项声称这些能力，仍须以当前批准的对外公开能力为准。

### 置顶帖 P1（业务需求入口，建议）

> Moving USDC across borders for your business?  
>  
> We work on the infrastructure between collection, conversion and local payouts.  
>  
> Looking for a payment flow? Tell us:  
> • destination markets  
> • beneficiary type  
> • expected payment frequency  
>  
> DM the team or use our official contact route to discuss fit.  
>  
> Availability and onboarding are subject to review.

发布前确认官方 DM 设置正常、正式联系渠道存在、对外产品口径已批准。不能让用户以为一个国家或币种无条件支持。

### 置顶帖 P2（更轻量的参与版，择一测试）

> Stablecoin transfers are fast. Business payments have more moving parts.  
>  
> We share the operations behind cross-border payouts: liquidity, local rails, review and reconciliation.  
>  
> Building a payment product or managing international payouts? Let's compare notes.

两版不能同时置顶；先用 P1，有足够访问却没有咨询时再对比 P2 的质量。

### 主动咨询后人工私信承接（不是主动群发）

**DM-1：对方“你们能做 XX 吗？”**
> Thanks for reaching out. To check whether we may be a fit, could you share the destination market, who receives the funds (businesses or individuals), and the approximate payment frequency? No sensitive documents needed here.

**DM-2：对方明确场景且双方愿意继续**
> That helps. The next step would be a short discussion with our team to confirm scope, availability and onboarding requirements. Would you prefer the official contact form or a business email introduction?

**DM-3：不支持 / 未确认**
> Thanks for the details. We can't confirm support for that flow from this chat alone. We'll need our team to assess the market and requirements before making any commitment.

不通过 X 私信接收身份证件、交易对手详细账户、敏感客户资料。若对方已经留下联系方式，按授权的 CRM 流程处理，不在本仓库存储。

---

## 8. 例子：一个研究主题如何产生 5 种 X 触点？

**假设研究主题**：企业跨境付款的链上到账与本地法币到账区别（不宣称某新闻刚发生）。

1. **A：一句观点**  
   > A fast stablecoin transfer doesn't automatically mean a fast supplier payout.

2. **评论区回复**（有人讨论“onchain always instant”）  
   > Onchain finality and local beneficiary receipt are two separate milestones. Businesses need visibility into both.

3. **Quote**（有人写支付失败复盘）  
   > The operational question is not only why the transfer failed—but how quickly the team can identify the failed step.

4. **B：场景图文**  
   > USDC in → screening → conversion → local payout → reconciliation.  
   > Which handoff is hardest to manage in your operation?  
   > [Approved conceptual graphic]

5. **C：可公开能力/咨询**  
   > Building a USDC-to-local payout flow for your business?  
   > Share the destination and beneficiary type. We can discuss whether the requirements fit our current scope.  
   > [Verified contact route]

**重要**：这是 5 种可选触点，**不是同一天机械转发 5 次**。只有具备足够内容增量、遇到合适外部讨论时才逐步分发。

---

## 9. 四周试运营工作表

### 每个工作日最小节奏（建议总计 30–50 分钟，不含素材深度制作）

1. 10 分钟：看目标账号列表和关键词搜索的“最新”。
2. 10 分钟：筛选 8–10 条帖子；为值得回的 2–4 条写个性化评论。
3. 10 分钟：回答已有回复、回复私信/相关询问。
4. 10 分钟：登记触点、对方身份、来源和下一步；有素材制作日另外安排研究与审核。

如果没有值得回的帖子，允许当天零回复。**不把“每天固定回复数量”当目标本身。**

### Week 1｜上线基础与找人（11/16–11/22）

- 检查 Bio、置顶、真实官网咨询入口、私信设置、谁负责响应；如果 CTA 不通就不开始规模传播。
- 建立 30–40 个观察账号，记录每个为什么相关、公开讨论主题和基础评分。
- 人工回复总计 8–12 条有价值的讨论；原创 A 2 条、B 1 条；Quote 0–1 条。
- 记录至少 10 个可复盘的“原帖→我的回复→后续”的样本，允许零有效 Lead。

### Week 2｜验证最有可能触发需求的内容（11/23–11/29）

- 重点测试企业本地付款、全球发薪/合同工付款和支付基础设施合作三个议题的**相关人群质量**。
- 原创 A 1–2 条、B 2 条；C 若有批准证据则 1 条；高质量回复 10–15 条；Quote 1 条。
- 记录主动问“是否支持某市场/某场景”的业务对话，排除泛评论。
- 第一次判断是“有流量但没目标用户”还是“有目标用户但没转化入口”。

### Week 3｜对有效主题做有限强化（11/30–12/06）

- 沿用 Week 1–2 最相关的 1–2 个场景，**保留话题但换事实/切口**，不重复原句。
- 原创 A 1–2 条、B 1–2 条；如果拿到真实、可公开的产品/活动证据才做 C。
- 跟踪哪些类型账号回访主页、问业务问题；针对真实问题补一次答疑。
- 不因某个泛 Crypto 热点高浏览，就挤占业务相关内容。

### Week 4｜归因、销售反馈与去留（12/07–12/13）

- 按场景/内容形态/触达方法拆解所有有效对话与 Lead；去重来源。
- 确认 1 条咨询与其实际接触渠道的证据链，不要求每条都能确定严格因果。
- 同销售复盘已交接线索是否适配、是否存在误判，更新下轮 ICP。
- 形成 Go / Adjust / Stop 判断；**此时才考虑是否扩大内容制作或投入工具。**

### 首轮操作量建议（过程目标 ≠ 成效承诺）

- 建立 30–40 个高相关观察账号；
- 原创 10–14 条（A 约 5–6、B 约 4–6、C 0–2 条，仅有证据时发）；
- 40–55 条**实质性人工回复**（有足够相关机会才达到）；
- 2–4 次 Quote；
- 不为达标补贴无关内容或复制评论。

业务观察目标：先争取出现**3 次真实业务双向对话、1 条可以销售交接的有效 Lead**。这些数只是首轮可行性检验的**建议阈值**，不是既有基准或可以承诺的 ROI。即使没有 Lead，也应从账号活跃度、互动质量与路径问题中判断原因。

---

## 10. 记录方式：让 X 获客可被验收

先用现有 CRM/飞书授权范围或轻量实验表记录，不新建生产数据库。不要把联系人私密信息上传 GitHub。**GitHub 只放匿名字段模板及策略**。

### 触点级字段（建议）

- date、post_url（公开 URL）、format（A/B/C/Reply/Quote）、topic、target_role、target_company_segment、source_account_handle（公开账号）、message_type；
- published?（发布草稿与真实发布分开）、view_count（如当时可观测）、profile_visits（可观测才填）、engagement_by_relevant_person、reply_from_target?、business_question?；
- inquiry_channel（DM/site/email）、lead_record_id_hash（有 CRM ID 后假名化，严禁上传真实联系人信息）、handoff_status、sales_feedback_category；
- evidence_url、notes（不含客户秘密）、unknowns。

### 指标定义

- **目标人群互动数**：符合预定义角色/公司标准的独立账号，在固定窗口内回复、引用或主动联系；同一账号去重。
- **业务双向对话数**：YiPex 与可识别企业/角色围绕明确支付场景有至少一来一回；纯点赞、问候或技术玩笑不算。
- **X 来源有效 Lead 数**：来源在 X、身份和联系方式可识别、存在相关业务需求且达到销售交接口径的独立 Lead 数；以 CRM 交接记录为准。
- **有效咨询率** = X 来源有效咨询人数 / 观测窗口内 X 来源访问或可识别触点人数。分母若没有可靠追踪，不计算、不用“浏览量”冒充。
- **有效 Lead 率** = X 来源有效 Lead 数 / X 来源可识别咨询人数。去重后计算；如咨询为 0，记 N/A。
- **内容带来 Lead**：记录“直接来源”“自报来源”“最后可见触点”等不同归因类型，不能把与帖子同时发生的咨询全归因于该帖。

### 官网追踪样例

基于已确认的英文官网主页域名，可生成*待测试*的概念链接：
https://yipex.tech/?utm_source=x&utm_medium=organic_social&utm_campaign=x_pilot_202611&utm_content=post_A_01

- 示例不是已测试的业务联系页；需实测是否保留 UTM、能否点到有效表单、提交后能否关联来源。
- 每次真实帖子有独立 utm_content；若平台只让主页放一个链接，则先使用统一 bio 链接并记录其来源局限。
- DM/邮件很可能无法可靠拿到 last-click，可增加**人工询问“Where did you find us?”**，答案自报且不等同于严格因果归因。
- 首轮不购买归因 SaaS，不实现跨渠道全链路自动化。

### 质量审计：从结果倒查哪里失败

- **没有目标角色参与** → 检查目标账号选择、切入话题、回复是否与原文相关。
- **有目标角色互动却很少访问主页** → 检查回复是否提供信息价值、主页定位是否清晰。
- **主页访问但无咨询** → 检查置顶、Bio、链接、咨询入口是否明确且可用。
- **有咨询但 Lead 不适配** → 回头检查话题是否吸引了无需求的投资/薅羊毛人群，修正 ICP。
- **有有效 Lead 但不能归因** → 检查 X URL、UTM、人工来源记录和 CRM 去重，不先买复杂工具。

---

## 11. 发帖前审核与风险

### 一张最低可发布检查表

- [ ] 这是原创观察、真实引用、真实产品事实，还是模拟场景？对外文案不把模拟客户写成真实客户。
- [ ] 新闻事件/价格/监管有来源和日期；争议中的事实不写成定论。
- [ ] 有无实质信息增量？是客户愿意看到的话，还是“更快、更低成本、更全球”的套话？
- [ ] 涉及 YiPex 的币种、国家、速度、费用、牌照、银行、合作、客户或风险控制，已获当前对外口径确认？
- [ ] 需要图时优先用真实批准素材；没有价值不做图；不伪造 UI/客户、伙伴 Logo。
- [ ] CTA 与正文阶段匹配：A 可无 CTA，B 弱 CTA，C 可以明确咨询。
- [ ] 链接真实可打开，页面内容和语言与帖子一致，官网/表单能接受咨询。
- [ ] 未抄袭竞品文案，不冒充合作关系或使用未授权照片。
- [ ] 真实发布由授权人员**手动**完成，回填 URL/ID；否则标记 DRAFT/READY，不写 PUBLISHED。

### X 平台治理（2026-11-16 查阅）

- X 官方 [Automation Rules（2026-04 更新）](https://help.x.com/en/rules-and-policies/x-automation)：关键词触发的无邀约自动回复不可做；AI 自动回复机器人需要 X 事先书面明确批准；非 API 脚本控制网页存在账号风险；自动 DM/评论要遵守事先许可和反垃圾要求。
- X 官方 [Authenticity](https://help.x.com/en/rules-and-policies/authenticity)：禁止批量、不相关或重复的回复、提及和私信，以及操纵流量的行为。
- X 官方 [Account Behavior Best Practices](https://help.x.com/en/rules-and-policies/x-rules-and-best-practices)：回复应服务真实沟通，重复无邀约回复可能构成垃圾内容。
- 因此本轮只用**人选话题 → AI 可协助起草 → 人审核 → 人实际回复**，不接付费 API，不启用自动回复，也不批量联系陌生用户。

---

## 12. 负责人验收与停/继续标准

第 7 天看：观察账号是否真的出现相关业务问题、是否能写出不重复的高质量回复；如没有，优先换人群/问题来源，不能靠增加 AI 生成量解决。  
第 14 天看：是否出现目标企业角色的双向对话；若只是加密投资圈的互动，说明分发渠道选择偏了。  
第 30 天看：有无可回溯的相关商务咨询/有效 Lead；如暂未出现，至少要辨明问题出在**受众、内容、互动、主页 CTA、官网承接还是需求适配**。

决策框架：

- **Go / 扩大**：有效 Lead 出现、对方场景与产品适配、有重复可观察信号，且人工操作成本可接受。
- **Adjust / 换假设**：目标企业互动存在但主动咨询不足，定位具体漏斗阻力后只改 1–2 个变量。
- **Stop / 降投入**：主要互动来自非目标人群，经过两轮受众/场景调整仍无相关咨询，机会成本高于其他获客渠道。

**不得由 AI 自行把 3 次对话或 1 条 Lead 宣告为经营成功。**需要负责人结合线索质量和渠道机会成本判断。

---

## 13. 下一轮执行前的待确认项（不阻止本份方案入库）

1. **官方 X 账号句柄**、主页可编辑权限、谁实际负责发布与私信响应：当前未在本文件中验证。
2. **当前可用的正式商务咨询入口**与 UTM 传递/提交后落 CRM 的真实能力：未进行在线端到端测试。
3. **具体支付国家、币种、功能、合作方和合规公开边界**：本手册故意使用保守表达。发布时逐项核对，不拿旧 Deck 当最新对外事实。
4. **现有工作台 D-070 与新人工运营路径的产品职责**：本轮不改工作台；若以后整合需新任务与回归测试。
5. **目标人群是否在 X 活跃、哪些内容真正带 Lead**：尚无 YiPex 实验数据，4 周后复盘。

### 本轮交付状态

- 已完成：可直接执行的人工 X 分发与线索承接方案；三栏目、12 个回复场景、4 个 Quote、16 个原创短帖/模板、主页与 DM 模板、四周节奏、指标/诊断与安全边界。
- 未完成：真实 X 发帖、真实互动、官网表单端到端测试、销售 Lead 验证、自动化实现。**NOT_PUBLISHED / BUSINESS_EFFECT_NOT_VERIFIED**。
- 本文的例子均为**原创模拟文案**；四个参考账号的行为样本已单独列出来源，不将模拟帖子伪称竞品历史帖子。

