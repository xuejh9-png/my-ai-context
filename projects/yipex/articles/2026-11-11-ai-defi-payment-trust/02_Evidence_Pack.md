# Evidence Pack｜AI、DeFi 护城河与企业稳定币支付信任

- 日期：2026-11-11
- 对应文章：[中文正文 V1](./01_Article_ZH_V1_SELF_REVIEWED.md)
- 状态：RESEARCH_CHECKED / CLAIMS_SCOPED / NOT_APPROVED
- 用途：核对外部研究中的论点与我们针对企业跨境支付提出的延伸判断，**不是** YiPex 竞争优势已被验证的证明。

## 一、明确来源

1. **P1：一手投资观点（作者直接发布）**：Spencer Applebaum，Multicoin Capital，2026-11-10，*DeFi Moats in an AI World and the Implications for Value Capture*。https://multicoin.capital/zh/2026/11/10/defi-moats-in-an-ai-world-and-the-implications-for-value-capture/
2. **P2：中文二次编译**：TechFlow，2026-11-11，《写一个借贷协议只需一下午：AI 时代，DeFi 靠哪三道护城河真正赚钱？》。https://www.techflowpost.com/article/35279
3. **P3：独立学术研究**：Wenxin Du、Catherine Huang、David Scharfstein，BIS Working Paper 1385，2026-10-19，*Competing Rails for Cross-border Payments: Banks, Fintechs, and Stablecoins*。https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins
4. **P4：国际标准制定机构公开报告**：FATF，2026-07-16，*Seventh Targeted Update on Implementation of the FATF Standards on Virtual Assets/VASPs*。https://www.fatf-gafi.org/en/publications/Fatfrecommendations/targeted-updated-virtualassets-vasps-2026.html

## 二、关键论点映射

| Claim | 正文采用的说法 | 证据性质 | 适用边界 |
| --- | --- | --- | --- |
| C01 | 作者用“一下午写出借贷协议”强调 AI 降低软件开发成本 | P1/P2 | **作者的修辞/投资判断**，不是经过审计的生产系统 benchmark |
| C02 | 原文三大护城河＝分销、资本、专有数据；风险容忍度是市场切入口 | P1 | 适用于作者讨论的 DeFi 价值捕获框架；不直接等同 B2B 支付结论 |
| C03 | 客户关系、真实资本、专有信息比代码更难复制 | P1 | 作者观点，正文明确表示企业支付类比属于分析延伸 |
| C04 | 稳定币跨境付款可能包含链上之外的兑换、提现、银行处理成本 | P3 | BIS 研究选取的货币对、路径及金额；不可直接得到所有大额 B2B 费率 |
| C05 | 美元稳定币与非美元货币交易对可能流动性较薄 | P3 | 研究样本和观察范围内；具体走廊实时流动性须单独核实 |
| C06 | 虚拟资产监管的风险评估、许可执行和持续监督仍有落地缺口 | P4 | FATF 报告评估的是 VA/VASP 标准实施；**不**等于所有支付公司须持同一类牌照 |
| C07 | 企业支付中客户稳定使用、资本调度、风控数据可能构成差异化 | 综合 P1/P3/P4 的机制推断 | 属于跨行业推论；不是一组已由实证识别的护城河因果估计 |
| C08 | 信任是端到端履约的可观察结果，而非原文第四道护城河 | 编辑定义 + P1 的明确分类 | 属于文章主线，不代表 Multicoin 原文列出四道壁垒 |

## 三、公司业务事实边界

- 已批准最新公开规则：[`DECISIONS.md` D-074](../..//DECISIONS.md)，官网对外仅 USDC。**本篇正文没有出现其他稳定币品牌或服务能力承诺**。
- YiPex 公开定位是企业级稳定币跨境支付基础设施，旧版 Deck 中的币种、覆盖、效率数字可能与现行公开口径不同。本篇不使用旧 Deck 的费率、到账时间、覆盖数或自有流动性宣传。
- 本篇没有证据证明 YiPex 拥有自有风险资本、专有风控模型、已实现的成本优势或可提供绝对安全保障；均不得当作公司现状。
- 文中“10 万美元付款”为**概念示例**，并非真实客户案例或报价。

## 四、尚未核实/不采用

- 不采用原文中 Tether、Hyperliquid 等涉及资产规模、利润率、分成率、黑客事故与其他重大事件的具体数字；未经对应主体或原始数据库独立核验。
- 未验证 YiPex 目标客户对“AI 与支付信任”这一选题的搜索量、搜索意图、CRM 需求、有效 Lead 和销售反馈。
- 未实测 YiPex 产品在特定国家、币种、付款路径的能力；产品段不推断可服务的走廊。
- 未完成独立二审、产品/法务公开表达审核、英文版和工程 QA。

## 五、表达风险与建议

1. 避免“AI 能在一下午开发**安全的金融公司**”，只能写作者把代码生成速度作为比喻。
2. 避免“所有跨境付款链上更便宜/更快”；比较必须以 **完整收兑付路径** 为单位。
3. 不把 BIS 汇款研究样本结论直接升级为企业支付领域的普遍定价结论。
4. 不把 FATF 的跨国标准实施评估写成 YiPex 法律意见或牌照背书。
5. 将“分销、资本、数据”的作者观点与“企业可信赖交付”的编辑推论明确区分。
