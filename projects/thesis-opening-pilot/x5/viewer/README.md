# X5 客户级数据查看器 · 一键版

把「X5 安全版中文数据查看器」从「手动选三个文件」改造成**打开即自动载入**的单文件网页，
供负责人本地核对 20 万实验客户及其历史消费。

## ⚠️ 数据边界（先读这条）

产出的 `X5数据查看器_一键版.html` **含 20 万客户逐条记录**，按本项目
[PROJECT_CONTEXT.md](../../PROJECT_CONTEXT.md) 的约定：
**不上传客户级原始数据或预测；数据再分发许可尚未核实。**

因此：

- ✅ 入库：`viewer_base.html`（基础版，无数据）、`build_oneclick.py`（构建脚本）、本说明；
- ❌ 不入库：构建产出的 `X5数据查看器_一键版.html`（约 27.9 MB，含客户级数据）。

需要这份可用文件的人，在本地按下面步骤自己生成一次即可。

## 怎么构建

前提：本机缓存里有三份 `.gz`（预实验下载并汇总过的原始数据，仓库外保存）：

```
~/Library/Caches/thesis-x5-audit/uplift_train.csv.gz
~/Library/Caches/thesis-x5-audit/clients.csv.gz
~/Library/Caches/thesis-x5-audit/history-main/candidate_history_profiles.csv.gz
```

执行：

```bash
cd projects/thesis-opening-pilot/x5/viewer
python3 build_oneclick.py
# 可选：--cache <数据目录>  --out <输出路径>  --base <基础版HTML>
```

脚本做三件事，**不改动任何原始数据**：

1. 三份 `.gz` 按原样 base64 内嵌（不重算、不改字段、不重排）；
2. 页面文案改为"已内置，自动载入"，去掉"请去 Finder 找缓存目录"的旧引导；
3. 追加自动载入脚本，按 ① 实验标签 → ② 客户档案 → ③ 历史汇总 的顺序，
   调用查看器自身的 `loadLabels` / `loadClients` / `loadPurchases`；成功后隐藏文件选择框。

脚本对每处文案锚点校验"命中且仅命中 1 次"，上游改版导致锚点失配时**直接中止**，不会静默产出错版。

## 为什么第三项用 13 MB 的汇总表

`purchases.csv.gz` 是 670 MB 压缩、约 4 GB 解压的逐行商品记录，交给浏览器会内存耗尽。
`candidate_history_profiles.csv.gz`（13.1 MB）是此前预实验已经按客户汇总好的表，
字段为 `client_id / n_transactions / n_product_rows / history_spend_min / history_spend_max /
first_purchase / last_purchase / amount_conflicts / recency_to_history_end_days`。
查看器对它有硬校验，数字必须完全吻合，否则报错。

## 本地核对过的数字（2026-11-11）

用 Python 独立扫全量文件，与查看器内置校验值逐项一致：

| 项目 | 实测 | 查看器期望 |
| --- | --- | --- |
| 实验标签客户 | 200,039 | 200,039 |
| 客户档案行数 | 400,162 | 400,162 |
| 历史商品记录 | 45,786,568 | 45,786,568 |
| 历史独立交易 | 8,045,229 | 8,045,229 |
| 汇总表与标签表匹配 | 200,039 | 200,039 |

## 浏览器端验收（2026-11-11）

用本机 `playwright-core` + chromium headless shell 以 `file://` 直开产物，等三项状态终态后读回页面文本：

- 三行状态全部变为结果文字，控制台 **0 条报错**（`pageerror` / `console.error` 均为空）；
- `#status-detail` 读回：200,039 名实验客户、45,786,568 行商品记录、8,045,229 笔独立交易；
- 表格 200,039 人、2,001 页；
- 选「历史消费从高到低」后首行：`ec251b8dbc`，105 笔，504,490.38；
- 点「导出当前客户表为中文 CSV」并捕获 download 事件，实测产出 381 字节、带 BOM、
  中文表头的 CSV（`X5实验客户_1人_中文.csv`），Excel 可直接打开。

验收用的是一次性本地 node 脚本，未入本仓库（依赖本机 playwright 安装路径）；
完整命令与原始输出记录在
[handoffs/20261111_workbuddy_x5_viewer_oneclick.md](../../handoffs/20261111_workbuddy_x5_viewer_oneclick.md)。
状态为 **VERIFIED（本机实测）**，不是 CI 结果——本仓库未配置 CI。

## 与基础版的关系

`viewer_base.html` 是上游交付的「X5 安全版中文数据查看器」原件（29 KB，无任何数据），
保留它是为了让构建过程可复现、可审计。**不要**用基础版直接替换一键版：
基础版仍需手动选择三个文件，且第三项要进隐藏的 `~/Library/Caches` 目录去找。
