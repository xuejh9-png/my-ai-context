# Aave–Morpho 链上信贷：从 Aave 到 Morpho，链上信贷正在补上传统银行的哪块拼图？

**状态**：`ZH_V1_INDEPENDENT_REVIEWED / REVISION_REQUIRED / USER_APPROVAL_PENDING / NOT_DEPLOYED`

## 文件

| 文件 | 内容 |
| --- | --- |
| [01_Article_ZH_V1_SELF_REVIEWED.md](./01_Article_ZH_V1_SELF_REVIEWED.md) | 审稿对象快照：`yipex-website@main` 提交 `aa1644` 的 `docs/editorial/2026-11-11-aave-morpho-onchain-credit.zh.md`（blob `4add9ef`，快照 sha256 `024989cf`；4,220 汉字 / 6 个正文 H2） |
| [02_Independent_Review_2nd.md](./02_Independent_Review_2nd.md) | WorkBuddy 独立二审意见（只读审稿，正文未改一字） |

## 二审结论

**`CONDITIONAL_PASS` / `REVISION_REQUIRED`** — 3 BLOCKER + 7 MAJOR + 11 MINOR。

**做得好的三处（修订时不要动）**

1. 第 41 行 `credit line` 辨误：确认它是 Hub 给 Spoke 的内部额度，不是企业授信承诺。已回 `aave.org/docs/aave-v4` 原文核对，完全正确。
2. 第 31 行引 Basel LCR40.59 区分"承诺授信"与"可无条件取消的额度"，引到了正确段落，表述与原文一致。
3. 第 81 行对 Visa 25 亿美元的三重围栏（"不是单笔 25 亿 / 不是不会违约 / 是运营中的真实案例"），是同批稿子里唯一一次主动给数字加限制。

**必须修的三处**

| 编号 | 问题 | 根因 |
| --- | --- | --- |
| B-01 | 结尾 CTA 自造 YiPex 产品能力（"兑换"不在已批准表述内），缺"适用法域"与可用性兜底 | 违反 `AGENTS.md` §3，且与官网已上线 CTA 模板不一致 |
| B-02 | 把 Morpho Midnight 写成企业可用的固定利率融资工具 | 原文写明上线范围是 Base 一条链 + cbBTC/USDC 一个交易对 + 有限期限，稿件略去 |
| B-03 | Aave V4 只讲额度是内部限额，未讲坏账由 Hub 全体存款人分摊 | 来源 [0] 明写这一点，稿件取了对自己论点更有利的一半 |

**最要紧的一条 MAJOR**：全文 4,220 字没有一个市场规模数字，而三条来源各给了一组（链上信贷约 600 亿 vs 链下年发放 200 万亿、2020 年以来链上稳定币贷款 6,940 亿、Aave 存款 330 亿 / 活跃贷款 130 亿）。标题问"补哪块拼图"，拼图的尺寸一个没写。

## 边界

- 本目录只用于编辑、核验与交接；提交 GitHub 不代表公司认可事实、批准正文或授权官网发布。
- 官网对外口径仅 USDC（依据 `DECISIONS.md` D-074）；本稿 `USDC` 1 处、禁用资产/品牌词 0 处，合规底盘干净。
- 未核对项：Visa Onchain Analytics Dashboard 原始数据页（`$694B` 采用新闻稿转述口径）。

## 2026-11-11 上线记录（WorkBuddy）

- 状态更新：**DEPLOYED_ZH_EN** —— 中英双语页面已上线 yipex.tech，线上实测 200。
- 中文路由：`https://yipex.tech/zh/resources/blog/aave-morpho-onchain-credit-committed-liquidity/`
- 英文路由：`https://yipex.tech/resources/blog/aave-morpho-onchain-credit-committed-liquidity/`
- 代码提交：`yipex-website@dad1203`（功能 `f9f81e5`）；交接：`projects/yipex/handoffs/20261111_workbuddy_three_insights_live.md`
- 正文：构建产物与已批准 Markdown 逐块比对全等；元数据、hreflang、BlogPosting、来源锚点均通过。
