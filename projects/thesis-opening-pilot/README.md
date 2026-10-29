# 毕业论文｜X5 RetailHero 预实验（私有）

**2026-10-29：真实数据预实验已完成，建议保留研究方向并继续准备开题。** 正式题目尚未确定；本轮按用户批准的近似随机分配工作假设解释结果。

先读 [预实验结果报告](x5/预实验结果报告.md)。20% 触达时，增量策略相对历史消费优先，估计每万名候选客户多 90.6 名购买者，95% 区间 [59.0, 122.1]。这是历史数据离线评价，不是已经执行短信营销的业务结果。

## 主要入口

1. [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md)：研究问题、当前假设和边界。
2. [DECISIONS.md](DECISIONS.md)：D-008 授权启动四策略预实验；旧决策保留供追溯。
3. [CURRENT_STATUS.md](CURRENT_STATUS.md)：真实进度、验证与限制。
4. [固定预实验方案](x5/PILOT_PROTOCOL.md)：首次模型运行前确定的比较、指标、参数与评价方法。
5. [结果汇总与图](x5/pilot_results_20261029/)；[复现步骤](x5/REPRODUCE.md)；[代码](x5/scripts/run_policy_pilot.py)。
6. [基础数据审计](x5/DATA_AUDIT.md)、[官方与历史交易补证](x5/EVIDENCE_FOLLOWUP.md)：历史证据，原先的停止条件已由 D-008 更新，但未核实事实仍保留。
7. [GitHub Issue #11](https://github.com/xuejh9-png/my-ai-context/issues/11) 和 [handoffs/](handoffs/)：任务与交接。

四策略为随机、无短信购买概率、历史消费、预测增量；四个触达比例均完成独立测试集评价。七项单测、独立公式复算、全量确定性重跑及独立 Agent 只读审查通过；CI 未配置。原始数据和客户级预测均在仓库外缓存，未上传 GitHub。

旧 Hillstrom 执行材料、原目录未提交报告/结果和本地数据已按用户要求删除；已提交历史和必要交接日志保留，不再作为当前研究流程。
