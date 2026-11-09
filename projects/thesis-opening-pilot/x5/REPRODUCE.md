# 复现 X5 基础表审计

在仓库根目录执行。Python 3.13.12；版本详见 results/audit.json。原始数据使用本机缓存，禁止提交至 Git。完整明细未审计。

```sh
python3 -m venv /tmp/x5-audit-venv
/tmp/x5-audit-venv/bin/pip install -r projects/thesis-opening-pilot/x5/requirements.lock.txt
mkdir -p /tmp/x5-raw
curl -fL --retry 2 --max-time 120 https://sklift.s3.eu-west-2.amazonaws.com/uplift_train.csv.gz -o /tmp/x5-raw/uplift_train.csv.gz
curl -fL --retry 2 --max-time 120 https://sklift.s3.eu-west-2.amazonaws.com/clients.csv.gz -o /tmp/x5-raw/clients.csv.gz
/tmp/x5-audit-venv/bin/python projects/thesis-opening-pilot/x5/scripts/audit_x5.py --raw-dir /tmp/x5-raw --out-dir /tmp/x5-results
/tmp/x5-audit-venv/bin/python projects/thesis-opening-pilot/x5/scripts/verify_audit.py --raw-dir /tmp/x5-raw --results /tmp/x5-results
```

下载不成功时停止；不要替换成合成数据。audit_x5.py 首先检查公开加载器 MD5，之后检查主键、schema、标签、合并，输出汇总。若本机另有 hf_clients.csv.gz / hf_uplift_train.csv.gz，脚本逐单元格比较完整解析表；本轮未取得这两份文件，该分支未实测，不代表已完成第二来源核验。

本轮真实使用的 Python：`/Users/c0437/Documents/ChatGPT/毕业论文/.venv/bin/python`；数据缓存：`/Users/c0437/Library/Caches/thesis-x5-audit`，均未新建或使用旧 Hillstrom 研究代码。实际执行命令对应上述两个脚本，--out-dir 为仓库内 x5/results，另在 /tmp/x5-audit-repeat 完整重跑。原始日志见 results/run.log 与 results/verification.log；版本/复验比较见 handoff。

- 第一次运行与独立 CSV 验证退出码均为 0。
- 完整重跑 JSON 除 generated_utc 外相等，两个 CSV 逐字节相等。
- 未配置本任务 CI，CI 为 NOT VERIFIED；未运行独立 Agent 审查。
- 没有测试 ID 失败基线可比；本轮断言失败集合为空。不能把数据识别 BLOCKED 当作测试失败已修复。
- 本轮环境已存在依赖；未实测“全新虚拟环境安装”，上方安装命令为复现步骤。

运行统计基于客户独立性；区间不包括未知抽样、聚类与混杂的不确定性。不得将描述性率差重命名为已识别的因果处理效应。

## 第二轮：官方来源与完整历史补证

使用同一依赖环境；新增脚本不需要新增依赖。大文件以及客户级候选历史档案都必须放在仓库外。

```sh
curl -fL --retry 2 --connect-timeout 20 --max-time 1800 https://sklift.s3.eu-west-2.amazonaws.com/purchases.csv.gz -o /tmp/x5-raw/purchases.csv.gz
/tmp/x5-audit-venv/bin/python projects/thesis-opening-pilot/x5/scripts/verify_official_archive.py --raw-dir /tmp/x5-raw --cache-dir /tmp/x5-official-members --out-dir /tmp/x5-evidence
/tmp/x5-audit-venv/bin/python projects/thesis-opening-pilot/x5/scripts/audit_purchases.py --raw-dir /tmp/x5-raw --cache-dir /tmp/x5-history --out-dir /tmp/x5-evidence
/tmp/x5-audit-venv/bin/python projects/thesis-opening-pilot/x5/scripts/verify_history_prefix.py --raw-dir /tmp/x5-raw --cache-dir /tmp/x5-history
```

本轮下载因单个大范围连接过慢，先取得的部分字节被保留，再使用公开 Range 请求补齐未下载区间，最终按原字节顺序组合后校验完整 MD5/SHA256。该过程不是抽样或拼接替代数据；最后完整压缩包大小 669,979,268 字节，完整 MD5 必须是 `48d2de13428e24e8b61d66fef02957a8`。上方单文件 curl 是等价的复现下载步骤，不宣称本轮实际用这一条命令完成了全文件下载。

交易审计按客户编号有序的输入流处理；每个分块保留末尾客户的全部行到下一块，防止跨块交易重复计数。脚本逐块验证顺序，不能用“假定已经排序”跳过检查。不排序的替代数据会停止，不能静默输出错误特征。

