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
