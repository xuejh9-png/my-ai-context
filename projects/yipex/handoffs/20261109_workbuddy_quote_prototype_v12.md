# 报价单网页原型｜V1.2 纠偏 + §五-C 币种规则落地（2026-11-09）

> 状态：**PROTOTYPE_UPDATED / BROWSER+PDF_TESTED / DESIGN_REVIEW_PENDING**。
> 范围仅 `yipex-website` 的本地视觉原型页面；未接 CRM、未改后台 `quote-template.html` / `quote-render.mjs`、未部署、未对客外发。

## 1. 改了什么（对应 §五-B / §五-C）

文件：`yipex-v7.3/prototypes/pricing-proposal/index.html`（单文件，file:// 可直接打开）。
提交：`6b1d4b5`（分支 `feat/ai-crm-voice-intake`，已推 `xuejh9-png/yipex-website`）。

1. **标题/客户信息**：标题改为「{客户公司全称}专属报价方案」，英文副标 `Customized Quotation`；01 删除“业务类型 / 传统货物贸易”，保留客户名、报价编号、日期、有效期、联系人。
2. **多场景多服务**：去掉“一次只演示数币→法币”的限制；一份报价按 `收款服务 / 兑换服务 / 付款服务` 分组列 4–6 行。三个演示样例：纯法币多服务、含数币多服务、多币种密集；付款渠道含本地清算、SWIFT、POBO 法币下发、链上数币下发。
3. **孤立百分号根因**：旧版 `renderExample()` 无条件创建 `<small class="unit">` 并 append 到价格单元格，CSS `td .unit{display:block}` ⇒ 值为“待确认”时单位仍另起一行。新版价格单元格不再产生 `.unit` 节点（实测 `unitNodes=0`），按类型格式化：`rate` → `0.37%`、`fixed` → `USD 22 / 月`、`pending` → 只显示“待确认”。
4. **币种展示**：`旗帜/Token 图标 + ISO 代码` 直接横排，无底色、无胶囊、无边框、无阴影；EUR 用欧盟旗、USDC 用币标；收/付两栏独立渲染，空列表回退“待确认”，不跨栏复制；全部为内联 SVG，不依赖 emoji 或外网。
5. **表述边界**：对客文本 0 条「1:1 / 一比一 / 固定汇率 / 无滑点」；无 HKD/CNH/CNY/USDT、无“30+”、无内部分类/返佣/规则版本；演示数字统一挂 `DEMO` 标（0.37% / 0.42% / USD 22 / USD 47 等，均避开规则文件中的真实 bps 与固定费）。

## 2. 验证（同一份 HTML）

- 三样例 × 1440px / 390px：无横向溢出，无元素越出纸面；A4 PDF **各 1 页**；JS 错误 0；body 文本与源码全文禁语扫描 0 命中。
- 边界：22 字公司名单行完整不截断；付款币种清空时仅显示“待确认”，未复制收款币种。
- PDF 首页已渲染目检：旗帜、表格数值、页脚正常，无截断。
- 非回归（未改后台脚本）：`pricing-selftest` 71/0、`customer-intake-selftest` 90/0、`extract-selftest` 44/0。
- 证据目录（本机）：`tmp/quote-design-20261109/`（`after-*.png/pdf`、`qa-final.json`、`after-currency-zoom.png`、`after-table-zoom.png`）。

## 3. 没做的（不得当成已完成）

- Issue #14 的 `CustomerFacingQuote` 白名单模型、CRM 取数、审批门禁、飞书回传、正式 PDF 呈现层——本轮只到视觉/文案层。
- 后台 `scripts/serverless/quote-template.html` 与 `quote-render.mjs` 未改（仍存在“报价对象/规则版本/计算过程”等内部字段，需在 #14 单独处理）。
- 实体打印机与其他浏览器未验证；费率与商务条件仍待业务批准。

## 4. 回滚

`git revert 6b1d4b5`（只影响该原型文件，无生产影响）。

---

# 追加（2026-11-09 下午）｜§五-D 视觉重排：DESIGN_REVISION_DELIVERED

> 上一版 `6b1d4b5` 被判定视觉未通过（DESIGN_REVISION_REQUIRED）。本轮按 §五-D 重排版式，**同一客户、同一价格数据**已出旧/新 A4 全页对照。
> 提交：`723748d`（`feat/ai-crm-voice-intake`，已推）。文件仍是 `prototypes/pricing-proposal/index.html` 单文件。

## 5. 结构改动（换版式，不是换颜色）

| 项 | 旧版 6b1d4b5 | 新版 723748d |
| --- | --- | --- |
| 深绿页眉高度 | 175px | **105px** |
| 首个价格出现位置 | 页高 61.6% | **21.6%** |
| 报价表 | 4 列 + 分组行 + 每行 DEMO 标 | **3 列**「服务项目 / 费率·单价 / 适用条件」，计费方式作价格下方小字 |
| 章节编号 | 01–05 + 章前长横线 | 取消；改为「报价 → 币种 → 服务范围 → NOTES」 |
| 客户信息 | 独立 01 区块、两行字段 | 一行元信息（日期 / 有效期 / 联系人），客户名进标题 |
| 价格颜色 | 全绿加粗 | 统一深色半粗体、右对齐、tabular |
| 币种 | 浅绿块 + 卡片 | 裸排「旗帜/Token + ISO 代码」 |
| 服务方案 | 三行长文置前 | 压成 1–2 句，置于报价之后 |
| 免责 | 五块正文条款 | 底部 NOTES 四条 |

演示样例扩到 4 个：单服务·少币种 / 纯法币·多服务 / 含数币·多服务 / 多服务·多币种，覆盖 1 / 4 / 5 / 6 行服务与 2 / 17 / 21 / 23 个图标。

## 6. 验证

- 四类样例 1440px / 390px：无横向溢出、无元素出纸；A4 PDF 各 **1 页**；打印内容底部 642 / 909 / 980 / 1076（页高 1123）。
- 禁语扫描（1:1、一比一、固定汇率、HKD/CNH/CNY/USDT、30+、内部分类/返佣/规则版本）**0 命中**；价格单元格无孤立 `%`；“待确认”不挂单位。
- 非回归：`pricing-selftest` 71/0、`customer-intake-selftest` 90/0、`extract-selftest` 44/0（未改后台脚本）。
- 对照证据（本机）：`tmp/quote-design-20261109/compare-old-vs-new.png`（并排全页）、`old-crypto-page.pdf`、`v2-crypto-page.pdf`、`v2-*-desktop.png`、`v2-*-mobile.png`。
- 已入库（`feat/ai-crm-voice-intake`，提交 `41f53fb`）：`docs/20261109_HANDOFF.md`（施工报告）、`prototypes/pricing-proposal/sample-quote-a4.pdf`（A4 成品，GitHub 可直接预览）、页面源码同目录 `index.html`。

## 7. 未做 / 待验收

- 待负责人判设计是否通过；未通过前状态为 **DESIGN_REVIEW_PENDING**，不称视觉验收通过。
- Issue #14 的 CustomerFacingQuote 白名单、CRM 取数、审批门禁、飞书回传未做；后台 `quote-template.html` / `quote-render.mjs` 未改。
- 实体打印机、其他浏览器未验证。
- 回滚：`git revert 723748d`。
