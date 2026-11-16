# 2026-11-16｜Circle 拟收购 Tazapay 中文 V1.1 独立二审

**交接状态：** `INDEPENDENT_REVIEWED / REVISION_REQUIRED / USER_APPROVAL_PENDING / NOT_DEPLOYED`。

## 1. 做了什么

对 `2026-11-16-circle-tazapay-acquisition/01_Article_ZH_V1.1_SELF_REVIEWED.md`（5,647 汉字）执行独立二审，产出 `03_Independent_Review_2nd.md`。只读审稿，未改正文一个字。

**结论：`CONDITIONAL_PASS`（有条件通过）。没有发现硬性事实错误。**

逐条回原文核对后，4 亿美元全股票对价、Taurus Acquisition Inc. 作为买方、2027 年交割与 MAS 批准、Tazapay 的 250 亿 /60 家 /100 市场 /约 60%、CPN 的 413 亿与 580 亿、Visa 10-15 商用与 Inyo 首个、Thunes×Coinbase 10-19、Stripe 10-16 三项更新，**全部与一手来源一致**。

自审报告两个可验证数字也对得上：汉字 5,647（独立重算一致）、D-074 禁用项 0 命中。**这份自审没有虚报。**

## 2. 提交

| 文件 | 动作 | Blob |
| --- | --- | --- |
| [二审意见](../articles/2026-11-16-circle-tazapay-acquisition/03_Independent_Review_2nd.md) | 新增 | `a484e58` |
| [单篇 README](../articles/2026-11-16-circle-tazapay-acquisition/README.md) | 状态改为已二审 | `27c37d5` |
| [文章总索引](../articles/README.md) | 状态改为 `REVISION_REQUIRED` | `217baed` |

内容提交：`7e30b80`（初稿）、`809b4e3`（交叉核对同日 CPN 篇后修正 B-03、m-06）。

## 3. 审出的问题（详见正文文件）

**BLOCKER 3 项**

1. **CPN 时间线会被读错。** 第 29 行「2026 年 4 月，Circle 推出 Circle Payments Network（CPN）Managed Payments」里括号位置使主体变成 CPN，而 CPN 实为 2025 年 5 月上线；这与第 35 行「Tazapay 自 2025 年起参与 CPN 设计」在文内直接打架。
2. **Tazapay 三个数字缺基准日。** 一手来源写明是 **截至 2026-07-31**，正文时间锚却是 11-16。符合本项目「指标/基期逐项校验」的硬要求。
3. **发布组合（决策类，非改稿）。** 本篇第 5 节的四个问题与同日 CPN 篇第 3 节撞车，而那一节已被对方二审评为全文最强。**但两篇是互补的**：CPN 篇缺 4 亿美元价格锚，本篇有。建议 CPN 篇先发、本篇延后 3–5 天，第 5 节换角度。

**MAJOR 3 项**

- 413 亿 → 580 亿缺 7-31 的 230 亿做对照，读者只会看到"一个月涨四成"。
- Stripe 段停在 2024 年的 Bridge，漏掉 10-16 博客明写的 Tempo（顺带发现该博客点名 OUSD，涉 D-074 待裁定口径，**未要求加入正文**）。
- 4 亿美元"固定金额、按 20 日均价折算股数、扣 5%+3% 赔偿留存"的结构没写，而这决定这个数字的真实含义。

**MINOR 7 项**：标点、句式、来源列表有两条未在正文使用、[2] 应改指 8-K 等。

**明确不需要改的 9 项**已列在正文文件第五节（拟收购状态边界、推断自标、假设金额声明、D-074 合规等），防止下一轮过度修改。

## 4. 可复核的证据

直接打开并逐条核对：Circle 9-08 新闻稿、Tazapay Acquisition Overview、Q3 业绩新闻稿、SEC Form 8-K（2026-09-04 签署）、CPN Managed Payments 发布稿、Visa 10-15、Thunes 10-19、Stripe 10-16。

**降级处理的**：SEC 10-Q 直连被网络重置、抓取在 Note 3 后截断，**未定位到 Tazapay 段落**，改用 8-K 原文核对全部条款；电话会 PDF 未开，580/230/205 三个数字经四家独立转述交叉核对；CPN OFI/BFI 文档未直接打开，经官方报告与两份独立技术说明交叉核对。

## 5. 未做 / 未验证

- 未改正文、未生成 V1.2、未英文本地化、未 SEO/GEO、未视觉、未部署。
- 第 6 节 YiPex 产品口径属对外 Claim，按官网 AGENTS.md §3 须负责人确认，二审无权裁定。
- 企业采购维度来自机制分析，无 CRM 或访谈佐证，不能写成已验证 ICP。

## 6. 回滚

对 `7e30b80`、`809b4e3` 做普通 `git revert`（均为新增文件与状态行修改）。禁止强推。无生产部署。

## 7. 下一步

负责人裁定 B-03 排期 → 按 B-01、B-02、M-01 修订为 V1.2 → 复核这四条即可，不必重做全文二审 → 负责人批准中文正文。

**不在本轮范围**：同日 CPN 篇与 SoFiUSD 篇的二审由各自窗口完成，本轮只读不改。
