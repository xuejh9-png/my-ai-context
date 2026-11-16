# 2026-11-16｜Circle CPN 中文 V1 独立二审（DeepSeek）

**交接状态：** `INDEPENDENT_REVIEWED / REVISION_REQUIRED / USER_APPROVAL_PENDING / NOT_DEPLOYED`。

## 1. 做了什么

按 `04_DeepSeek_Independent_Review_Package.md` 的四类强制检查（事实数字 / 机制 / 商业论证 / 对外边界），对 `2026-11-16-circle-cpn-last-mile/01_Article_ZH_V1_SELF_REVIEWED.md`（5,058 汉字）执行独立二审，产出 `05_DeepSeek_Independent_Review_ZH_V1.md`。

**结论：`REVISION_REQUIRED`，不是 `FACT_BLOCKED`。** 关键数字、日期、口径限定与机制描述逐项回访一手来源后**全部一致**；问题集中在引用转述完整度、论证闭合与对外口径，不需重写结构。

## 2. 提交

| 文件 | 动作 | 提交 SHA | Blob SHA |
| --- | --- | --- | --- |
| [二审意见](../articles/2026-11-16-circle-cpn-last-mile/05_DeepSeek_Independent_Review_ZH_V1.md) | 新增 | `b17f5ce` | `465ec71` |
| [单篇 README](../articles/2026-11-16-circle-cpn-last-mile/README.md) | 状态改为已二审 | `b17f5ce` | `fb812cd` |
| [文章总索引](../articles/README.md) | 状态改为 `REVISION_REQUIRED` | `b17f5ce` | `1df16bd` |

提交：`b17f5ce82f062bf1b4d1bedbf5df27d7f981232a`（main）。

## 3. 审出的问题（详见正文文件）

**P1（5 项）**
1. 末段 YiPex 自述写“资金管理”，`02_Evidence_Pack.md` F08 原文是“分账”——唯一的公司对外自述，口径必须先定。
2. BIS WP1385 的“价格优势来自资本管制扭曲、而非技术本身”被弱化成“受资本流动限制影响”，结论强度被削。
3. 成本对照物默认成银行电汇，未交代 BIS 同文显示 fintech MTO 已把基准压低；修订须同时加“BIS 样本以汇款为主、不能外推到 B2B 大额”的限定，否则会引新错。
4. 六章标题讲“最后一公里正在重新定价”，全文却没有价格锚：Circle 为 Tazapay 付的是 **4 亿美元 A 类普通股**（出处为 Q3 电话会与演示稿，不在 9-08 公告正文，引用应挂 [1]）。
5. 五章“通道易替代 / 履约是壁垒”的二分法与四章自述矛盾（Tazapay 的价值正是建立在本地通道之上的履约能力），需补限定。

**P2（7 项）**：Tazapay 数据缺 2026-07-31 截止日；“累计注册”应为期末 enrolled 且四类产品枚举查无公开依据；Arc 缺位（CPN 已上 Arc 主网并以其为首选结算层）；“已开始收费”易读成此前免费（CPN 自始有基点费用）；结尾章与前文重复；标题设问无直答；可选引入 CPN 公开费率结构。

## 4. 可复核的证据

回访的一手来源（均为官方页面，非二手转述）：

- Circle Q3 2026 财报电话会与 SEC 新闻稿（`$41.3B in annualized TPV`、`205 enrolled`、`$400 million in Class A common stock`）
- CPN 参与指南（OFI/BFI 职责、RFQ、Travel Rule 加密消息、CTS 不持资金、无卡式拒付）
- CPN Managed Payments 发布稿 2026-04-08（仅法币端操作、CIF 持牌主体）
- Tazapay 收购公告 2026-09-08（250 亿/60+/100+/60%，脚注截至 2026-07-31，MAS 审批）
- BIS WP1385 官方页面（Findings 三条原文）
- Circle HIFI 案例页（1 亿美元 CPN 口径；脚注 1 确有 CTS 声明）

**两处作者做对的地方，已在意见中确认，不要求改：** HIFI 案例只取 CPN 口径的 1 亿美元、没有混入同页“超 5 亿美元 USDC 全平台处理量”；“HIFI 案例法律说明”这一引用归属经核实真实存在。

## 5. 未做 / 未验证

- 未改正文、未生成 V1.1、未英文本地化、未 SEO/GEO、未视觉、未部署。
- 未运行网站构建或浏览器 QA（本轮对象仅为仓库内 Markdown）。
- 205 家所覆盖四类 CPN 产品的枚举，在电话会文字稿、SEC 稿、演示稿可见文本中均未定位到；已标为证据缺口，需 ChatGPT 裁决删除或补脚注。

## 6. 回滚

对 `b17f5ce` 做普通 `git revert`（三个文件均为新增或状态行修改，无冲突风险）。禁止强推。无生产部署，无生产回滚动作。

## 7. 下一步

ChatGPT 逐项裁决 → 中文 V1.1 → 负责人批准中文源正文。**同一队列仍有 SoFiUSD 与 Circle Tazapay 两篇标注 `DEEPSEEK_REVIEW_PENDING`，本轮未涉及。**
