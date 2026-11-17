# 2026-11-17｜Solflare × MoneyGram 中文稿独立二审

- 基线：`ac82927`（开工读取的 origin/main）
- 对象：`articles/2026-11-17-solflare-moneygram-usdc-cashout/01_Article_ZH_V1_SELF_REVIEWED.md`
- 新增：[`04_Independent_Review_2nd.md`](../articles/2026-11-17-solflare-moneygram-usdc-cashout/04_Independent_Review_2nd.md)
- 更新：文章目录 `README.md`（状态与下一步）、`articles/README.md`（总索引该行状态）

## 裁定

**PASS WITH MINOR FIXES，0 阻断项。** 正文 4,849 汉字 / 6 个编号章节 / 6 条来源；**没有任何一条数字需要撤回**。

## 实际核对的来源（逐条回读原文，非搜索摘要）

| 来源 | 核对结论 |
| --- | --- |
| MoneyGram 2026-11-16 公告（PR Newswire） | 170+ 国参与网点、钱包内 Withdraw 路径、$0 手续费至 2026-12-31 并附资格条款、113% 同比增长，逐字相符 |
| `xramps.moneygram.com/solana` | "The widget runs KYC, quotes and the cash leg"、"MoneyGram handles compliance, settlement and global cash infrastructure" |
| `xramps.moneygram.com/ops/developer/reference/transaction-status-webhooks` | `funds_received` / `completed` / `paid_out` 三态定义与正文一致；退款状态链、`quote_expired` 存在；"Do not drive funds movement off the webhook value" |
| The Block 2026-11-16 原采访 | CEO 亲口确认 170 多国可用（可作 170+ 的第二方旁证，正文未使用） |
| PANews 2026-11-17 | 转述 The Block，口径一致 |

## 需要主笔处理的两条必改

1. **M-1 引用越界**：§1 "同一国家的不同地区、不同网点和不同用户，实际可用条件可能不同。[1]"——公告只写到"支持市场 / 参与网点 / 符合资格用户"，未提"同国不同地区"。属编辑推断挂在了一手来源名下。
2. **M-2 状态分层**：§2.5 把"审核处理中"与 `quote_expired`、`refund_*` 并列。前者是 **webhook 的 `PROCESSING`**（原因在 `sub_statuses`：DOCUMENT COLLECTION / INTERVIEW / INTERNAL REVIEW / PARTNER HOLD），Ramps API 侧无 `under_review` 状态。混层会被懂技术的读者对照文档发现。

## 可选优化（4 条）

[5] The Block 目前是孤儿引用，建议用于 170+ 的第二方确认；"业务量"建议改"交易量（volume）"；YiPex 定位"面向跨境贸易"与官网"面向跨境业务企业 / 新兴市场贸易"三种说法并存，建议统一；标题"直接"与正文结论的张力建议用首段一句话化解，不建议改标题。

## 未做

未改正文、未做英文、未做 SEO/GEO、未做视觉、未入 yipex-website、未部署、未批准正文。**本意见不构成业务批准。**

## 回滚

仅新增 1 个文件、改 2 处状态词；如需撤销，对本次提交做常规反向提交即可，不涉及正文与历史文件。
