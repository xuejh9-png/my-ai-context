# 开题文献研究｜第一阶段归档（2026-11-12）

> 状态：文献出处与公开摘要核验完成；未声称全部论文已逐页通读。固定研究范围以 `../RESEARCH_SCOPE_LOCK.md` 为准。此文件是研究依据和文献索引，不修改任何既有统计结果或研究决定。

## 一、结论

1. 现有学术研究已经覆盖：营销因果增量（uplift）、异质性处理效应估计（CATE）、政策学习与预算约束优化、离线策略评价。因此不能声称本研究“首次使用uplift”“首次引入营销预算约束”“首次提出最优选客策略”或“提出新T-Learner算法”。
2. 本论文的可守住位置是：X5零售客户样本、二元营销短信/购买指标、固定触达比例（10%/20%/30%/50%）、四条可解释筛选规则，在独立测试集用AIPW作策略增量评价；以20%配额下增量策略与历史消费优先差异为主比较。此定位为有条件的经验性比较，不是算法创新。
3. 经济学解释是：购买概率高不等于营销使其增加购买的概率高；名额固定时应关注分配的机会成本。预实验结果不能推导真实利润、收入、ROI、最优触达人数。
4. X5官方数据页说明活动前历史购买、是否发生营销及之后购买标签，但目前未独立核验完整的随机化实施日志、短信日期和标签窗口；协变量平衡不代表严格随机化证据。正式因果措辞必须附带识别假设。

## 二、国外研究路线

### 1. 营销因果增量与预测/因果差异
Rzepakowski & Jaroszewicz（2012）将目标从一般购买概率转向行动引起的概率变化；Gutierrez & Gérardy（2017）总结uplift主要方法。Blake、Nosko和Tadelis（2015）的大型eBay现场实验，以及Ascarza（2018）的客户留存实验说明高购买意愿或高流失风险不一定对应高干预增量，两者具体场景与X5不同。Gordon等（2019）提示观测方法可能大幅偏离随机实验结果。

### 2. 异质性处理效应与机器学习工具
Athey & Imbens（2016）、Wager & Athey（2018）发展异质性估计；Künzel等（2019）综述元学习器与T-Learner。上述方法已经存在，本论文仅使用其中一种工具，不开展算法性能竞赛。

### 3. 政策价值与离线评价
Manski（2004）、Kitagawa & Tetenov（2018）以及Athey & Wager（2021）将处理效应信息连接到处理规则与福利/策略选择；Dudík等（2011）研究双重稳健的离线政策评价。我们仅评价固定的四种预设选客规则，不宣称求得全局理论最优策略。

### 4. 预算约束与营销场景
Langen & Huber（2023）将因果机器学习应用于零售优惠券与客户策略选择；Gubela等（2020）区分转化增量与收入/利润增量；Ai等（2022）、Albert & Goldenberg（2022）、Sun等（2024）已将uplift与预算约束、激励分配结合；Gubela等（2024）研究多处理促销。这些成果构成研究创新性边界。

## 三、国内研究现状

钱浩祺等（2021）系统讨论机器学习与反事实预测/识别；郭峰、陶旭辉（2023）综述机器学习与因果推断；陶旭辉、郭峰（2023）讨论异质性政策评估与可检验性；胡尊国等（2022）将因果森林应用于区域政策异质性。清华大学周天麒（2022）硕士论文已经比较Criteo营销增益模型，说明“营销uplift在国内尚无人研究”不成立。国内综述与营销场景的连接可作为本论文的文献组织方式，但不能凭有限检索证明完整的研究空白。

## 四、开题正文拟用文献综述结构

- 2.1 传统客户评分、自然购买与营销因果增量的区别。
- 2.2 异质性因果效应及T-Learner等机器学习工具。
- 2.3 约束下的政策学习、AIPW/IPW离线策略价值与资源配置效率。
- 2.4 文献评述：现有方法成熟，本文提供具体X5案例下四策略及配额的实证比较；限制在购买人数增量，不推断利润。

## 五、文献索引（已核验题录；A=正式出版源/机构库记录，B=学位论文馆藏摘要）

