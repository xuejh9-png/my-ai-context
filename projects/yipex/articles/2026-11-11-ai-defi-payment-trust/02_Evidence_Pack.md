# Evidence Pack｜AI、DeFi 护城河与企业稳定币支付信任

- 日期：2026-11-11
- 对应文章：[中文正文 V1](./01_Article_ZH_V1_SELF_REVIEWED.md)
- 状态：RESEARCH_RECHECKED / ADJUDICATED_V1.1 / USER_APPROVAL_PENDING / NOT_DEPLOYED
- 用途：核对外部研究中的论点与我们针对企业跨境支付提出的延伸判断，**不是** YiPex 竞争优势已被验证的证明。

## 一、明确来源

1. **P1：一手投资观点（作者直接发布）**：Spencer Applebaum，Multicoin Capital，2026-11-10，*DeFi Moats in an AI World and the Implications for Value Capture*。https://multicoin.capital/zh/2026/11/10/defi-moats-in-an-ai-world-and-the-implications-for-value-capture/
2. **P2：中文二次编译**：TechFlow，2026-11-11，《写一个借贷协议只需一下午：AI 时代，DeFi 靠哪三道护城河真正赚钱？》。https://www.techflowpost.com/article/35279
3. **P3：独立学术研究**：Wenxin Du、Catherine Huang、David Scharfstein，BIS Working Paper 1385，2026-10-19，*Competing Rails for Cross-border Payments: Banks, Fintechs, and Stablecoins*。https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins
4. **P4：国际标准制定机构公开报告**：FATF，2026-07-16，*Seventh Targeted Update on Implementation of the FATF Standards on Virtual Assets/VASPs*。https://www.fatf-gafi.org/en/publications/Fatfrecommendations/targeted-updated-virtualassets-vasps-2026.html
5. **P5：事件相关主体一手披露（仅能证明其公开声明）**：Binance，2026-11-03，*Binance October 29 Security Incident: Preliminary Findings and Response Update*。https://www.binance.com/en/square/post/384328127385979

## 二、关键论点映射

| Claim | 正文采用的说法 | 证据性质 | 适用边界 |
| --- | --- | --- | --- |
| C01 | 作者用“一下午写出借贷协议”强调 AI 降低软件开发成本 | P1/P2 | **作者的修辞/投资判断**，不是经过审计的生产系统 benchmark |
| C02 | 原文三大护城河＝分销、资本、专有数据；风险容忍度是市场切入口 | P1 | 适用于作者讨论的 DeFi 价值捕获框架；不直接等同 B2B 支付结论 |
| C03 | 客户关系、真实资本、专有信息比代码更难复制 | P1 | 作者观点，正文明确表示企业支付类比属于分析延伸 |
| C04 | 稳定币跨境付款可能包含链上之外的兑换、提现、银行处理成本 | P3 | BIS 研究选取的货币对、路径及金额；不可直接得到所有大额 B2B 费率 |
| C05 | BIS 指出美元稳定币与非美元货币的流动性总体上普遍很薄 | P3 | 研究样本与观察范围；具体走廊实时流动性仍须单独核实 |
| C06 | 虚拟资产监管的风险评估、许可执行和持续监督仍有落地缺口 | P4 | FATF 报告评估的是 VA/VASP 标准实施；**不**等于所有支付公司须持同一类牌照 |
| C07 | 企业支付中客户稳定使用、资本调度、风控数据可能构成差异化 | 综合 P1/P3/P4 的机制推断 | 属于跨行业推论；不是一组已由实证识别的护城河因果估计 |
| C08 | Multicoin 没有把信任列为第四道护城河，但明确写到积累三道壁垒需要“赢得信任”；BIS 将“对中介的信任”列为竞争力因素 | P1/P2/P3 | 事实是原文措辞；企业采购视角及“履约检验信任”的归纳属于本文分析 |
| C09 | BIS 认为部分发达市场→新兴市场走廊的稳定币报价优势与资本管制扭曲相关，而非技术本身 | P3 | 不对所有贸易走廊、全部支付规模、全部法域推断相同因果 |
| C10 | Multicoin 的开发成本对比：五年前约 300 万美元、五名工程师、六个月；现在一个周末搭出大部分框架 | P1/P2 | 作者说明性对比，**不是**经统一样本验证的成本压降测算或生产质量保证 |
| C11 | Multicoin 举 Robinhood 约 2,800 万已入金账户；风险策展机构平均费率 19bp、OnRe 为 75bp + 20% 收益分成 | P1/P2 | 两组都是原作者呈现的例证，未做独立财报审计；不同业务费率差不能归因于数据单一因素 |
| C12 | 币安声明 2026-10-29 安全事件约 63.4 亿美元数字资产受影响；截至 2026-11-03 已补足约 98% 受影响代币资产 | P5 | **主体自披露而非独立审计**；“补足”不等于“追回”，不代表全部完成或风险已排除；**不采用净流出 3% 结论** |
| C13 | 原文的 Project 0 与 USD.ai 是未充分服务细分市场的例证 | P1/P2 | 这些 DeFi 业务不能证明企业支付的细分客户需求、市场规模或 YiPex 能力 |
| C14 | FATF 所述的实施缺口含风险缓释、许可/注册落地、识别从事 VASP 活动的主体、风险监督与执法 | P4 | 仅针对其报告的监管实施范畴，不可当作企业具体牌照法律意见 |

