# Hillstrom 营销资源配置研究：可复现预实验（2026-10-29）

## 研究方向判断
**结论：有条件保留。** 数据足以估计整体邮件营销效果、访问行为异质性；不宜事先承诺能检出低概率购买行为上复杂策略的显著优势。创新性主要来自对**决策价值与统计不确定性的比较**，不是“提出 Uplift 算法”。

## 数据来源与可核验事实
- Kevin Hillstrom (2008), MineThatData E-Mail Analytics And Data Mining Challenge: https://blog.minethatdata.com/2008/03/minethatdata-e-mail-analytics-and-data.html
- TensorFlow Datasets 官方目录：https://www.tensorflow.org/datasets/catalog/hillstrom
- 原始 CSV 发布者地址（可能不可用）：http://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv
- GitHub 数据镜像：https://github.com/AdityaDabrase/ab-testing-email-marketing/blob/main/data/raw/hillstrom.csv 。镜像为第三方仓库，不能视为原作者背书；脚本会记录实际 CSV 的 SHA-256。
- 三个实验组，每组约 21,300 人；营销后两周观察 `visit`、`conversion`、`spend`；仅过去一年购买过商品的用户。
- 该挑战在 2008 年已明确提出只能触达 10,000 人时如何选择以及两种创意应分别发给谁。故“预算下选谁”不能单列为创新点。
- 一个公开代码复现项目 https://github.com/ccf225/hillstrom-experiment 报告：对访问率而言，简单“曾购买该品类”规则与复杂增量模型接近。它不是同行评审研究、也不是本项目独立复现成果，只用作待检验的竞争性解释。

## 已在本次交接中执行、可以复算的统计功效核算
下列 ATE 利用交接材料**四舍五入后的分组均值和样本量**计算；并非重新读取 CSV 的完整实证统计。

| 指标 | 邮件组合并 | 对照 | 差值（百分点） | 近似95%置信区间（百分点） |
|---|---:|---:|---:|---|
| 访问率 | 16.70% | 10.62% | +6.080 | [5.536, 6.624] |
| 购买率 | 1.068% | 0.573% | +0.495 | [0.354, 0.636] |

这里的合并处理定义为：两种邮件创意在原实验中的随机混合，不等于“对每个人发送最优的某一种邮件”。由于来源均值保留两三位小数，区间是近似值。购买数量以公开数据字典约 578 位购买客户为参考。

假定有 30% 独立测试样本、触达比例 q=20%、平均购买概率 0.903%、每名用户随机进入邮件组合处理的概率 2/3，则在不使用高精度协变量调整、基准结果概率近似同质的粗略设计下：
- 预计测试集 19,200 人，其中所选 20% 对应约 3,840 人，仅约 35 位购买者（均为期望计数）。
- 对“相对于所有人不发邮件，该策略每个候选用户平均创造的增量购买”的单策略价值，近似标准误为 **0.065 个百分点**，95% 区间半宽约 **0.127 个百分点**。
- 双侧 α=5%、功效 80% 的理论最小可检出效应约 **0.181 个百分点**。
- 这**不是**“复杂策略与传统策略两两差值”的标准误：两种策略差异还依赖其实际选中客户的重叠比例以及结果模型残差；必须使用逐人配对影响函数求出置信区间。也不含模型估计误差或多重比较惩罚。

## 如何运行真实微观数据预实验
在联网的 Python 环境：

```bash
pip install -r requirements.txt
python hillstrom_pilot.py --download --out pilot_results
```

如果下载失败，将原始/镜像 Hillstrom CSV 下载为 `hillstrom.csv` 并与脚本放在同一目录：

```bash
python hillstrom_pilot.py --csv hillstrom.csv --out pilot_results
```

预实验所有产物为：

- `summary.json`：原始 CSV 的 SHA-256、三个实验组人数、样本大小、随机化检验及关键比较
- `randomization_balance.csv`：随机化前协变量标准化均值差（SMD）
- `average_effects.csv`：三组两两对照的平均因果效应及不确定性
- `subgroup_effects.csv`：既往购买品类下的分组效应与置信区间
- `policy_values.csv`：配额 10% / 20% / 30% / 50% 的样本外三臂 AIPW 策略价值
- `paired_policy_contrasts.csv`：复杂因果策略与随机、传统预测、历史消费、简单规则的同一样本配对差值与置信区间

