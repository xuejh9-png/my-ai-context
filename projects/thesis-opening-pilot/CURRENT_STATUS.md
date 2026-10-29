# 当前进度（2026-10-29）

## VERIFED / 已核验
- 已确认本存储位置属于 GitHub 私有仓库 `xuejh9-png/my-ai-context`，本项目使用独立目录 `projects/thesis-opening-pilot/`。
- 已整理研究方案、三臂 AIPW 预实验源代码、依赖及仅基于交接的汇总统计/理论功效核算 JSON。
- 当前执行环境针对 `hillstrom_pilot.py` 执行了 `python -m py_compile` 和 `python hillstrom_pilot.py --help`，均成功。
- 研究包不含真实 Hillstrom 原始 CSV，不含个人/企业敏感数据。

## REPORTED_UNVERIFIED / 仅有先前报告
- 方案称曾在合成数据上运行程序；此次未独立复现该合成数据测试。
- 先前 70/30 分割、五次敏感性检查以及先前 ATE 估计均属交接材料报告，不作为新实证证据。

## BLOCKED / 未完成
- 未从原始发布页成功下载完整 Hillstrom CSV，故未运行真实微观数据估计。
- 未完成三臂随机化平衡检验、完整样本 ATE、异质性检验、样本外策略差值及置信区间。
- 未做完整系统文献综述，也没有导师对正式开题的确认。
- 尚未配置 CI；不得宣称模型或论文成果已完成验证。

## 下一步
1. 从可信来源获得完整 Hillstrom CSV，保存 SHA-256、记录分组及字段定义。
2. 运行 `pip install -r requirements.txt`（在 `pilot/` 目录），`python hillstrom_pilot.py --csv hillstrom.csv --out pilot_results`。
3. 核查 `pilot_results/summary.json` 和政策比较结果，优先检查 q=20%、访问指标、因果 GBM 与简单规则的配对差值。
4. 如结论不足以支持购买增量，收窄题目或调整数据与研究问题，并明确不能推论利润最大化。