本轮实际数据缓存 `/Users/c0437/Library/Caches/thesis-x5-audit`，历史档案缓存子目录 `history-main`；原始压缩包、官方 CSV 成员、PDF、客户级派生档案不进入 Git。历史档案是待时点核验的计算候选，不是已批准的建模输入。复验的 history-repeat 与 /tmp 输出是本轮临时验证产物，可删除；正式审计汇总以 PR 中 x5/results 为准。

第二轮源码固定在 `71c1356162cf2f57ca07a55eee79e6c946a4869a` 后，以 `--chunksize 333333` 完整重跑，与第一轮默认 500000 分块的全部客户档案、计数和分布对比。独立标准库 CSV 复核仅覆盖前 1,100,000 行内完整结束的 9,755 名客户（1,099,934 行），不是第二份独立全量审计。此区分是有意保留的验证边界。

官方验证脚本读取公开 ZIP 中央目录，处理 ZIP64 大小，校验下载的小成员 CRC 与长度，再对客户/标签 CSV 做完整字节比较；历史表仅做 gzip 尾部与官方 ZIP 条目的 CRC/长度核对，不能据此声称完成官方历史 CSV 的加密哈希交叉校验。官方示例只读不执行。详见本轮 handoff 的真实命令、退出码和比对结果。


## 第三轮：四策略真实数据预实验（用户后续授权）

D-008 授权采用近似随机分配作为工作假设推进；前两轮审计的未核实事实没有变成已证明事实。先阅读 [固定方案](PILOT_PROTOCOL.md) 和 [结果报告](预实验结果报告.md)。正式被测源码为 c03dd0fa8646c5376b7c42ceee4050ea59640681，计算依赖继续使用现有 requirements.lock.txt，无新增实验依赖。

在仓库根目录，先按上方步骤准备三份原始压缩文件并生成 history-main/candidate_history_profiles.csv.gz；--cache-dir 必须位于仓库外，--history 使用上一步已审计的客户历史档案。

```sh
python projects/thesis-opening-pilot/x5/scripts/run_policy_pilot.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --history /Users/c0437/Library/Caches/thesis-x5-audit/history-main/candidate_history_profiles.csv.gz --cache-dir /Users/c0437/Library/Caches/thesis-x5-audit/policy-pilot-20261029 --out-dir projects/thesis-opening-pilot/x5/pilot_results_20261029
python -m unittest discover -s projects/thesis-opening-pilot/x5/scripts -p 'test_policy_pilot.py' -v
python projects/thesis-opening-pilot/x5/scripts/verify_policy_pilot.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --cache-dir /Users/c0437/Library/Caches/thesis-x5-audit/policy-pilot-20261029 --out-dir projects/thesis-opening-pilot/x5/pilot_results_20261029
```

本轮实际执行的 python 为 /Users/c0437/Documents/ChatGPT/毕业论文/.venv/bin/python。首次主脚本运行于 4d9cc54；在 c03dd0f 完整重跑至 /tmp/x5-policy-pilot-repeat 和 /tmp/x5-policy-pilot-repeat-cache，然后与首次结果比较。全部个体数组精确相等、六份 CSV 逐字节相等、summary JSON 仅 source_commit 不同；正式 summary 和 run.log 使用 c03dd0f 重跑产物。独立公式 verifier 也在 c03dd0f 上执行。首次重跑/校验通过后没有修改模型或测试。

结果文件：group_rates.csv、feature_balance.csv、policy_values.csv、paired_contrasts.csv、policy_overlap.csv、estimator_sensitivity.csv、summary.json、verification.json、reproducibility.json 及真实运行日志。scores_*.npz 含客户信息，只在外部缓存，不可上传 GitHub。

可选绘图不参与模型计算：本轮为图形在 /tmp/x5-pilot-plot-runtime 临时安装 matplotlib，未改实验环境或依赖锁。实际绘图命令：

```sh
PYTHONPATH=/tmp/x5-pilot-plot-runtime /Users/c0437/Documents/ChatGPT/毕业论文/.venv/bin/python projects/thesis-opening-pilot/x5/scripts/plot_policy_pilot.py --out-dir projects/thesis-opening-pilot/x5/pilot_results_20261029
```

图形输出 PNG/SVG，并已打开 PNG 检查标签、轴、区间与结果一致。其他机器可在单独绘图环境安装 matplotlib 后运行同一脚本；绘图不影响 CSV 数值。

七项单测通过。首次精确代数单测的十进制测试输入产生约 1e-16 浮点残差，随后将输入改为二进制可精确表示的分数，保持相同理论真值和严格断言；未放宽断言、删测或跳测。最终失败测试 ID 集合为空。CI 未配置，CI NOT VERIFIED。

独立 Agent 按只读方式另行重建策略和配对分数，复验 120 行均值/SE；未独立重训或重算全量交易。详细命令、输出、版本和清理记录见本轮 handoff。
