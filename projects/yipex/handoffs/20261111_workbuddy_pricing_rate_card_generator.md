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

---

## 11:38 实施｜深色页眉落到出单模板（负责人当场答「要」）

**提交**：`yipex-website` `d85f4f1`（已在 **main**；分支 `design/pricing-dark-template` 同点）。

### 改了什么

1. `scripts/serverless/quote-template.html` 页眉改为 VI Dark Field：`#0D2119`→`#143427` 112° 渐变、满幅出血（负边距）、字标反白、右上 `PRICING PROPOSAL` 浅色 `#E5F0DD` + 品牌绿点、叠加 orbital 图形层（`class="header-field"`）。表格、价格、条款一字未改。
2. 四份样张改用 `buildView()` 按同一份数据重新导出（html/pdf/png），**与新模板渲染 4/4 逐字节一致**；PDF 各 1 页；PNG 1157×1638。
3. **补回字标 `aria-label="YiPex" role="img"`**：PR #16 的样张把它丢了，原有断言「左上角是官方图形商标」当场失败——不是放宽断言，是修回标记。
4. `quote-view-selftest.mjs` 新增 5 条页眉断言（图形层 / `#0D2119` / 反白 / 浅色标题+绿点 / 不再出现 `#7f8a83`）。
5. 文档：`QUOTE-1.0.md` 视觉标准改为深色口径，并补「样张必须能由模板逐字节复现」的判定办法；`quote-template.md` 同步；顺手修正 `QUOTE-1.0.md` 里指向不存在的 `prototypes/pricing-1.0/index.html`。

### 验证

- 四套自测：`74 + 81 + 51 + 71 = 277` 项，0 失败。
- 样张一致性：4/4 逐字节（`buildView()` + 模板 == 仓库里的 html）。
- 版面：四份 PDF 均 1 页；PNG 目检页眉/表格/条款/页脚完整。

### 边界

- 本地工作副本 `/Users/c0437/Desktop/yipex网页设计/yipex-v7.3` 仍在 `feat/ai-crm-voice-intake`（落后 main），打开本地 `prototypes/pricing-1.0` 看到的还是**白底旧样张**；要看得切到 main。
- 真实客户出单仍受 Issue #14 约束（只发合成演示客户）。

---

## 11:50 报价单去「有效期」+ 加「测试报价单」卡（负责人：新版就是正式版）

**提交**：`yipex-website` `394372f`（去有效期）、`6b225b9`（测试卡）、`caf0d1e`（定版说明补充），均已在 **main**。

### 去有效期（端到端，不留死参数）

模板元信息行、双语 COPY、`buildView`、`viewFromQuote`、`renderViewHtml`、`lead-endpoint` 调用全部删除 `valid_until`；`.metadata .valid` 配色一并清掉。NOTES 里「有效期…须商务确认」属条款原文，保留。
新增 2 条断言：元信息不再有该栏、只剩编号与日期两项。

### 测试卡（四条路径一键出单）

- 触发：私聊发「测试报价单 / 报价单测试」，或菜单事件 `quote_test` / `test_quote`（菜单需管理员在飞书后台配）。
- 卡上四个按钮：数币普通 / 数币渠道 / 法币普通 / 法币渠道；点击按该路径**完整出单**（7 / 6 项），发到点按钮的人私聊。
- 客户名「示例客户（测试）」、月量 350 万命中单档、费率取规则表默认；渲染/打印/上传/发送全走 `deliverQuoteFile`，没有第二条链路。
- 卡片动作门禁放行 `quote_test`；自测新增 7 项。

### 验证

- 自测 5 套：76 + 81 + 58 + 71 + 26 = **312 项 / 0 失败**。
- 四份样张按新模板重出（html/pdf/png），**4/4 逐字节一致**，PDF 各 1 页，PNG 1157×1638。

### 上线包（SSM）

