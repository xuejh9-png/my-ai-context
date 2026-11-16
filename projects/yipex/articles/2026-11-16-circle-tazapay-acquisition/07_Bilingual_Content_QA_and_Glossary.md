# Stage 8｜中英内容一致性与 Localization QA

- 时间：2026-11-16
- 审批依据：负责人在本轮对话明确回复「批准继续」，批准上一轮中文 V1.2 源正文。
- 冻结中文原稿：`05_Approved_Article_ZH.md`（Git blob `f9f968b097e1dcd31d43eb853fc9d3ed8e25e8f5`，从已批准 V1.2 剥离内部状态行；正文及参考来源保留）
- 正式英文本地化：`06_Approved_Article_EN.md`（Git blob `37f6a7615b09998507c3077964162941467ec558`）
- 内容 Gate：**PASS for bilingual content parity / editorial QA**；不代表对外图片、URL、浏览器、最新交易状态已验证；网站仍 **NOT_DEPLOYED**。

## 验证情况

| 维度 | ZH | EN | 结论 |
|---|---:|---:|---|
| 正文主要章节 | 6 | 6 | PASS |
| H3 子标题 | 15 | 15 | PASS |
| 一手与业务参考来源编号 | 8 | 8 | PASS |
| 关键数字、时间、范围和否定限定 | 21 项 | 21 项 | PASS（静态短语/语义对照） |
| D-074 禁用词 | 0 | 0 | PASS |
| 2027 预计交割与 MAS 审批 | 保留 | 保留 | PASS |
| 250 亿 / 60+ / 100+ 截止日 | 2026-07-31 | 2026-07-31 | PASS |
| ≈60% 稳定币交易与加拿大主体 | 单独说明，不错误附 7/31 基期 | 同上 | PASS |
| 230→413→580 亿是年化快照 | 保留非累计/非收入边界 | 同上 | PASS |
| 企业付款 $100,000 假设案例 | 明确假设 | 明确假设 | PASS |
| YiPex 对 Circle/Tazapay 不暗示合作 | 明确边界 | 明确边界 | PASS |

完整关键项检查：
- 业务金额 / Deal consideration: ZH PASS / EN PASS
- Tazapay 年化交易量 / Tazapay annualized TPV: ZH PASS / EN PASS
- 伙伴数量 / Partners: ZH PASS / EN PASS
- 覆盖市场 / Markets: ZH PASS / EN PASS
- 稳定币交易比例 / Stablecoin share: ZH PASS / EN PASS
- 监管审批 / MAS approval: ZH PASS / EN PASS
- 交易预计完成 / Expected close: ZH PASS / EN PASS
- 协议签署 / Signing date: ZH PASS / EN PASS
- 正式公告 / Announcement: ZH PASS / EN PASS
- 业务数据截止 / Data as of: ZH PASS / EN PASS
- CPN Q3: ZH PASS / EN PASS
- CPN Oct 30: ZH PASS / EN PASS
- CPN July 31: ZH PASS / EN PASS
- 20-day VWAP: ZH PASS / EN PASS
- 两笔赔偿留存: ZH PASS / EN PASS
- 示例金额: ZH PASS / EN PASS
- Visa 日期: ZH PASS / EN PASS
- Stripe 160 市场: ZH PASS / EN PASS
- Stripe EU 27: ZH PASS / EN PASS
- YiPex 公司定位: ZH PASS / EN PASS
- 不存在合作承诺: ZH PASS / EN PASS

## 本地化决定

1. 英文为完整 6 章、1 词长文，不是逐段机械直译或摘要，保留六章的论证功能和 15 个 H3。
2. 中文“拟收购”固定译为 *proposed acquisition* / *agreement to acquire*，不写 *completed acquisition* 或已并表。
3. 中文“年化支付交易额”译为 *annualized total payment volume (TPV)*；**绝不**与全年累计付款额、收入或 USDC 全链上交易量混用。
4. “付款走廊”译为 *payment corridor*；“最后一公里”译为 *last-mile payout* / *final disbursement*，不夸大覆盖能力。
5. YiPex 的“合规出金”译为 *compliant off-ramping*，“法币下发”为 *fiat payouts*，“分账”为 *split payments*，不自行扩写为托管或投资管理牌照。
6. 正文不添加新虚构客户、费率、时效、真实地理网络或与 Circle/Tazapay 的合作关系；引文编号 [1]-[8] 不变。
7. 英文 CTA 目标与中文一致：探讨具体付款走廊、币种与交易需求，走现有商务咨询入口，不承诺标准化报价或自动成交。

## 发版前仍需注意

- 本次为结构、词组与语义层面的编辑自审，不等于第二位独立英文校对已经完成；正式对外前建议做一次语言 QA。
- GitHub 文稿冻结后不可直接修改批准正文；涉及重大事实变更需回源处理并再次取得负责人确认。
- 网站当前外链可能仍有历史缓存或过时币种信息；正式上线前需要重新验证目标页面及 D-074 公开构建。
- 本轮没有实现网页、没有中英文浏览器截图、没有 360/375/390/414px 移动端 QA，也没有执行任何生产发布。
