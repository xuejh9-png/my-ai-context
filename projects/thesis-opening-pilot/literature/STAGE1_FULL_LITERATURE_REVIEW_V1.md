# 毕业论文｜第一阶段文献研究与研究缺口报告

> 版本：V1.0；核验日期：2026-11-12；研究边界：不修改已锁定题目、X5数据、四策略及20%主比较。

**核验说明**：24条正式文献/学位论文的出版信息、链接及公开摘要已查证；其中部分已查看开放正文，**不代表24篇均已逐页阅读全文**。

## 一、研究定位与核验边界

固定论文题目：《因果机器学习视角下的营销资源配置——基于零售客户数据的实证研究》。数据为X5 RetailHero；考察同一候选客户集、相同触达比例下的客户筛选策略价值。本文献研究不修改既定预实验题目、方法和主指标。

本轮核实的是论文/期刊/机构库的题名、作者、发表信息、DOI（如有）及公开摘要或可见正文；不把“存在文献链接”等同于已逐页通读全部论文。A级表示期刊、会议、出版社、高校/期刊原始页面验证；B级表示学位论文馆藏摘要。来源证据等级不代表文献研究质量排序。

## 二、国外研究现状与可直接使用的综述文字

（一）从预测行为到识别营销干预的因果效应。传统营销分类模型通常预测客户是否购买，却不直接回答“如果给某客户发短信，比不发短信能额外增加多少购买概率”。Rzepakowski和Jaroszewicz（2012）指出，决策场景需要建模干预引起的概率变化而非仅是类别概率；Gutierrez和Gérardy（2017）将uplift研究划分为双模型、类别变换和直接建模等路径。Blake等（2015）通过eBay付费搜索的大规模现场实验发现，购买意愿较强的已有用户可能贡献大量广告支出但未产生相应增量；Ascarza（2018）的留存研究同样表明高流失风险并不必然对应高干预收益。二者属于不同营销情境，不能将具体效果直接外推到X5短信场景。[R08–R11]

（二）异质性处理效应估计方法。Athey和Imbens（2016）研究因果效应异质性的递归分割方法；Wager和Athey（2018）构建因果森林以估计异质性处理效应；Künzel等（2019）系统提出了利用机器学习估计条件平均处理效应的元学习器，涵盖本论文使用的T-Learner。该领域已形成成熟方法谱系，因此本研究将T-Learner视为工具，而非方法创新。[R04–R06]

（三）从估计效果转向政策价值。Manski（2004）从统计处理规则出发研究基于异质性的分配决策；Kitagawa和Tetenov（2018）研究以经验福利最大化选择处理对象；Athey和Wager（2021）进一步探讨满足预算等现实约束条件的政策学习；Dudík等（2011）研究历史数据下的双重稳健离线政策评价。这些成果说明：一个预测模型是否准确与一种干预策略在约束下产生多少因果增量，是两个不同但相关的问题。[R01–R03,R07]

（四）营销场景的政策学习及经济价值边界。Gordon等（2019）利用Facebook大型随机实验说明，常见观测方法可能偏离实验因果结果，提示分配机制未核实会影响结论可信度。Langen和Huber（2023）将因果机器学习应用于零售优惠券，考察购买反应异质性并研究目标客户选择。Gubela等（2020）进一步提出收入增量及利润分解框架，指出购买/转化增量和经营利润并非相同目标。Gubela等（2024）研究多处理强度与营销推广的效果比较。由此，本论文只能主张在二元购买指标、等成本触达假设下的条件性资源配置效率，不能把新增购买推论为利润最大化。[R12–R14,R18]

（五）预算约束下的已有工作。Ai等（2022）的LBCF研究、Albert和Goldenberg（2022）的在线优惠分配研究，以及Sun等（2024）的端到端激励推荐，均已明确讨论预算约束与个体增量相结合。因此，不应把“首次引入预算约束”“首次利用uplift选择营销对象”“提出全新最优算法”作为本研究创新点。本文与这些研究的差异在于：固定二元短信触达和用满比例配额，比较四条可解释规则的离线增量，不求解异质补贴金额、不同触达成本或动态背包优化。[R15–R17]