- 目录：`.workbuddy/ops/20261111-报价单去有效期与测试卡/`；`python3 build.py`（源＝`/tmp/q2` 的 main 工作树）产出 tgz + `安装-短命令.sh`。
- 包：`s3://pro-aws-hk-yipex-s3/website/_deploy/yipex-quote-a143b8c7e75e5b07.tgz`，sha256 `a143b8c7…74672`，17 个运行文件，112952 字节，预签名 1 小时。
- 脚本：下载 → sha 校验 → 整目录备份 → 落文件 → `node --check`（失败自动回滚）→ 重启 → `/api/health`。
- **部署仍需负责人在 SSM 里粘一次**（我没有他那台机器的会话）。

### 还没做／待确认

- 飞书后台的「测试报价单」菜单项要管理员配（事件 ID `quote_test`）；不配也能用文字口令。
- 真实客户报价仍受 Issue #14 约束。

### 11:57 已上线（SSM 实跑）

负责人在 SSM 粘贴短命令后跑完七步：`服务 active`、`health {"ok":true,"service":"yipex-lead-endpoint",...}`。
备份 `/opt/yipex/yipex-v7.3/scripts/serverless.bak-20261111035717`，回滚命令已打印。
`health.sla.stale:true`（ageMinutes 37302）是 2026-10-16 起关闭巡检的预期状态，不是故障。
当前线上：报价单无「有效期」、深色页眉、填费率卡只问两项百分比、新增「测试报价单」测试卡（文字口令 + 菜单事件 `quote_test`）。

### 14:00 纠正：撤掉测试卡，选客户即出费率卡

负责人指出：**选了客户系统就该知道他是哪种客户**（平台/身份读 CRM），费率个性化由销售填；四按钮测试卡等于让销售替系统判断，方向错了。

- `c59eb52`：门禁 `if (!platform || !volumeUsd)` → `if (!platform)`；金额只用来算默认档，不再是前提；费率卡没金额时不显示「月交易额」行。
- 删除 `QUOTE_TEST_*` / `buildQuoteTestCard` / 菜单与口令分支 / `handleQuoteTest` 及对应自测。
- 新流程：点「发送报价单」→ 输入客户名 → 直接「填费率」卡（数币 2 项 / 法币 2 项）→ 出 PDF。
- 自测 307 项 / 0 失败；上线包 `38ae7e84568246d0`（111780 字节）。

### 14:10 两张卡合并成一张（`41a00dc`）

负责人要求「选完客户只弹一张卡，填完直接出报价单」。

- `buildQuoteRateCard` 增 `groups` 模式：平台判断不出来时，卡内自带平台下拉 + 两组费率（标签带「数币平台 · 」前缀），选哪组填哪组；按钮 `value.platform` 留空，提交时优先读 `form_value.platform`。
- 能判断平台的客户仍是两个输入框；「补全报价信息」卡不再主动发出（`QUOTE_FILL_ACTION` handler 保留以兼容聊天里的老卡）。
- 月交易额彻底不在卡上（记录里有金额只用它算默认档）。
- 自测 312 项 / 0 失败；上线包 `a23ab009f198f054`（112355 字节）。

### 14:36 定版（负责人验收通过）

- main `6d6952f`；tag **`quote-1.0-freeze-20261111`**；`QUOTE-1.0.md` 增「版本冻结」节（改版先改它再改代码）。
- 线上部署包 `yipex-quote-9f949ef884f83357.tgz`，与 main 的 17 个运行文件逐字节一致（17/0 实测）。
- 当前线上行为：点「发送报价单」→ 输入客户名 → 一张「填费率」卡（数币 2 项 / 法币 2 项；平台判断不出来时同卡多一个平台下拉；月交易额按**万美元**填、可留空）→ PDF（无有效期、深色页眉）。
- 自测 319 项 / 0 失败；临时分支 `design/pricing-dark-template`、`design/quote-no-validity` 已删除。
