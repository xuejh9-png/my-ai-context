# X5 四策略预实验交接（2026-10-29）

- 状态：VERIFIED（计算与验证）/ 识别有明确工作假设；MEDIUM / REVIEWED；NOT_DEPLOYED。
- Context revision pinned：`fe1e21283681dcf66dadbeded589a6610f7623be`。本 worktree 从 origin/codex/x5-data-audit 建立，git pull --ff-only origin codex/x5-data-audit 实际返回 Already up to date。
- 仓库：xuejh9-png/my-ai-context，gh repo view 实测 isPrivate=true。分支 codex/x5-policy-pilot；[草稿 PR #13](https://github.com/xuejh9-png/my-ai-context/pull/13)，叠加在审计 [PR #12](https://github.com/xuejh9-png/my-ai-context/pull/12) 分支之上，关联 [Issue #11](https://github.com/xuejh9-png/my-ai-context/issues/11)。未合并或改写审计分支。
- 修改前源码：fe1e21283681dcf66dadbeded589a6610f7623be；主脚本与方案首次运行提交：`4d9cc54f2c22d9df035d2102cf303c71904c3b9a`。
- 正式被测源码：`c03dd0fa8646c5376b7c42ceee4050ea59640681`。该版本完整重跑并执行独立 verifier；主模型、测试、方案与首次运行字节未变。
- 结果与文档提交：`5ed87aea32d5afb339e47cf1b06e483b22481ada`，已推送并以 git ls-remote 验证相等。该提交唯一代码变动是绘图 SVG 去行尾空格，实际重新绘图和 XML 解析通过；没有改模型、数据或测试。
- 本文件是后续追加交接，不覆盖任何其他日志；最终交接提交号以 Git 历史为准。

## 用户授权与实际范围

本轮“开始预实验吧”及其四策略方案授权采用近似随机分配工作假设推进，不再停留在完整随机化实施协议检索。D-008 追加记录，未删除旧决策或把假设写成已验证实施事实。正式题目未定。

只在 projects/thesis-opening-pilot/ 写入预实验代码、固定方案、汇总、图与报告，更新同项目导航/状态/决策。使用现有数据和实验依赖；模型仅采用一对固定参数浅层分类器，没有新增研究算法或业务设施。绘图的 matplotlib 只临时装在 /tmp/x5-pilot-plot-runtime，未改实验依赖锁。

## 废弃 Hillstrom 文件已按后续明确指令清理

原主目录首次 git pull --ff-only 因三个未提交文档冲突而失败，当时为 STALE，未声称同步。原审计 worktree 属于另一任务，未附加或改写；本轮另建隔离 worktree。

用户随后明确要求删除废弃的未提交结果。执行：撤销原目录 CURRENT_STATUS.md、README.md、pilot/README_预实验方案.md 中未提交的旧 Hillstrom 改动；删除 pilot/requirements.lock.txt、pilot/results_real_20261029/、pilot/verify_real_pilot.py、预实验结果报告.md、pilot/data/、pilot/__pycache__/。然后原 main 从 59ba35828a9db2ee2ce910299edc614d0f3a285a 快进到 39ff70f（远端已批准删除 tracked pilot 文件），git status 显示干净，pilot 目录及旧结果报告均不存在。保留 .venv 作为现有 X5 依赖环境、保留已提交历史；没有 reset --hard 或强推。

## 结果

真实标签 200,039 人，训练/测试 100,019/100,020。四策略 × 四配额 × 三个固定划分：48 行策略值、72 行配对比较。主 20% 配额：增量策略 114.9、历史消费 24.4 名估计新增购买者/万名候选客户；差值 90.6，95% 区间 [59.0,122.1]，p=1.854e-8，24 项 Holm 校正 p=3.523e-7。两次额外划分差值 102.9、98.5，区间均正，不能当独立实验合并。

IPW 主比较 +79.4 人，区间 [16.6,142.2]；购买概率基线明确为无短信 μ0，不概括所有响应模型。50% 配额下相对随机策略 Holm p=0.0811，报告没有宣称全部比较显著。

## 实际命令和真实输出

Python 统一为 `/Users/c0437/Documents/ChatGPT/毕业论文/.venv/bin/python`，工作目录为本 worktree。完整可复制命令见 x5/REPRODUCE.md。

```sh
python projects/thesis-opening-pilot/x5/scripts/run_policy_pilot.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --history /Users/c0437/Library/Caches/thesis-x5-audit/history-main/candidate_history_profiles.csv.gz --cache-dir /Users/c0437/Library/Caches/thesis-x5-audit/policy-pilot-20261029 --out-dir projects/thesis-opening-pilot/x5/pilot_results_20261029
python -m unittest discover -s projects/thesis-opening-pilot/x5/scripts -p 'test_policy_pilot.py' -v
python projects/thesis-opening-pilot/x5/scripts/verify_policy_pilot.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --cache-dir /Users/c0437/Library/Caches/thesis-x5-audit/policy-pilot-20261029 --out-dir projects/thesis-opening-pilot/x5/pilot_results_20261029
```

完整重跑同一主脚本，输出改至 /tmp/x5-policy-pilot-repeat，缓存改至 /tmp/x5-policy-pilot-repeat-cache；随后六份 CSV bytes equality、summary JSON equality（除 source_commit）及所有 scores 数组 np.array_equal 通过。正式 summary/run.log 使用 c03dd0f 重跑结果，个体缓存与首次精确相同。

```text
fitting/evaluating seed=20261029
fitting/evaluating seed=20261030
fitting/evaluating seed=20261031
PRIMARY {"seed": 20261029, "quota": 0.2, "left": "uplift", "right": "history_spend", "estimate": 0.009056199069719901, "se": 0.0016099672325300095, "ci_low": 0.0059006632939610825, "ci_high": 0.01221173484547872, "pvalue": 1.8541896033341448e-08, "share_different": 0.3774045190961808, "pvalue_holm_24": 3.522960246334875e-07}
PASS full X5 pilot: 200039 clients, three fixed splits, 4 policies x 4 quotas per split
Ran 7 tests in 0.012s
OK
PASS independent potential-outcome recomputation: 48 policy rows, 72 paired contrasts, all quotas and Holm corrections
PRIMARY_IPW {"estimate": 0.007938412317536492, "se": 0.003202712744908708, "ci_low": 0.001661095337515425, "ci_high": 0.01421572929755756, "pvalue": 0.013187967912191139}
PASS deterministic full rerun, all three splits, all individual arrays and six aggregate CSVs
PASS regenerated PNG/SVG and SVG XML validation
PASS report/navigation links, pinned source commit, aggregate CSV headers
```

以上进程均退出 0。图已实际打开检查，无标签重叠或错误单位；Git diff --check 最终通过。原始日志和机器可读核验文件位于 x5/pilot_results_20261029/。

新增单测首次失败 ID 为 test_randomized_complete_potential_outcomes：测试输入十进制计算残留约 1e-16；改为具有相同检验目的、IEEE 可精确表达的二进制分数后保持原严格断言，通过；未跳过、删测或放宽断言。最终失败集合为空，没有既有红基线。自动生成 SVG 原有行尾空格导致一次 diff --check 失败，已在绘图导出时规范化并实际重跑；未跳过检查。

## 独立审查

按 AGENTS.md MEDIUM 改动的交叉检查要求使用一名只读验证 Agent。审查 4d9cc54，并核对主脚本/测试/方案至 c03dd0f 未变；独立运行七项单测。另以 Python 标准输入临时程序、Python sorted、分开的处理/对照潜在结果评分和 math.fsum 重新核对原始标签、所有分区、48 行策略及 72 行配对差；实际输出：

```text
PASS independent reviewer: source labels, all train/test partitions, 48 policy values/SE/quotas, 72 paired contrasts/SE
reviewed result rows 120
```

退出 0，均值和 SE 差异小于 1e-14。没有达到报告阈值的实现问题。其最初临时核验因多次解压 NPZ 太慢而主动中断；一次载入数组后同一检查通过，未改源码/测试/断言。不是独立数据收集、重训或全历史重算；CI 未配置，CI NOT VERIFIED。

## 遗留、下一步与回滚

- 未验证：随机化实施协议、短信日和标签窗口、客户档案快照、未知聚类/外溢/非遵从、跨时期效度、原始数据再分发许可。采用已声明工作假设继续研究，不伪称这些已解决。
- 待负责人/导师决定：正式论文题目与研究范围；当前支持研究可行性，不代表开题批准。
- 已知实现缺陷：本轮未发现报告阈值问题。区间以训练后策略及样本配额阈值为条件，不含重训练和总体阈值不确定性；二元购买不等于收入/利润。
- 下一步：人工阅读结果报告，用于导师沟通；不预设增加算法或反复检索同一资料。
- 回滚：本轮草稿未合并，关闭 PR #13 即不进入审计/main；如后续已合并，在获授权后按提交逆序普通 git revert，保留历史。禁止强推。用户明确删除的未提交 Hillstrom 结果没有新的备份副本，已提交历史仍可追溯。
- 个人数据/预测在仓库外缓存；/tmp 重跑/绘图环境属于可删除的临时验证产物。唯一正式源码和汇总在本 PR 分支；本 worktree 保留用于后续接手，不制造另一正式项目。