## 三、国内研究现状与可直接使用的综述文字

国内经济学与社会科学已有关于机器学习和因果推断结合的系统讨论。钱浩祺等（2021）从样本匹配与反事实预测等角度阐述机器学习对因果效应识别的辅助作用；郭峰和陶旭辉（2023）总结机器学习在混杂因素控制、异质性识别和外部有效性研究中的机会及局限；陶旭辉和郭峰（2023）进一步关注异质性政策效应评估、模型可接受性、过程可检验性和结论稳健性。胡尊国等（2022）将因果森林应用于区域政策的异质性效应研究，说明因果机器学习在国内经济学政策评价领域已有具体应用。[R19–R22]

营销增益建模也不是国内学术界的空白。清华大学2022年一篇公开硕士学位论文已基于Criteo数据比较多种增益模型方法。本研究不可据此主张“国内首次开展营销因果增量分析”，只能在特定数据、策略评价口径与经济学解释维度提出较有限的经验性贡献。[R23]

当前国内可直接对接的正式综述偏向因果估计方法和政策异质性，营销增益应用文献则与应用统计、算法研究交叉；这构成我们组织综述的两条文献脉络，但不足以证明没有其他采用X5数据、完全相同四策略的已有研究。

## 四、对本论文的研究缺口判断

【已知已有研究覆盖】因果增量排序、二元处理效应学习、预算约束政策优化、离线政策评价、营销实证应用。这些均不能作为“首次”创新。

【本论文可守住的研究位置】在一套可追溯的X5客户数据及给定识别假设下，以经济学资源配置效率为主问题，统一比较随机、无短信购买概率、历史消费金额和预测增量四种可解释选客规则；在10%、20%、30%、50%固定触达配额下，使用独立测试集AIPW比较策略增量，并将20%下“增量策略减历史消费”预设为主比较。

【学术贡献表达建议】不是创新算法，而是“提供一个基于真实零售客户数据的、可复核的、固定资源约束下策略增量比较案例，说明客户购买倾向排序与干预增量排序可能给出不同配置结论，并以经济学机会成本语言解释其含义”。这是谨慎的研究定位，不是已证成的普遍规律。

【尚未闭合的研究缺口】X5官方公开数据说明了先前购买历史、营销标记及之后购买标记，但未给出可独立核验的完整随机化实施记录、明确短信发送日期与标签观察窗口；可观测特征平衡不等于随机化证明。若新证据实质否定识别前提，应据实降低因果结论力度并报告导师，不能静默宣称实验严格随机。

## 五、开题报告文献综述建议框架

2.1 营销资源配置与增量效果：预测购买概率、自然转化与因果增量之间的区别（重点引R09–R11、R13）。

2.2 异质性处理效应与因果机器学习：CATE、元学习器和因果森林的研究进展（重点引R04–R06、R08、R19–R21）。

2.3 资源约束下的政策学习与离线评价：处理分配规则、策略价值与双重稳健评价（重点引R01–R03、R07、R15–R17）。

2.4 文献评述与本文定位：已有方法成熟，本文只提供X5场景下的固定配额、四规则、购买人数增量离线比较，并明确识别及经济价值边界（重点引R12、R14、R18、R22、R23）。

## 六、交付验收和后续风险

已完成：24条文献/学位论文记录的出处核验与定位，按文献谱系整理国内外研究现状和可直接改写进入开题报告的综述文字；核查X5主办方数据页和竞赛目标；识别三类容易夸大的创新性表述。

未完成且不得假装完成：24篇均已阅读全文、对所有数据库开展穷尽式检索、证明没有重复研究、正式核实X5完整随机化实施、提供可直接计算利润的经营指标、核对学校定制开题格式。下一阶段必须围绕这些边界推进研究设计。

论文作者/年份/DOI与研究结论以本清单链接的正式记录为准；期刊摘要级核验不应被写作过程包装为全文逐页阅读。引用时以原始论文为直接引文，避免引用商业解读文章代替原文。

## 七、来源已核验的核心文献证据表