## 三、公司业务事实边界

- 已批准最新公开规则：[`DECISIONS.md` D-074](../../DECISIONS.md)，官网对外仅 USDC。**本篇正文没有出现其他稳定币品牌或服务能力承诺**。
- YiPex 公开定位是企业级稳定币跨境支付基础设施，旧版 Deck 中的币种、覆盖、效率数字可能与现行公开口径不同。本篇不使用旧 Deck 的费率、到账时间、覆盖数或自有流动性宣传。
- 本篇没有证据证明 YiPex 拥有自有风险资本、专有风控模型、已实现的成本优势或可提供绝对安全保障；均不得当作公司现状。
- 文中“10 万美元付款”为**概念示例**，并非真实客户案例或报价。

## 四、尚未核实/不采用

- 仍不采用未经独立核对的储备收益分配金额、协议收入推算、币安“资产净流出 3%”及“资金全部追回”等论断。本篇采用的 Robinhood / OnRe 数字明确归为作者举例，不冒充独立审计；币安事件仅以 2026-11-03 官方披露的特定进展为准。
- 未验证 YiPex 目标客户对“AI 与支付信任”这一选题的搜索量、搜索意图、CRM 需求、有效 Lead 和销售反馈。
- 未实测 YiPex 产品在特定国家、币种、付款路径的能力；产品段不推断可服务的走廊。
- 独立二审已完成，ChatGPT 已裁决并修订为 V1.1 候选；**负责人尚未批准中文正文**，产品/法务公开表达审核（如必要）、英文版和工程 QA 均未完成。

## 五、表达风险与建议

1. 避免“AI 能在一下午开发**安全的金融公司**”，只能写作者把代码生成速度作为比喻。
2. 避免“所有跨境付款链上更便宜/更快”；比较必须以 **完整收兑付路径** 为单位。
3. 不把 BIS 汇款研究样本结论直接升级为企业支付领域的普遍定价结论。
4. 不把 FATF 的跨国标准实施评估写成 YiPex 法律意见或牌照背书。
5. 将“分销、资本、数据”的作者观点与“企业可信赖交付”的编辑推论明确区分。

## 六、BIS WP1385 防失真硬约束（2026-11-11 二审后新增）

- 引用论文关于部分走廊 FX 价格优势时，必须保留“**优势反映与资本管制相关的扭曲，而不是技术本身**”的因果方向；不得简化为“可能受资本管制影响”“综合取决于市场条件”等中性替代。
- 同一 Findings 结论中的要素不得随意丢失：市场流动性、可靠的法币通道、监管合规、**对中介的信任**。
- 论文称美元稳定币与非美元货币流动性 **generally very thin**，不能无证据降格成“部分市场可能偏弱”。
- 研究属于其选定的跨境汇款样本与货币对，不得扩写成所有大额 B2B 贸易付款的成本或合规结论。
- 本约束约束**引用准确性**，并非新设 YiPex 业务事实；同类稿件引用本论文应复核该事实约束。
