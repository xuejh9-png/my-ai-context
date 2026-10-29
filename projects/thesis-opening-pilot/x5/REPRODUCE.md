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
