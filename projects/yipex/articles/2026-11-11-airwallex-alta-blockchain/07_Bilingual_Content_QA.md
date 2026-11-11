# Stage 8｜English Localization 与双语内容 QA

日期：2026-11-11｜负责人批准的中文源：[01_Approved_Article_ZH.md](./01_Approved_Article_ZH.md)｜英文实现：[02_Article_EN_V1_LOCALIZED.md](./02_Article_EN_V1_LOCALIZED.md)

状态：**ZH_SOURCE_APPROVED / EN_LOCALIZED / BILINGUAL_CONTENT_QA_PASSED / FOCUSED_SOURCE_RECHECK_PENDING / NOT_DEPLOYED**

## 1. 本轮实际完成

- 用户在 2026-11-11 当前会话明确批准中文 V1.2，已冻结为 01_Approved_Article_ZH.md；中文文章正文不重写。
- 英文版按国际 B2B Fintech 读者本地化，保留 7 个 H2，9 条编号来源、论证顺序、风险和商业声明；不逐句机械翻译。
- 具体静态回归：**18/18 个中英对照关键声明全部出现**，7/7 H2 结构对齐，9/9 来源链接对齐；英文无 USDT。
- 中英双方均保留：BIS 因果来自资本管制扭曲而不是技术本身；Alta 不发行稳定币；$4T 预存资金与 $1.5T 在途资金不同；Airwallex / Alta 独立主体和分销关系；USDC-only 的当前 YiPex 对外能力；未宣称 YiPex 接入 Alta。
- 两种语言 CTA 业务一致：提供市场、币种、交易规模和场景，由 YiPex 按业务与合规确认适用通道、报价和资料要求；不承诺准入、固定费用或到账时效。

## 2. 双语术语表

| 中文源 | 英文选用 | 边界 |
| --- | --- | --- |
| 预存资金 | Prefunding / prefunded balances | 不等同于在途资金 |
| 在途资金 | Funds in transit | 不与 prefunding 加总 |
| 按需调拨 | Just-in-time funding | 仅为 Alta 产品目标 |
| 链上划转 | Onchain transfer | 不等于收款人已收到可用法币 |
| 法币下发 | Fiat payout | 不把 payout 模糊成已到账 |
| 递归零知识密码学 | Recursive zero-knowledge cryptography | 技术设计主张，而非经审计安全证明 |
| 外汇加价 | FX markup | BIS 具体样本与量级 |
| 资本管制相关的市场扭曲 | Distortions associated with capital controls | **因果硬规则：不是仅“受资本管制影响”** |
| 收、兑、付 / 资金管理 | Collections, conversion, payouts / treasury management | 本文公开 USDC 口径，不新增产品 |
| 商业和合规确认 | Commercial and compliance review | 不暗示牌照或通道全部可用 |

## 3. 关键数值核对（source → EN）

| 项目 | 中文源 | 英文版 | 结果 |
| --- | --- | --- | --- |
| A 轮 | 4,750 万美元 | $47.5 million | PASS |
| 种子轮 | 3,250 万美元 | $32.5 million | PASS |
| 累计融资 | 8,000 万美元 | $80 million | PASS |
| BIS 外汇加价 | 2%–4.7% | 2%–4.7% | PASS |
| BIS 转账规模/费用 | 1 万美元；40–60 美元 | $10,000; $40–$60 | PASS |
| 预存资金估算 | 4 万亿美元 | $4 trillion | PASS |
| 在途资金估算 | 1.5 万亿美元 | $1.5 trillion | PASS |
| 年利息损失估算 | 560 亿美元 | $56 billion | PASS |
| 假设案例 | 200 万美元×3%=6 万美元 | $2 million × 3%= $60,000 | PASS |
| 宣称法币网络 | 约 200 国/地区、90 币种 | About 200 countries/territories and 90 currencies | PASS |

## 4. 非自动通过事项

- **用户批准的是中文正文的内容判断。** 本 QA 不替代新证据或外部事实复核。
- [2] Jack 2025 年 X 原帖的完整复核仍属于事实层残余风险；Fortune 对投资/分销的报道不是正式商业合同。
- 当前不能标记：SEO/GEO 已交付、封面原图入库、Asset Gate APPROVED、浏览器或移动端 QA 通过。
- 下一 Gate：分别做中英文 Query / SEO / GEO → 实体文档/图片资产入库 → 真实渲染 QA。
