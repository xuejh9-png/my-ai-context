# 2026-11-11｜报价单：原型费率卡已撤销；真正在用的是 main 上的「报价单 1.0」

> **状态：本文件原先记录的「费率卡 + 出单器」已作废**（代码仓库 `43a2031` 撤销）。
> 原因：那套东西建在旧版式副本上（分支落后 main 23 个提交），而 main 上早有完整引擎，
> 属重复实现。证据留在 `yipex网页设计/tmp/quote-card-20261111/`，源码在 git 历史（`514fcf0`、`26f19c9`）。

## 真正在用的报价单 1.0（`yipex-website` **main**）

| 文件 | 作用 |
| --- | --- |
| `scripts/serverless/quote-template.html` | 对客唯一版式（A4 一页，白底页眉，价格数字金色 `#8b6a30` / 10.7pt） |
| `scripts/serverless/quote-view.mjs` | 平台 × 报价身份 → 列哪些服务、每行出什么费率；含 `editableRates()` 与 `applyRateOverrides()` |
| `scripts/serverless/pricing-rules.json` | 费率与固定费数据（bps 整数，0.01% = 1） |
| `scripts/serverless/quote-customer.mjs` | 客户名 → CRM 匹配 → 填平台/月量 → **填费率卡** |
| `scripts/serverless/quote-delivery.mjs` | 渲染 → 打印 A4 → 传飞书 → 私聊 |
| `scripts/serverless/QUOTE-1.0.md` | 定版说明（不对外） |
| `prototypes/pricing-1.0/01–04-*.html/pdf/png` | 四份成品样张（深色页眉 Dark Field 版） |

### 负责人 11:12 的口径，引擎里早就实现了

- 只有价差类（百分比）能由销售填：**数币 2 项（快捷出金、Offramp）、法币 2 项（海外付款、结汇）**；
- **固定通道费（USD 20/30/40/15/5、免费）一律照价目表，不允许改**；
- 人手填过的费率会变成「单一费率」，行内不再出现「月累计 ≤300 万」这类档位痕迹。

### 引擎自测（2026-11-11 本机实跑，main 提取副本）

`quote-view-selftest 69/0` · `quote-customer-selftest 81/0` · `quote-delivery-selftest 51/0` · `pricing-selftest 71/0`
—— 合计 272 项断言通过。其中明确断言「平台/金额齐了也先发填费率卡，不直接出单」。

## ⚠️ 发现的不一致（待负责人定）

**核实方法**：从 main 提取 `scripts/serverless/`，用线上真实路径 `buildView()`（`lead-endpoint.mjs` 用的就是它）
按「填 0.20%」渲染，再把可见文本与 `prototypes/pricing-1.0/01-数币-普通客户.html` 逐行比对。

**结果：正文逐行一致**（7 项服务、费率、适用条件、币种、条款全对得上），**唯一差别是页眉**：

- 四份**样张**已是深色页眉（Brand Night、白 logo、绿色轨迹线），由 PR #16 `62714e2` 只改了样张的 html/pdf/png；
- **真正出单用的 `quote-template.html` 仍是白底、logo 原色**（`.cls-1{fill:#8fd629}`）；
- `QUOTE-1.0.md` 的「视觉标准」也写「白底、无深色色带、logo 原色」。

→ **客户现在收到的单子是白底版，负责人看到的最新样张是深色版。** 两者必须定一个。

**一个容易踩的坑**：`quote-render.mjs` 里的 `viewFromQuote()` 是 `@deprecated` 旧路径，
用它渲染会在「适用条件」里印出「命中档位：300–500 万美元」这类内部档位痕迹，且 notes 为空。
线上走的是 `quote-view.mjs` 的 `buildView()` —— 校验报价输出时必须用这条路径。
（本文件第一版曾据旧路径误判为「引擎出单带档位泄漏」，已更正。）


## 真实客户出单仍被挡

`quote-delivery.mjs` 自述：本期只发**合成演示客户**；真实客户取数、费率批准、审批白名单属 Issue #14，未获批前不得把演示数字当对客报价。

## 本轮操作失误（记录，防复犯）

撤销重复实现时用了 `git reset --hard`，把一个**未提交**的 `README.md` 改动一起抹掉了（HEAD 与 main 的 README 内容一致，影响面小但确属不可逆）。
同一操作还恢复了一个未提交的删除（`docs/brand/YiPex_VI_Brand_Guidelines_V1.0.md`）。
**以后清场只用 `git rm`/`git checkout <commit> -- <path>`，不许 `reset --hard`。**
