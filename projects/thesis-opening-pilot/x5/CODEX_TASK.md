# Codex 执行任务：X5 RetailHero 原始数据审计与因果识别可行性

> 历史任务说明：本文件记录初始“只做审计”阶段。后续数据审计已经完成；负责人 2026-10-29 最新授权以近似随机为工作假设启动预实验，D-008 覆盖下文原有的暂不建模执行限制。当前入口为 [PILOT_PROTOCOL.md](PILOT_PROTOCOL.md) 和 [预实验结果报告](预实验结果报告.md)。原始核查记录保留，不伪称随机化实施细节已获证明。

> 负责人要求：从头审查，不能为了机器学习而做机器学习。**当前只完成数据及识别条件审查，不得擅自推进策略建模或正式开题。**
> 任务状态：ASSIGNED_IN_GITHUB_ISSUE_PENDING_AGENT_START。这个 Markdown / GitHub Issue 本身不代表 Codex 已启动。

## 先读
1. 仓库根目录 `AGENTS.md`、`SYNC_PROTOCOL.md`。
2. `projects/thesis-opening-pilot/README.md`、`PROJECT_CONTEXT.md`、`DECISIONS.md`、`CURRENT_STATUS.md`。
3. `projects/thesis-opening-pilot/x5/2026-10-29-source-audit.md`；该报告为**公开信息审查**，不是真实原始数据复现。
4. 固定当前 Git commit SHA，检查远端最新 HEAD、本地 git status 和相关 Issue/PR；避免覆盖其他 Agent 修改。

## 研究目标
评估 X5 RetailHero 数据能否在经济学本科毕业论文里支持“在固定营销触达比例下，选择哪些客户可以提高真实购买增量”的实证研究。
最优先：对照/处理分配机制是否足以识别因果效应；其次是数据时点、可获取性、质量和政策评价可行性。
**不要默认为随机试验；不要把相关性当因果；不要把购买率当销售额或利润。**

## 数据与来源
- 原竞赛：https://ods.ai/competitions/x5-retailhero-uplift-modeling
- 数据页：https://ods.ai/competitions/x5-retailhero-uplift-modeling/data
- scikit-uplift 字典：https://www.uplift-modeling.com/en/latest/api/datasets/fetch_x5.html
- 第三方镜像：https://huggingface.co/datasets/pytorch-lifestream/retailhero-uplift/tree/main/data
- 初步需求：`uplift_train.csv(.gz)`（client_id, treatment_flg, target）、`clients.csv(.gz)`；如可行，再获取 `purchases.csv(.gz)` 历史交易明细。
- 任何镜像必须标注**第三方**，记录真实下载 URL、日期、字节数、SHA256；能从官方交叉核验则交叉核验。禁止把未下载的数据写成已审计。

## 执行步骤
### 1. 数据可获取性与完整性
下载上述基础文件并记录 hash、字段、行数、主键唯一性、目标缺失、组别分布、重复 ID、数据类型、合并率，保存机器可读结果。大文件不要直接提交到 GitHub；检查许可证/使用条款。
失败时如实留下命令、网络报错、可复现的重试方案，不要补造样本。

### 2. 因果识别的关键核查（优先最高）
- 从官方**原始说明**查清 treatment_flg 是随机分配、实际送达还是用户自主选择；抽样与实验时间窗/目标定义；找不到就写 `UNVERIFIED`。
- 进行营销前年龄、性别、历史行为等协变量平衡检测：SMD（标准化均值差）、缺失率、分布与分组选择可预测性；**平衡不构成随机性的充分证明**。
- 识别任何潜在选择偏差、干预污染、非遵从及处理后变量使用风险。若没有随机化证据，不得在报告中直接断言无条件 ATE 是因果效应。

### 3. 时间泄漏与结果审计
- 检查 `first_issue_date`/`first_redeem_date` 是否可在短信发送**之前**获得；若实验统一日期未知，列为阻断项。
- 如果加载历史交易，仅严格使用干预前交易计算 RFM（最近、频率、消费金额等）特征，记录窗口定义与数据泄漏风险。
- 结果 `target` 是营销后的二元购买；绝不解释成下单笔数、营销后消费金额、利润或 ROI。

### 4. 基础统计与可复现性
- 在识别假设可支持时，给出分组购买率、率差、标准误与 95% CI；否则仅作为描述性组间差并在标题显著标识。
- 报告实际运行命令、运行环境、代码版本 SHA、测试结果、数据 SHA256、随机种子、样本限制，确保可独立复核。
- 预设 STOP/GO：GO 需说明数据能合法获取、处理前特征可信、干预/结果定义清晰、随机化有充分佐证；否则 CONDITIONAL/BLOCKED，给出换数据或降级研究问题建议。

## 交付文件
在 `projects/thesis-opening-pilot/x5/` 下：
- `DATA_AUDIT.md`：事实/来源/未证实断言/缺陷与最终 GO-CONDITIONAL-NO-GO。
- `REPRODUCE.md`：最少步骤 + 运行命令和结果环境。
- `scripts/`：可复现数据读取、schema & QA、平衡检验脚本（以简洁可维护为主，避免不必要框架）。
- `results/`：体积小、非敏感的审计汇总 JSON/CSV。不得提交原始大文件。
- 在新 `handoffs/` Markdown 记录已验证的代码 SHA、真实命令输出、遗留风险、下一步及可回滚提交。
- 以 Pull Request 交付，标明哪些结论来自原始数据、哪些仅来自来源文档，供负责人审查。

## 本阶段禁止事项
- 不跑复杂 Uplift / Causal Forest 模型，不跑策略优越性排行榜；在识别门槛没通过前无意义。
- 不伪造随机化方案、官方证明、实验时点、数据下载成功或统计显著性。
- 不把先前 Hillstrom 预实验代码重新引回仓库；它已按用户指示从当前工作树清理。
- 不改 `projects/yipex/`、`projects/investment-os/` 或其他无关项目。
