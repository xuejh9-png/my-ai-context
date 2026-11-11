# 2026-11-11｜Aave–Morpho 链上信贷文章：独立二审

## 做了什么

对 ChatGPT 提交到 `yipex-website@main` 的中文稿（`docs/editorial/2026-11-11-aave-morpho-onchain-credit.zh.md`，提交 `aa1644`，4,220 汉字 / 6 个正文 H2）出具**独立二审**，只读审稿，**正文一个字未改**。

- 意见：`projects/yipex/articles/2026-11-11-aave-morpho-onchain-credit/02_Independent_Review_2nd.md`
- 快照：同目录 `01_Article_ZH_V1_SELF_REVIEWED.md`（blob `4add9ef`，sha256 `024989cf`）
- 结论：**`CONDITIONAL_PASS` / `REVISION_REQUIRED`** — 3 BLOCKER + 7 MAJOR + 11 MINOR

## 来源核对

8 条来源（[0]–[7]）**全部真实，零编造，零错引数字**——机构、标题、日期、编号逐项对上。这一项比同日另外两篇干净。

- [1] Liquidity/NALA 原文读到：`up to $50M`、`initial $25M`、`scale-up option of at least $50M`——稿件数字全对。
- [4] Morpho 原文读到：`roughly $60B` vs `$200T`、`scoped to one network (Base), one pair (cbBTC/USDC), and a limited set of maturities`。
- [5] BIS 读到 LCR40.59 / 40.61 / 40.64 原文，含 5/10/30/40/100% 提款假设表。
- [6] Visa 新闻稿 + Credit Coop 深度页均通读，含对银行授信的批评段落。
- **[0] TechFlow 35287 本轮全文可读**（稿件却写"无法直接读取原网页全文"）——四层架构、Midnight 报价可撤销、Aave V4 坏账分摊、Wildcat/Kinto 76% 回收率均取得原文。

## 核心发现

1. **引源不用源，比前两篇更系统性。** 稿件动用的证据不到来源的三成；没用掉的部分恰好装着标题的答案——市场规模（600 亿 vs 200 万亿）、LCR 提款假设（10%/30%）、Visa 对银行授信的批评（数月谈判 / blanket lien / 周末断档）、Midnight 报价可撤销的机制事实。
2. **开篇最大反差点被压成注脚。** Mars Growth Capital 是 Liquidity 与 **MUFG 银行**的合资公司。文章问"链上能不能补银行的拼图"，而开篇那笔钱里有一半来自银行。稿件只写"Liquidity 通过 Mars Growth Capital 安排"。
3. **三处产品能力/架构被写成比原文更强。** Midnight 略去上线范围（Base/cbBTC-USDC/有限期限）；Aave V4 略去坏账由 Hub 全体存款人分摊；CTA 自造"兑换"能力。

## 与前两篇的关联（重要）

BIS 的 "distortions associated with capital controls" 这个位置，**本轮没有第四次复发**——本篇根本没引 BIS 工作论文，引的是 LCR 框架，且引对了。硬约束落进 Evidence Pack 这件事仍然没做，但这次不是同一个坑。

**新出现的跨篇共性问题**：三篇稿子都在"来源里有机制事实/原话"的位置，改写成了编辑推论（airwallex 的 Fortune 引用、AI/DeFi 的 Multicoin "earning trust"、本篇的 Midnight 报价可撤销）。建议在 Evidence Pack 模板里加一条硬约束：

> 凡来源中出现可直接引用的机制描述、原话或量化比例，正文必须保留原句或给出可核对的转述，不得替换为编辑推论。改写必须保留原词（如 export controls / unauthorized / committed / revocable）的语义边界。

## 未完成 / 待确认

- **未验证**：Visa Onchain Analytics Dashboard（`visaonchainanalytics.com`）原始数据页；`$694B` 采用新闻稿转述口径。
- **待负责人确认**：① "兑换"是否属于对外能力表述（B-01 的根因是产品口径，不是文案问题）；② `docs/editorial/` 是否需要显式的"未批准"标记位，避免被误当可发布内容。
- **下一步**：作者按意见修订为 V1.1 → 再核 → 负责人批准 → 才进双语/SEO/视觉/工程。

## 回滚

删除本目录与 handoff 文件即可，无生产影响。审稿为只读，不涉及正文与站点。
