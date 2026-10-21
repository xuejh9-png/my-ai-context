# 2026-10-21 · Issue #16：X 新稿只保留 A/B 两种格式（D-070）

- 状态：**已实现并在真实数据上执行清理**；Mac 内真人点击仍由负责人验收
- 代码：`yipex-growth` main @ **3a724a3**
- 版本：内容工厂 0.6.4 → **0.6.5**，`.app` 已重打包
- 依据：Issue #16、决策 D-070（`my-ai-context/projects/yipex/DECISIONS.md`）

---

## 1. 做了什么

| 项 | 变更 |
| --- | --- |
| `prompts/channel_x.md` | 0.4.3 → **0.5.1**：只写 A（问题解释型）/ B（问答型）；各最多一条；可为 0 条并给原因；去掉 V1/V2/V3、mechanism/data、线程硬要求；B 不许用 `Q:`/`A:` 前缀 |
| `config/distribution.json` | `variant_min/max` 2/3 → **1/2**，加 `format_note` |
| `localize.py` | 新增 `parse_x_ab()` / `validate_x_ab_structure()`；`run_x()` 改用 A/B，**零条是合法结果**（`empty_reason`），不重试凑数 |
| `qa.py` | 新增 `_content_quality()`（只对 `explain`/`answer` 生效）：指代词开头、未定义的 this/that 名词、半截话、模板升华（isn't just / not just…but / the future of / game changer / in today's / reimagine）、只有一句或过薄、问答型首句不是问句 —— 全部 **fail**（进 `FACT_CODES`），不再是 warn |
| `service.py` | X 生成遇到 0 条时返回 `{generated:0, skipped:true, reason}`，**不写任何候选**；`generate_x_insight()` 按 D-070 停用（历史 insight 仍可查看/发布） |
| `web_ui_distribution.py` | 去掉「生成无链接观点」按钮与处理；旧格式记录标「旧格式（仅历史，不再新生成）」；生成 0 条时界面如实说明原因 |

**刻意保留**：历史 `problem/question/mechanism/data/insight/thread` 记录的解析、预览、
复制、单帖发布、线程逐条发布、归档恢复全部照旧；只有**新生成**变了。

## 2. 内容质量门抓什么（不误杀）

- 硬失败：`It also …` 开头、`this payment`（该词全帖未出现）、以 `and/but/because/以连接词` 收尾、
  无句末标点、`isn't just … / not just … but …`、`the future of`、`no … tool … can fix`、
  只有一句话或不足 15 词、B 型首句不是问句。
- 放过：第二句正常代词（`… the payment … It must match …`）、`record the allocation … That allocation …`
  （词已出现）、`Read more:` 冒号收尾。
- 历史记录与旧格式候选**不做回溯判定**。

## 3. 真实数据执行（本机）

| 文章 | 归档（前 → 后） | 新候选 |
| --- | --- | --- |
| `2026-09-22_…多订单分账与自动对账` | 7 条 → `xarc-20261021T160018`，保留 0 | `explain-01-r3`（263 加权字符）、`answer-01-r3`（261），qa.ok |
| `web-stablecoin-payments-exchange-fiat-payout` | 3 条 → `xarc-20261021T160045`；随后 2 条 QA_FAILED → `xarc-20261021T160055` 等；最终 2 条 → `xarc-20261021T160100` | `explain-01-r6`（254）、`answer-01-r6`（273），qa.ok |

全库扫描：**旧格式（机制型/问题型/提问型/insight/thread）X 候选 = 0 条**，
现存 4 条全部是 A/B、`NEEDS_HUMAN_APPROVAL`、带真实追踪链接。

### 过程中发现并修掉的误判
B 稿把 `{{ARTICLE_URL}}` 写在最后一句后面（`…matching. {{ARTICLE_URL}}`），
`_post_body` 只剥"整行只有占位符"的情况，导致正文以占位符结尾 → 被误判「话没说完」，
两篇一度 QA_FAILED。已改为先剔除占位符再判，并补回归用例
`test_inline_link_token_is_not_treated_as_truncated`。

### 抽检正文（实际生成）
- A（对账篇）：`A stablecoin receipt covering three orders arrives as one balance. If no order is
  recorded at collection, the split later is a guess. Record the order when the money lands, and keep
  goods and services evidence filed by order, not by month.`
- B（兑换/下发篇）：`What is the difference between Exchange and Offramp when a business receives
  USDT? Exchange answers which currency the funds end up in. Offramp covers how on-chain assets enter
  the fiat payment chain, from trade-background review to supplier payout.`

## 4. 验证

| 项 | 结果 |
| --- | --- |
| `tests.test_distribution` | **110 项 OK**（新增 `XABFormatTests` 6 项；改写 2 项旧 insight/UI 用例） |
| `tests.test_web_website` + `test_workbench_v060` | 18 项 OK |
| 前端脚本 | `node --check` 通过 |
| 真实浏览器（Playwright + Chrome，深链接 `#dist/<job>`） | 两篇详情正常渲染（7.8k / 4.5k 字符），`data-v4-archive-plan` ×1、`data-v4-confirm-x` ×2、无线程按钮；**console/page error = 0** |
| 运行态 | 0.6.5，`/api/ping` 正常；重打包后无桌面权限弹窗 |

## 5. 遗留 / 未验证

- **未验证**：Mac App 内真人点击「打开 X 并填入文案」「我已发出」；X 网页真实发帖。
- **需人工判断**：4 条新稿的语义质量（机器只保证事实/长度/结构不越界）。
- **未验证**：第三篇文章的抽检生成未做（详见交接说明——按 D-070 只对两篇有旧稿的文章执行了归档重生成）。
- **已知边界**：历史旧格式记录仍在归档里（可恢复），界面不再新生成同类。

## 6. 回滚

- 代码：`git revert <本提交>`；或只回滚
  `git checkout <上一提交> -- yipex_factory/distribution prompts/channel_x.md config/distribution.json`。
- 数据：工作台「恢复」按钮按归档 ID 放回；归档不删除任何内容。
