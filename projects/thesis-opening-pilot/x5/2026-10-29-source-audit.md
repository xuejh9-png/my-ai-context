# X5 RetailHero 数据可行性第一轮审查（2026-10-29）

**状态：CONDITIONAL / 有条件保留。** 这是一份公开材料审查，不是原始微观数据复现报告。

## 目标
决定 X5 RetailHero 能否作为本科经济学论文“有限营销资源下的因果增量触达策略比较”的主数据。优先验证识别条件，不先训练模型。

## 已核实事实
- 原始竞赛举办于 2019-12 至 2020-02，主办方 X5 零售，目标是促销短信增量购买概率；官方在比赛中按增量排序选出前 30% 客户评价（与我们拟做的排序任务高度重叠）。
- `uplift_train.csv` 共 200,039 记录，字段 `client_id, treatment_flg, target`；`target` 代表营销后有无购买，而非销售额与利润。
- `clients.csv` 共有 400,162 条客户基本信息，字段包括 `age, gender, first_issue_date, first_redeem_date` 等。
- `purchases.csv` 共 45,786,568 条**营销前历史交易明细**，包括 `purchase_sum, transaction_datetime, store_id, product_id, product_quantity` 等。历史消费可用于排序，但不能当成营销后的销售额。
- 公开教程报告营销组购买率约 63.7%，对照组约 60.4%，差约 3.3 个百分点。该值是**第三方分析报告**，本轮未从原始文件重新计算，不能写为本研究实证结果。
- 官方材料写明 `treatment_flg` 是否发送营销信息，但**未明确给出随机化执行协议、抽样规则、宣传短信的送达/分配区别和实验窗口**。第三方教程称随机实验，仍需一手证据或审慎限定。
- 一个已发表教程报告全部客户 `age` 在常见合理范围外约 0.37%，`first_redeem_date` 缺失约 8.86%；需在原始数据上复核异常及时间信息。
- Hugging Face 有第三方镜像（总约 623MB），`uplift_train.csv.gz` 约 1.18MB，`clients.csv.gz` 约 7.63MB，完整历史明细较大（约 609MB）；本轮执行环境访问文件下载失败，故尚未完成原始数据审计；不能宣称下载成功。

## 关键风险与处理
1. **随机性：阻断项**。分组接近 50/50 不证明随机化。获得原始数据后做基线平衡与选择模型检查，但平衡也不能单独证明分配机制。若无可信来源说明，需要将因果解释降级为条件识别，并考虑换用随机化更明确的数据。
2. **时点信息：阻断项**。`first_issue_date`/`first_redeem_date` 可能来自较早或持续更新的客户档案，必须确认相对于短信发送时间是否属于可用的处理前信息，避免信息泄漏。历史购买需要按严格实验时间分界聚合。
3. **结果定义：限制项**。后续 outcome 只有二元购买，不能得出后续消费金额、利润、ROI 的因果结论；触达比例假定单次成本相同。
4. **研究重复：限制项**。竞赛本身已经用前 30% 增量排序评价算法；论文不能宣称提出这套思路。应将研究定位在简单规则和复杂估计的样本外增量价值、稳定性与经济解释。
5. **镜像来源：待核实**。公开镜像并非官方直接下载；应记录文件 SHA256 并尽可能交叉核对字段/行数/分组比例，避免替代数据混淆。

## 下一步实验顺序（门槛）
1. 下载并校验 `uplift_train.csv.gz`、`clients.csv.gz`。检查长度、唯一 ID、标签缺失、合并率、非法年龄、日期缺失与范围，保存文件指纹。
2. 检查随机分组：处理/对照组的年龄、性别、历史行为与日期分布的标准化均值差、联合显著性和重叠度，查证官方分配机制。
3. 仅在识别假设充分时估计购买平均处理效应（ATE）、标准误和置信区间。
4. 再下载交易明细并做严格的处理前历史特征聚合；最后才开始样本外规则比较。

## 本轮执行记录
- 已查看官方竞赛数据与说明、scikit-uplift 数据字典、Hugging Face 数据目录、Juan Orduz 的复现笔记、Tom Beer 的复现教程。
- 已尝试下载 Hugging Face 的 `uplift_train.csv.gz`，自动下载未成功；**没有拿到真实 CSV，不进行任何虚构微观估计**。
- 已使用公开论文汇总计数（对照 100,058 人/60,363 人购买；处理 99,981 人/63,639 人购买）进行独立公式核算：差值约 3.323 个百分点；常规独立二项比例差标准误约 0.217 个百分点，粗略 95% CI 2.898–3.748 个百分点。**只有在样本及随机识别条件成立时，才可解释为平均因果效应；这里只是数学复核，不是原始数据复现。**

## 来源
- 官方竞赛介绍：https://ods.ai/competitions/x5-retailhero-uplift-modeling
- 官方数据字典：https://ods.ai/competitions/x5-retailhero-uplift-modeling/data
- scikit-uplift：https://www.uplift-modeling.com/en/latest/api/datasets/fetch_x5.html
- Hugging Face 第三方镜像：https://huggingface.co/datasets/pytorch-lifestream/retailhero-uplift/tree/main/data
- 实证复现： https://juanitorduz.github.io/uplift/
- 另一实证复现：https://tom-beer.github.io/blog/uplift-part1/
- 汇总计数参考（学位论文，待原始复现）：https://tdr.lib.ntu.edu.tw/jspui/bitstream/123456789/79248/1/U0001-1601202215552400.pdf