- **R01** Manski (2004). [Statistical Treatment Rules for Heterogeneous Populations](https://doi.org/10.1111/j.1468-0262.2004.00530.x). A。
- **R02** Kitagawa & Tetenov (2018). [Who Should Be Treated? Empirical Welfare Maximization Methods for Treatment Choice](https://doi.org/10.3982/ECTA13288). A。
- **R03** Athey & Wager (2021). [Policy Learning With Observational Data](https://doi.org/10.3982/ECTA15732). A。
- **R04** Künzel et al. (2019). [Metalearners for estimating heterogeneous treatment effects using machine learning](https://doi.org/10.1073/pnas.1804597116). A。
- **R05** Wager & Athey (2018). [Estimation and Inference of Heterogeneous Treatment Effects using Random Forests](https://doi.org/10.1080/01621459.2017.1319839). A。
- **R06** Athey & Imbens (2016). [Recursive partitioning for heterogeneous causal effects](https://doi.org/10.1073/pnas.1510489113). A。
- **R07** Dudík, Langford & Li (2011). [Doubly Robust Policy Evaluation and Learning](https://mlanthology.org/icml/2011/dudik2011icml-doubly/). A。
- **R08** Gutierrez & Gérardy (2017). [Causal Inference and Uplift Modelling: A Review of the Literature](https://proceedings.mlr.press/v67/gutierrez17a.html). A。
- **R09** Rzepakowski & Jaroszewicz (2012). [Decision trees for uplift modeling with single and multiple treatments](https://doi.org/10.1007/s10115-011-0434-0). A。
- **R10** Blake, Nosko & Tadelis (2015). [Consumer Heterogeneity and Paid Search Effectiveness: A Large-Scale Field Experiment](https://doi.org/10.3982/ECTA12423). A。
- **R11** Ascarza (2018). [Retention Futility: Targeting High-Risk Customers Might Be Ineffective](https://doi.org/10.1509/jmr.16.0163). A。
- **R12** Gordon et al. (2019). [A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook](https://doi.org/10.1287/mksc.2018.1135). A。
- **R13** Langen & Huber (2023). [How causal machine learning can leverage marketing strategies: Assessing and improving the performance of a coupon campaign](https://doi.org/10.1371/journal.pone.0278937). A。
- **R14** Gubela, Lessmann & Jaroszewicz (2020). [Response transformation and profit decomposition for revenue uplift modeling](https://doi.org/10.1016/j.ejor.2019.11.030). A。
- **R15** Ai et al. (2022). [LBCF: A Large-Scale Budget-Constrained Causal Forest Algorithm](https://doi.org/10.1145/3485447.3512103). A。
- **R16** Sun et al. (2024). [End-to-End Cost-Effective Incentive Recommendation under Budget Constraint with Uplift Modeling](https://doi.org/10.1145/3640457.3688147). A。
- **R17** Albert & Goldenberg (2022). [E-Commerce Promotions Personalization via Online Multiple-Choice Knapsack with Uplift Modeling](https://doi.org/10.1145/3511808.3557100). A。
- **R18** Gubela, Lessmann & Stöcker (2024). [Multiple Treatment Modeling for Target Marketing Campaigns: A Large-Scale Benchmark Study](https://doi.org/10.1007/s10796-022-10283-4). A。
- **R19** 郭峰、陶旭辉 (2023). [机器学习与社会科学中的因果关系：一个文献综述](https://doi.org/10.13821/j.cnki.ceq.2023.01.01). A。
- **R20** 陶旭辉、郭峰 (2023). [异质性政策效应评估与机器学习方法：研究进展与未来方向](https://doi.org/10.19744/j.cnki.11-1235/f.2023.0127). A。
- **R21** 钱浩祺、龚嫣然、吴力波 (2021). [更精确的因果效应识别：基于机器学习的视角](https://doi.org/10.12012/CJoE2021-0027). A。
- **R22** 胡尊国等 (2022). [区域协调发展政策效果的再评估——来自因果森林算法的异质性处理效应分析](https://doi.org/10.16513/j.cnki.cje.2022.02.005). A。
- **R23** 周天麒 (2022). [基于增益模型的精细化营销活动效果研究（清华大学应用统计硕士）](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=276335). B。
- **R24** Ellickson, Kar & Reeder (2023). [Estimating Marketing Component Effects: Double Machine Learning from Targeted Digital Promotions](https://doi.org/10.1287/mksc.2022.1401). A。

## 六、数据事实核验（非核心学术文献）

- [X5原竞赛说明](https://ods.ai/competitions/x5-retailhero-uplift-modeling)：短信营销有成本；原竞赛按uplift评分选前30%用户做质量检验。
- [X5官方数据页](https://ods.ai/competitions/x5-retailhero-uplift-modeling/data)：purchases为沟通前交易历史；treatment_flg表示是否沟通；target表示其后是否购买。官方公开网页未在本轮证明完整的严格随机分配实施细节。
- [scikit-uplift X5数据说明](https://www.uplift-modeling.com/en/v0.4.1/api/datasets/fetch_x5.html)：原表结构与规模。

## 七、必须保留的研究风险

- 文献来源和摘要已经核验；并非24篇全文完成逐页评阅，亦非所有数据库的穷尽式检索。
- X5完整随机化机制、真实短信发送时点和标签窗口未被当前核验闭合；不能把协变量平衡当成随机化证明。
- 仅研究二元购买人数增量及在等触达单位成本、用满配额假设下的相对配置效率；不得写成利润最优化。
- 已有预算约束uplift研究与中文学位论文，禁止夸大创新性。
- 开题写作引文应追溯原始正式出版记录，不以本摘要替代论文原文。
