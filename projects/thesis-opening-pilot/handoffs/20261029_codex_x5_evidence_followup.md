# X5 有界补证交接（2026-10-29）

- 任务：Issue #11；交付沿用草稿 PR #12，无新任务副本，不合并、不关闭原任务。
- Context revision pinned / 修改前：`2b6cf2499e489dfdb5908a46693b10376bd37225`。开工本 worktree 干净，git pull --ff-only 输出 Already up to date；PR 实测 OPEN、isDraft=true。
- 被测新增源码提交：`71c1356162cf2f57ca07a55eee79e6c946a4869a`。全部新增脚本在该提交上真实执行；随后提交只更新汇总与文档，不更改脚本。
- 范围：同项目 x5 的 3 个补证脚本、官方来源核对、历史全表汇总、文献/时点/条款报告；同项目状态和复现入口。DECISIONS 与其他项目未修改。
- 风险 ROUTINE；REVIEW_OPTIONAL。未使用独立 Agent 审查；独立 CSV 解析与不同分块的全量复算不是独立审查者。

## 真实命令

以下 Python 为 `/Users/c0437/Documents/ChatGPT/毕业论文/.venv/bin/python`：

```sh
python projects/thesis-opening-pilot/x5/scripts/audit_purchases.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --cache-dir /Users/c0437/Library/Caches/thesis-x5-audit/history-repeat --out-dir /tmp/x5-history-repeat --chunksize 333333
python projects/thesis-opening-pilot/x5/scripts/verify_official_archive.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --cache-dir /Users/c0437/Library/Caches/thesis-x5-audit/official_small_files --out-dir /tmp/x5-official-repeat
python projects/thesis-opening-pilot/x5/scripts/verify_audit.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --results projects/thesis-opening-pilot/x5/results
python projects/thesis-opening-pilot/x5/scripts/verify_history_prefix.py --raw-dir /Users/c0437/Library/Caches/thesis-x5-audit --cache-dir /Users/c0437/Library/Caches/thesis-x5-audit/history-main
```

源码编译检查：`python -m py_compile` 对三个新增脚本退出 0。全量分块与上述全部脚本退出 0。另用 pandas.testing.assert_frame_equal(check_exact=True) 比较全部 400,162 客户档案，用 JSON equality / bytes equality 比较汇总；未放宽断言。本轮失败断言集合为空；没有适用的历史失败基线。CI NOT VERIFIED。

## 原始命令输出

```text
scanned_rows 333333
scanned_rows 3666663
scanned_rows 6999993
scanned_rows 10333323
scanned_rows 13666653
scanned_rows 16999983
scanned_rows 20333313
scanned_rows 23666643
scanned_rows 26999973
scanned_rows 30333303
scanned_rows 33666633
scanned_rows 36999963
scanned_rows 40333293
scanned_rows 43666623
{
  "totals": {
    "rows": 45786568,
    "negative_purchase_sum_rows": 0,
    "zero_purchase_sum_rows": 620,
    "nonpositive_product_quantity_rows": 2707278,
    "row_level_purchase_sum": 35600039978.93999,
    "bad_datetime_rows": 0,
    "transactions": 8045229,
    "transactions_amount_conflict": 0,
    "transactions_time_conflict": 0,
    "transactions_multiple_stores": 0,
    "transactions_multi_line": 6977760
  },
  "min_datetime": "2018-11-21 21:02:33",
  "max_datetime": "2019-03-18 23:40:03",
  "unique_history_clients": 400162,
  "dates_after_history_end": {
    "all_first_redeem": 44953,
    "labeled_first_redeem": 22600
  },
  "row_sum_divided_by_transaction_sum": 10.335647323646032
}
PASS 9 full transaction audit checks; causal identification remains BLOCKED
PASS official ZIP CRC/size; clients and labels byte-identical to S3; train/test partition covers all clients
official train/test/clients: 200039 200123 400162
PASS independent csv.DictReader: unique IDs, group counts, event counts, join coverage, rates, difference and SE
labeled=200039 clients=400162 purchases=124002
PASS independent csv.DictReader prefix verification: complete clients=9755, complete product rows=1099934, scanned rows=1100000
Checked transaction deduplication, row counts and min/max spend sums; final partial customer excluded.
PASS full history JSON equal except chunksize: 500000 vs 333333
PASS all 400162 customer history profiles exactly equal across chunk boundaries
PASS history_candidate_balance.csv byte-identical across complete reruns
PASS official ZIP verification JSON identical on pinned-source rerun
PASS previous base-table independent CSV regression (see followup handoff)
SOURCE_SHA 71c1356162cf2f57ca07a55eee79e6c946a4869a; all pinned script processes exit 0
```

## 结果与证据边界

- 官方 ZIP 的客户、标签 CSV 与上一轮 S3 解压字节一致。历史表压缩文件 MD5 匹配公开加载器；SHA256 `3d57519fa92b553fd1e947c120add475cc42e0c64c323a52cef5aebe8645c8e2`。
- 全量 45,786,568 商品行、8,045,229 笔客户交易；日期 2018-11-21 至 2019-03-18。全部客户有历史；相同客户交易内金额/日期/门店一致。直接逐商品行求金额会高估 10.33565 倍。
- 400,162 个客户档案在 500000 与 333333 分块下精确一致，JSON 除 chunksize 外一致，候选平衡 CSV 字节一致。
- 标准库独立解析是前缀验证：9,755 个完整客户、1,099,934 行，不冒充独立全量复核。
- 官方 README/示例只读未执行；官方大交易 CSV 未完整抽取，其 CRC32 和大小与 S3 gzip 尾部一致，仅非加密交叉佐证。第二次官方小成员核验使用本地缓存，同时实取远端目录与头部，不宣称空缓存下载路径已由同一个新增脚本重测。
- 源文件下载首个大范围方式过慢，主动终止本任务 6 个 curl 和自身下载进程，保留已取字节；随后以 2 MiB Range 补齐，完整 MD5 验证通过。没有改数据或替代样本。
- 首轮基础表检查仍通过。源 ledger 保存检索截止与访问失败，不上传原始 CSV、客户档案、论文 PDF 或官方示例全文。

## 遗留 / 下一步

已完成本轮四项有界补证，但随机化实施、短信时点、结果窗口、档案更新时点和专用数据使用许可仍 NOT VERIFIED，因果建模 BLOCKED。ICML 2023 等已有研究只是学术旁证，不能伪称取得了 X5 实施协议。未知非正数量记账语义；未审计不同客户交易编号碰撞、全行重复、外溢、聚类与非遵从。定向文献核查不等于系统综述或查重认证。

PR 保持草稿。本轮不定题、不跑策略模型。只有获得新的主办方/发布者证据才重开同一检索门槛，否则由负责人/导师选择换数据或明确限定识别目标。当前状态是待审分支证据，不替代 main 已批准决策。

原本地 main 旧未提交成果仍未动，本分支 up-to-date 不代表原目录冲突已经解决。NOT_DEPLOYED。

## 回滚和临时文件

本轮新增源码提交 71c1356 及后续文档结果提交可通过普通 git revert 反向撤销；未合并时可关闭 PR，保留 main。禁止强推或清理原 main 未提交文件。数据和派生客户档案只在本机外部缓存，用于复验；history-repeat、/tmp/x5-* 与下载辅助脚本为可删除临时产物，不是第二份正式项目。正式源码与小型汇总在同一 PR 分支。