脚本已经在**单独生成的合成数据**上完成运行测试（仅证明程序可执行，绝对不能把合成测试输出写作真实 Hillstrom 结果）。当前执行环境未能下载完整原始 CSV，因此仍未完成真实微观数据模型复现。正式论文结果必须以上述脚本实际读取的真实数据输出为准。

## 研究假设与识别
- 观测处理 A∈{0,1,2} = 不发邮件／男性商品邮件／女性商品邮件。已知实验随机化概率 e_a=1/3。
- 对某个处理分配规则 π(X)，定义政策价值：V(π) = E[Y(π(X))]。
- 在配额 q 下，要求恰好 q 比例用户收到某一种邮件，其余不发邮件；若修改为“最多 q”，应改变策略定义，不可混用。
- 增量价值 Δ(π) = V(π) − V(全不发)。
- 给定独立测试样本中的历史特征和在训练集上估计的结果回归 μ_a(X)，三处理组离线评价可使用：

  φ_i(π) = μ̂_{π(X_i)}(X_i) + 1{A_i=π(X_i)}/(1/3) · [Y_i − μ̂_{π(X_i)}(X_i)]。

  对所有测试客户取均值估计 V(π)，比较两规则时逐客户计算 φ_i(π1) − φ_i(π2)，再估计配对标准误。

注意：“已经针对所有人群随机实验”并不意味着可以观察每一位用户在两种策略下的实际购买结果。上述方法是基于随机分配与一致性/无干扰等假设的反事实估计，并不是简单重分组得到真实新增购买。

## 可审查的模型比较
1. 随机选 20%，随机发送一种邮件；另设“随机选 20%，发送训练集平均效果最好的邮件”。
2. 按过去一年的真实消费额降序选择；发送训练集平均效果最好的邮件。
3. 根据对照组训练得到的**未营销访问概率**或**未营销购买概率**排序（避免将营销后的访问当作基线特征）。
4. 只利用历史购买品类制作透明分层因果规则，同时决定是否发送以及哪种邮件。
5. 使用正则化逻辑回归三组 T-Learner；另用浅梯度提升模型，仅检验非线性是否提供增量价值。
6. 在主指标（访问）上选客，并报告购买及消费额的外部经济结果；另单独探索直接按购买增量排序能否实现可信的改善。不要事后根据结果最好的目标重新命名主指标。

本脚本用 50% 训练/50% 测试来增加**独立评估样本**，并固定随机种子、模型参数；它不是跨时间、跨商家的外部验证。后续补充 5 折样本外交叉拟合可利用全部样本提升评估效率，但必须报告各折策略定义及标准误计算方式。不能将不同随机划分当作独立新实验。

## 选题去留判定（研究设计建议，不是统计检验结果）
- 若随机化、ATE、至少一项事先设定的异质性证据可靠，并可给出经济学解释，即使机器学习不占优，仍可围绕“简单规则与复杂因果学习的决策价值”形成可接受的本科实证论文。
- 若仅访问率能得到稳定显著策略优势，题目须明确限定“访问行为”，不能由访问率提升推断增量购买或净利润提升。
- 若两种商业结果（购买、消费额）区间都很宽、策略无稳定差异，建议转向“低转化率下营销策略评估的精度与局限”，或更换高事件率、更丰富成本信息的数据集。
- 只有当新证据推翻“简单规则足够好”这一竞争性假设时，复杂模型的增量价值才成立。

## 关键文献
- Hillstrom (2008), 原始数据挑战，见上。
- Kitagawa & Tetenov (2018), *Who Should Be Treated?*, Econometrica. https://doi.org/10.3982/ECTA13288
- Athey & Wager (2021), *Policy Learning with Observational Data*, Econometrica. https://doi.org/10.3982/ECTA15732
- Athey, Tibshirani & Wager (2019), *Generalized Random Forests*, Annals of Statistics. https://doi.org/10.1214/18-AOS1709
- *Improving uplift model evaluation on randomized controlled trial data* (2024), European Journal of Operational Research. https://www.sciencedirect.com/science/article/pii/S037722172300721X
- *End-to-End Cost-Effective Incentive Recommendation under Budget Constraint* (2024), ACM RecSys. https://doi.org/10.1145/3640457.3688147