|编号|文献（年份）|角色|用于论文的结论/边界|核验级别|
|---|---|---|---|---|
|R01|[Statistical Treatment Rules for Heterogeneous Populations](https://doi.org/10.1111/j.1468-0262.2004.00530.x)（2004）|政策选择|经济学处理规则与福利/后悔值的理论起点；不是营销模型|A：期刊原始记录+摘要|
|R02|[Who Should Be Treated? Empirical Welfare Maximization Methods for Treatment Choice](https://discovery.ucl.ac.uk/id/eprint/10038909/)（2018）|政策选择|从异质性反应出发优化处理分配，解释为什么应比较策略价值|A：高校论文库+期刊记录/摘要|
|R03|[Policy Learning With Observational Data](https://ideas.repec.org/a/wly/emetrp/v89y2021i1p133-161.html)（2021）|政策选择|政策学习可以接受预算等约束，并使用双重稳健估计；本论文是固定规则的离线比较，非复现其最优学习器|A：期刊索引+作者摘要|
|R04|[Metalearners for estimating heterogeneous treatment effects using machine learning](https://pubmed.ncbi.nlm.nih.gov/30770453/)（2019）|异质性估计|支持T-Learner作为既有CATE估计工具，不能声称自创算法|A：PubMed期刊元数据+摘要|
|R05|[Estimation and Inference of Heterogeneous Treatment Effects using Random Forests](https://doi.org/10.1080/01621459.2017.1319839)（2018）|异质性估计|说明非参数因果森林与异质性估计的成熟发展；本研究不声称其优劣|A：期刊页面+摘要|
|R06|[Recursive partitioning for heterogeneous causal effects](https://pubmed.ncbi.nlm.nih.gov/27382149/)（2016）|异质性估计|处理效应异质性与分组估计的基础；不是增量选客首创|A：PubMed期刊元数据+摘要|
|R07|[Doubly Robust Policy Evaluation and Learning](https://mlanthology.org/icml/2011/dudik2011icml-doubly/)（2011）|离线评价|用历史行为反馈做离线策略评价的双重稳健思想，与论文AIPW评价相关；需要对应识别前提|A：会议原始资料+摘要|
|R08|[Causal Inference and Uplift Modelling: A Review of the Literature](https://proceedings.mlr.press/v67/gutierrez17a.html)（2017）|增量建模|回顾双模型、类别变换和直接增量学习三路线；说明uplift属于成熟研究方向|A：PMLR官方全文入口+摘要|
|R09|[Decision trees for uplift modeling with single and multiple treatments](https://link.springer.com/article/10.1007/s10115-011-0434-0)（2012）|增量建模|对比传统分类与干预引起的概率变化，早期直接增量树方法|A：Springer期刊原始页+摘要|
|R10|[Consumer Heterogeneity and Paid Search Effectiveness: A Large-Scale Field Experiment](https://doi.org/10.3982/ECTA12423)（2015）|营销实验|高购买意向人群不一定更受广告影响；提供增量导向的因果动机（非短信直接证据）|A：期刊原始页+摘要|
|R11|[Retention Futility: Targeting High-Risk Customers Might Be Ineffective](https://journals.sagepub.com/doi/10.1509/jmr.16.0163)（2018）|营销实验|高流失风险不必然是最佳挽留对象；说明“预测风险”与“干预响应”区别（与购买结果场景不同）|A：期刊原始页+摘要|
|R12|[A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook](https://doi.org/10.1287/mksc.2018.1135)（2019）|营销实验|即使控制大量可观测变量，观测法也可能偏离随机实验估计，强调X5识别假设的风险|A：INFORMS期刊页面+摘要|
|R13|[How causal machine learning can leverage marketing strategies: Assessing and improving the performance of a coupon campaign](https://pmc.ncbi.nlm.nih.gov/articles/PMC9833560/)（2023）|营销政策应用|直接用营销券、异质性效应与政策学习做客户选择；可作为最相近前人工作之一|A：PubMed Central开放全文+摘要|
|R14|[Response transformation and profit decomposition for revenue uplift modeling](https://www.htw-berlin.de/forschung/online-forschungskatalog/publikationen/publikation?eid=17061)（2020）|价值边界|区分转化增量、收入增量和利润，支持本研究只讨论购买人数、不能推导ROI|A：高校出版记录+期刊摘要|
|R15|[LBCF: A Large-Scale Budget-Constrained Causal Forest Algorithm](https://dblp.org/rec/conf/www/AiLGYXZZJ22.html)（2022）|预算约束|已提出预算约束下因果化激励选择，禁止称“首次将预算约束引入uplift”|A：DBLP会议元数据+预印本摘要|
|R16|[End-to-End Cost-Effective Incentive Recommendation under Budget Constraint with Uplift Modeling](https://doi.org/10.1145/3640457.3688147)（2024）|预算约束|联合uplift预测与预算分配优化；我们的研究只比较固定触达配额，不处理不同激励成本|A：ACM会议原始页+摘要|
|R17|[E-Commerce Promotions Personalization via Online Multiple-Choice Knapsack with Uplift Modeling](https://cris.bgu.ac.il/en/publications/e-commerce-promotions-personalization-via-online-multiple-choice-/)（2022）|预算约束|考虑促销优惠与预算约束，说明更复杂的动态/金额优化已存在|A：高校出版数据库+摘要|
|R18|[Multiple Treatment Modeling for Target Marketing Campaigns: A Large-Scale Benchmark Study](https://ideas.repec.org/a/spr/infosf/v26y2024i3d10.1007_s10796-022-10283-4.html)（2024）|营销政策应用|多种促销处理和连续结果的营销对照研究；与我们的二元短信处理/购买指标不同|A：期刊索引+摘要|
|R19|[机器学习与社会科学中的因果关系：一个文献综述](https://nsd.pku.edu.cn/xzyj/cbw/jjxjk/qkml/528122.htm)（2023）|国内综述|中国经济学背景下机器学习与因果识别的结合、优势和局限|A：北大国家发展研究院期刊页面+摘要|
|R20|[异质性政策效应评估与机器学习方法：研究进展与未来方向](https://ir.pku.edu.cn/handle/20.500.11897/699952)（2023）|国内综述|介绍HTE评估的政策价值和算法可接受性、稳健性局限|A：北大机构库+摘要|
|R21|[更精确的因果效应识别：基于机器学习的视角](https://cjoe.cjoe.ac.cn/CN/Y2021/V1/I4)（2021）|国内方法|机器学习在反事实预测、匹配和识别中的位置；不等于自动解决内生性|A：计量经济学报目录+摘要|
|R22|[区域协调发展政策效果的再评估——来自因果森林算法的异质性处理效应分析](https://tsjj.cbpt.cnki.net/portal/journal/portal/client/paper/fa8f10b8b46e89d5412b39d6cb2f1d7f)（2022）|国内实证|经济学领域利用因果森林研究政策异质性，但政策领域不同于营销短信|A：期刊原始页面+摘要|
|R23|[基于增益模型的精细化营销活动效果研究](https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=276335)（2022）|国内学位论文|已比较多种uplift算法及Criteo数据，提醒“用uplift做营销”并非国内研究空白|B：清华学位论文馆藏摘要；未核全文|
|R24|[Estimating Marketing Component Effects: Double Machine Learning from Targeted Digital Promotions](https://doi.org/10.1287/mksc.2022.1401)（2023）|营销政策应用|个性化邮件营销中的因果效应与内容异质性，与“谁该触达”相邻而不相同|A：INFORMS期刊页面+摘要|

## 八、参考文献与可追踪链接

R01. Manski, C. F.. Statistical Treatment Rules for Heterogeneous Populations[J/CP/D]. Econometrica 72(4):1221–1246, 2004. DOI: 10.1111/j.1468-0262.2004.00530.x. 来源：https://doi.org/10.1111/j.1468-0262.2004.00530.x
R02. Kitagawa, T.; Tetenov, A.. Who Should Be Treated? Empirical Welfare Maximization Methods for Treatment Choice[J/CP/D]. Econometrica 86(2):591–616, 2018. DOI: 10.3982/ECTA13288. 来源：https://discovery.ucl.ac.uk/id/eprint/10038909/
R03. Athey, S.; Wager, S.. Policy Learning With Observational Data[J/CP/D]. Econometrica 89(1):133–161, 2021. DOI: 10.3982/ECTA15732. 来源：https://ideas.repec.org/a/wly/emetrp/v89y2021i1p133-161.html
R04. Künzel, S. R.; Sekhon, J. S.; Bickel, P. J.; Yu, B.. Metalearners for estimating heterogeneous treatment effects using machine learning[J/CP/D]. PNAS 116(10):4156–4165, 2019. DOI: 10.1073/pnas.1804597116. 来源：https://pubmed.ncbi.nlm.nih.gov/30770453/
R05. Wager, S.; Athey, S.. Estimation and Inference of Heterogeneous Treatment Effects using Random Forests[J/CP/D]. Journal of the American Statistical Association 113(523):1228–1242, 2018. DOI: 10.1080/01621459.2017.1319839. 来源：https://doi.org/10.1080/01621459.2017.1319839
R06. Athey, S.; Imbens, G.. Recursive partitioning for heterogeneous causal effects[J/CP/D]. PNAS 113(27):7353–7360, 2016. DOI: 10.1073/pnas.1510489113. 来源：https://pubmed.ncbi.nlm.nih.gov/27382149/
R07. Dudík, M.; Langford, J.; Li, L.. Doubly Robust Policy Evaluation and Learning[J/CP/D]. Proceedings of ICML 2011:1097–1104, 2011. 来源：https://mlanthology.org/icml/2011/dudik2011icml-doubly/
R08. Gutierrez, P.; Gérardy, J.-Y.. Causal Inference and Uplift Modelling: A Review of the Literature[J/CP/D]. Proceedings of Machine Learning Research 67:1–13, 2017. 来源：https://proceedings.mlr.press/v67/gutierrez17a.html
R09. Rzepakowski, P.; Jaroszewicz, S.. Decision trees for uplift modeling with single and multiple treatments[J/CP/D]. Knowledge and Information Systems 32:303–327, 2012. DOI: 10.1007/s10115-011-0434-0. 来源：https://link.springer.com/article/10.1007/s10115-011-0434-0
R10. Blake, T.; Nosko, C.; Tadelis, S.. Consumer Heterogeneity and Paid Search Effectiveness: A Large-Scale Field Experiment[J/CP/D]. Econometrica 83(1):155–174, 2015. DOI: 10.3982/ECTA12423. 来源：https://doi.org/10.3982/ECTA12423
R11. Ascarza, E.. Retention Futility: Targeting High-Risk Customers Might Be Ineffective[J/CP/D]. Journal of Marketing Research 55(1):80–98, 2018. DOI: 10.1509/jmr.16.0163. 来源：https://journals.sagepub.com/doi/10.1509/jmr.16.0163
R12. Gordon, B. R.; Zettelmeyer, F.; Bhargava, N.; Chapsky, D.. A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook[J/CP/D]. Marketing Science 38(2):193–225, 2019. DOI: 10.1287/mksc.2018.1135. 来源：https://doi.org/10.1287/mksc.2018.1135
R13. Langen, H.; Huber, M.. How causal machine learning can leverage marketing strategies: Assessing and improving the performance of a coupon campaign[J/CP/D]. PLOS ONE 18(1):e0278937, 2023. DOI: 10.1371/journal.pone.0278937. 来源：https://pmc.ncbi.nlm.nih.gov/articles/PMC9833560/
R14. Gubela, R. M.; Lessmann, S.; Jaroszewicz, S.. Response transformation and profit decomposition for revenue uplift modeling[J/CP/D]. European Journal of Operational Research 283(2):647–661, 2020. DOI: 10.1016/j.ejor.2019.11.030. 来源：https://www.htw-berlin.de/forschung/online-forschungskatalog/publikationen/publikation?eid=17061
R15. Ai, M.; Li, B.; Gong, H.; et al.. LBCF: A Large-Scale Budget-Constrained Causal Forest Algorithm[J/CP/D]. Proceedings of the ACM Web Conference 2022:2310–2319, 2022. DOI: 10.1145/3485447.3512103. 来源：https://dblp.org/rec/conf/www/AiLGYXZZJ22.html
R16. Sun, Z.; Yang, H.; Liu, D.; et al.. End-to-End Cost-Effective Incentive Recommendation under Budget Constraint with Uplift Modeling[J/CP/D]. RecSys 2024:560–569, 2024. DOI: 10.1145/3640457.3688147. 来源：https://doi.org/10.1145/3640457.3688147
R17. Albert, J.; Goldenberg, D.. E-Commerce Promotions Personalization via Online Multiple-Choice Knapsack with Uplift Modeling[J/CP/D]. CIKM 2022:2863–2872, 2022. DOI: 10.1145/3511808.3557100. 来源：https://cris.bgu.ac.il/en/publications/e-commerce-promotions-personalization-via-online-multiple-choice-/
R18. Gubela, R. M.; Lessmann, S.; Stöcker, B.. Multiple Treatment Modeling for Target Marketing Campaigns: A Large-Scale Benchmark Study[J/CP/D]. Information Systems Frontiers 26(3):875–898, 2024. DOI: 10.1007/s10796-022-10283-4. 来源：https://ideas.repec.org/a/spr/infosf/v26y2024i3d10.1007_s10796-022-10283-4.html
R19. 郭峰；陶旭辉. 机器学习与社会科学中的因果关系：一个文献综述[J/CP/D]. 经济学（季刊）23(1):1–17, 2023. DOI: 10.13821/j.cnki.ceq.2023.01.01. 来源：https://nsd.pku.edu.cn/xzyj/cbw/jjxjk/qkml/528122.htm
R20. 陶旭辉；郭峰. 异质性政策效应评估与机器学习方法：研究进展与未来方向[J/CP/D]. 管理世界 2023(11):216–235, 2023. DOI: 10.19744/j.cnki.11-1235/f.2023.0127. 来源：https://ir.pku.edu.cn/handle/20.500.11897/699952
R21. 钱浩祺；龚嫣然；吴力波. 更精确的因果效应识别：基于机器学习的视角[J/CP/D]. 计量经济学报 1(4):867–891, 2021. DOI: 10.12012/CJoE2021-0027. 来源：https://cjoe.cjoe.ac.cn/CN/Y2021/V1/I4
R22. 胡尊国；熊云晖；邓理婕；彭新宇. 区域协调发展政策效果的再评估——来自因果森林算法的异质性处理效应分析[J/CP/D]. 经济学报 9(2):201–235, 2022. DOI: 10.16513/j.cnki.cje.2022.02.005. 来源：https://tsjj.cbpt.cnki.net/portal/journal/portal/client/paper/fa8f10b8b46e89d5412b39d6cb2f1d7f
R23. 周天麒. 基于增益模型的精细化营销活动效果研究[J/CP/D]. 清华大学应用统计硕士学位论文，55页, 2022. 来源：https://newetds.lib.tsinghua.edu.cn/qh/paper/summary?dbCode=ETDQH&sysId=276335
R24. Ellickson, P. B.; Kar, W.; Reeder, J. C.. Estimating Marketing Component Effects: Double Machine Learning from Targeted Digital Promotions[J/CP/D]. Marketing Science 42(4):704–728, 2023. DOI: 10.1287/mksc.2022.1401. 来源：https://doi.org/10.1287/mksc.2022.1401

## 九、数据源（不计入24篇核心研究文献）

- X5原始竞赛说明：https://ods.ai/competitions/x5-retailhero-uplift-modeling （短信成本、原竞赛按预测效果选取前30%客户）
- X5原始数据页：https://ods.ai/competitions/x5-retailhero-uplift-modeling/data （purchases历史在沟通之前；treatment_flg是否接到营销；target之后是否购买；**未在此页证明严格随机化实施日志**）
- scikit-uplift数据说明：https://www.uplift-modeling.com/en/v0.4.1/api/datasets/fetch_x5.html （表结构与行数，非严格随机化实施证据）
- 内部预实验结果：`projects/thesis-opening-pilot/x5/预实验结果报告.md` （20%配额、四策略与AIPW/IPW统计；不是正式论文外部引用来源）