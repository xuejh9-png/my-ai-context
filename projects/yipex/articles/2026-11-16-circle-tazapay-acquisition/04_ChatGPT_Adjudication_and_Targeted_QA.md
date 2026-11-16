# Circle × Tazapay｜Stage 7 二审裁决与中文 V1.2 定向复核

- 日期：2026-11-16
- 任务：只修中文待批准草稿，不进入 English Localization / SEO / 视觉 / 官网部署
- 基线：`01_Article_ZH_V1.1_SELF_REVIEWED.md`（Git blob `f5e5696b62df7104351aa6b2e3590d3a81e58b39`）
- 修订稿：[`01_Article_ZH_V1.2_REVISED_CANDIDATE.md`](01_Article_ZH_V1.2_REVISED_CANDIDATE.md)
- 二审来源：[`03_Independent_Review_2nd.md`](03_Independent_Review_2nd.md)
- 状态：`TARGETED_QA_PASS_WITH_OPEN_ITEMS / USER_APPROVAL_PENDING / NOT_DEPLOYED`。**此处 PASS 仅指本轮定向文本与静态检查，并非独立二审通过、事实/产品/发布全部批准。**

## 一、逐项裁决与实际修订

| 二审项 | 裁决 | 实际修改 / 证据 |
| --- | --- | --- |
| B-01 CPN 与 Managed Payments 时间混用 | 接受 | 2025-04-21 是首次宣布 CPN；Circle 官方报告记 2025-05 网络上线；2026-04-08 发布 CPN Managed Payments。正文、[3] 分离三个事件 |
| B-02 Tazapay 三项数值缺基准日 | 接受 | 250 亿美元以上年化交易量、60+ 合作伙伴、100+ 市场注明截至 2026-07-31。**重要新纠错**：Circle 新闻稿脚注 1 只挂在这组三项数字上；“约 60% 涉稳定币”后是脚注 2（加拿大服务主体/业务限制），**不能武断说 60% 也截至 7 月 31 日** |
| B-03 同日 CPN 篇重复 | 部分接受 | 第五节已从“客户四个采购比较问题”改为“并购体现的建设时间、协同与交付约束”；建议先发 CPN 篇、间隔后发收购篇仅属编辑建议，**未替负责人决定排期** |
| M-01 CPN 230→413→580 缺对照 | 接受 | 补三期日期、annualized trailing-30-day 口径，并防止与累计交易额、USDC 全链上交易量、收入混淆 |
| M-02 Stripe 只有旧 Bridge | 接受 | 更新 2026-10-16 Global Payouts 160 市场、欧盟 27 国稳定币卡、统一产品接口和 Tempo 兼容性；历史 Bridge 单独说明 |
| M-03 4 亿美元股票支付结构 | 接受，控制篇幅 | 以 2026-09 SEC Form 8-K 为主源补 20 交易日 VWAP 和两项 5%／3% 留存；不写成已交割 |
| MINOR | 部分接受 | 修开篇句式、引用 [1]/[2]/[3]/[4]、删除未直接使用的正文末尾补充来源；保留正文结构与其他已成立段落 |

## 二、证据链与来源访问透明度

1. Circle 2026-09-08 收购公告：
   https://investor.circle.com/news/news-details/2026/Circle-Expands-Global-Payments-Infrastructure-with-Agreement-to-Acquire-Singapore-Based-Cross-Border-Payments-Platform-Tazapay/default.aspx
   公开网页索引文本直接列出脚注 1（截至 2026-07-31）与脚注 2（Tazapay Canada Corp. 稳定币服务边界）。
2. SEC 2026-09 Form 8-K：
   https://www.sec.gov/Archives/edgar/data/1876042/000187604226000267/crcl-20260904.htm
   独立二审声明曾逐项读到 8-K；本轮公开搜索亦检索到该申报的主条款。**本轮尝试再次直接打开 SEC 网页时页面抓取遇到缓存错误，因此没有把“本轮完整原文重读”记为 VERIFIED**。
3. CPN / Managed Payments 时间：
   https://www.circle.com/pressroom/circle-announces-payments-network-to-transform-global-money-movement
   https://www.circle.com/reports/internet-financial-system/global-payments-and-cash-management
   https://www.circle.com/pressroom/circle-launches-cpn-managed-payments-a-full-stack-platform-for-seamless-stablecoin-settlement
4. CPN Q3 官方新闻稿、业绩电话会文字稿与可检索转写：
   https://www.sec.gov/Archives/edgar/data/1876042/000187604226000309/finalq3epr-110326.htm
   https://s206.q4cdn.com/265218871/files/doc_earnings/2026/q3/transcript/Q326-Earnings-Transcript.pdf
   https://stockanalysis.com/stocks/crcl/transcripts/724961-q3-2026/
   搜索结果可对应 230 亿、413 亿与超过 580 亿美元。本轮官方 PDF 直接打开失败，未将逐页 PDF 核验标记完成。
5. Stripe 官方 2026-10-16 更新：
   https://stripe.com/blog/new-ways-for-fintechs-to-move-money-and-expand-globally
   官方公开索引支持 160 市场、27 个 EU 国家及统一接口；Tempo 由原独立二审记录与对应官方资料交叉支持。

## 三、静态回归（对最新 V1.2 内容执行）

- 版本状态：PASS（仍为 USER_APPROVAL_PENDING / NOT_DEPLOYED）
- 六章结构：6 / 6
- CPN 时间分层：PASS
- Tazapay 三个数字基准日及 60% 脚注范围区分：PASS
- CPN 三期年化数字：PASS
- Stripe 更新：PASS
- SEC 股票计价机制：PASS
- 原第五节重复子标题：已移除
- D-074 禁止项：0 命中（仅正文）
- 正文引用序号：`[1]–[8]`，缺少定义的编号 0 个
- 全稿汉字数：6047，计数范围为包含标题与来源的 Markdown 内容
- 原 V1.1 文件未修改，正文已保留“拟收购/未交割”“10 万美元是假设”“YiPex 不暗示与 Circle/Tazapay 合作”等事实边界。

## 四、未完成与边界

- **待负责人确认**：中文源正文是否批准；第六节 YiPex 对外产品能力最终口径；两篇文章排期是否采用“CPN 先发、收购篇后发”的编辑建议。
- **未验证**：外部资料中的不能直接展开核对的部分仍保留二审来源访问透明度；未做第三方独立二审 V1.2 全文；未做英文内容、双语术语、SEO/GEO、封面素材及网站浏览器/移动端 QA。
- **未部署**：未修改官网仓库 `yipex-website`、未访问 Mac 工作树、未生成英文、未发布。
- **发布前风险**：若正式发布时间晚于 2026-11-16，需重新核对拟收购状态、最新公司披露与稿件数字时效；不把 8-K 信息误写成 YiPex 自有合规能力。

本轮是 Stage 7 候选中文定稿。**仅负责人明确批准中文源正文后，才允许按 SOP 进入英文本地化与后续发布准备。**
