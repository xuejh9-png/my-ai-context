# Solflare × MoneyGram · USDC 现金出金（2026-11-17）

- **标题**：《USDC 能直接换成现金了？Solflare 接入速汇金，稳定币出金正在发生什么变化？》
- **当前状态**：`ZH_V1.1_M1_M2_REVISED / INDEPENDENT_REVIEW_PASS_WITH_MINOR_FIXES / USER_APPROVAL_PENDING / NOT_DEPLOYED`
- **目的**：对外候选稿的事实研究和编辑验收，**不是已批准官网文章**。
- **当前候选中文正文 V1.1**：[01_Article_ZH_V1.1_REVISED.md](./01_Article_ZH_V1.1_REVISED.md)（仅落实二审 M-1 引用边界、M-2 API/webhook 状态分层，尚待负责人批准）
- **历史 V1（保留，不覆盖）**：[01_Article_ZH_V1_SELF_REVIEWED.md](./01_Article_ZH_V1_SELF_REVIEWED.md)
- **ChatGPT 自审**：[02_ChatGPT_Self_Review.md](./02_ChatGPT_Self_Review.md)
- **独立二审（2026-11-17）**：[04_Independent_Review_2nd.md](./04_Independent_Review_2nd.md) — 裁定 `PASS WITH MINOR FIXES`，0 阻断项；M-1 引用边界、M-2 API/webhook 状态分层已在 V1.1 落地。
- **新闻一手来源**：[MoneyGram 2026-11-16 官方公告](https://www.prnewswire.com/news-releases/solflare-and-moneygram-ramps-offer-crypto-to-cash-in-170-countries-and-territories-302940133.html)
- **研究原始交接线索**：[PANews 2026-11-17](https://www.panewslab.com/zh/articles/01a1e6d6-9b5f-775a-a71a-950605101d5a)

## 核心判断

个人零售现金出金与企业收、兑、付、资金管理之间存在支付终点、审核对象和对账要求的差异。“链上确认”不等于“最终交付”；技术文档支持按 `funds_received`、`completed`、`paid_out` 分层解释。

## 硬边界

- 当前官网公开产品口径仅 USDC（D-074）；**不暗示** YiPex 与 Solflare、MoneyGram 有合作关系。
- 不把 170+ 国覆盖、限时优惠、快速链上确认扩大为每个用户、每个付款终点、每笔交易均可实现的商业承诺。
- 本轮用户仅授权完成正文、自审与 GitHub 归档，**未授权批准正文或正式网站发布**。

## 下一步

按 SOP 继续：~~独立二审~~（2026-11-17 已完成）→ ~~M-1 / M-2 最小修订~~（V1.1 已归档）→ **负责人审批中文源正文（待完成）** → 获批后再进行英文本地化及双语 QA → SEO/GEO → 视觉和实施。当前 `NOT_DEPLOYED`，本次不发布。
