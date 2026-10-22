# 执行任务｜将已购第三方 API 的 Claude Opus 5.5 接入 Codex 与 WorkBuddy

> 发布：ChatGPT，2026-10-22；执行者：有本机权限的 Codex、WorkBuddy。**状态：PROPOSED / NOT EXECUTED。**
> 本任务属于跨工具的个人本机环境配置，**不是 YiPex / Investment OS 业务代码开发**。
> **Context revision pinned（任务编写时远端读取）**：`1befb77d8f725077da764a2d05a0ef987b964650`。
> 执行时各自先 `git pull --ff-only`，记录自己实际读到的最新 SHA；失败按仓库 AGENTS.md 报 STALE/BLOCKED。

## 0. 目标、责任与成功标准

用户已购买第三方模型 API Key，希望 **Codex、WorkBuddy 两个已有 Agent 客户端分别使用 Claude Opus 5.5**。请你们**自行完成本机环境检查、接入、低成本功能实测、可逆验收与同步**，不要把教程重述给用户让他手配。

- 官方 Claude API 模型 ID：`claude-opus-5-5`（2026-10-22 核对）。**但中转站可能提供自己的别名**，务必向该站查询已授权模型列表 / 实际调用反馈，不能仅根据 UI 显示名称断言真实模型。
- 用户提供的中转站教程地址：`https://api.aishop520.com/v1`（来自《小猫中转站使用教程》第 7 页）；具体 Claude 可用端点、认证头、模型分组与模型 ID **由执行者使用本机已购账号验证**，不要未经测试假定其支持 Anthropic Messages、OpenAI Responses 或 Chat Completions 的任意一种。
- **合格标准**：在同一台授权电脑上分别完成 Codex 与 WorkBuddy 的（1）能选择 Opus 5.5（或供应商可核验的相应模型 ID），（2）实际对话成功，（3）实际 Agent 工具调用成功（在无敏感信息的临时测试目录里创建、读取、修改一个文件），（4）能恢复原先可用模型和登录方式，（5）有脱敏证据与独立复核。若有一项失败，单独标记 BLOCKED / REPORTED_UNVERIFIED，不得报“都配好了”。
- **不要**把“CC-Switch 已安装”“聊天成功”“界面显示 Opus 5.5”误报成“两个 Harness 都可稳定执行”。

## 1. 全局规则：执行前必须做

1. 开工读本仓库 `AGENTS.md`、`SYNC_PROTOCOL.md` 与本任务全文；先同步远端、记录 SHA；遵守 VERIFIED / REPORTED_UNVERIFIED / PROPOSED / BLOCKED。
2. **检查现状而非重复安装**：定位正在运行的客户端、Codex CLI / 桌面版、WorkBuddy 版本、CC-Switch 是否存在及版本；扫描系统安装清单、程序目录、可执行文件、现有本地配置。可能**另一个 Agent 刚下载/安装完 CC-Switch**：在任何下载、安装、改动之前**重新检查一次**。已安装且兼容即复用，禁止重复安装或抢改；若只有下载包未安装，确认来源、版本及是否正在安装。
3. 任务涉及密钥与认证，按 `AGENTS.md` 归类 **HIGH / REVIEW_REQUIRED**。双方互相独立审查各自最终接入证据；若没有可用独立复核者，记 `REVIEW_BLOCKED`，不得声称最终通过。
4. 修改配置前，记录路径、版本、文件是否存在、原模型/登录方式，并在**本机私有位置**备份必要配置（私有备份可能含凭据，限制读权限，绝不进 Git）。不要影响已有订阅或官方登录，不擅自覆盖 `auth.json`、其它 Provider/MCP、业务配置；变动应局部、可回滚。
5. **密钥安全硬约束**：API Key、Session/Cookie、认证请求头、账户余额详情、完整日志、可能含 Key 的配置文件或截图 **一律不得进入 GitHub、handoff、聊天消息、命令行历史、CI 日志、PR、Issue**。若本机已有用户授权可访问的密钥，可本地使用；否则仅在本机 GUI/安全输入通道请求用户自行填写，**不要要求用户把 Key 发到 GitHub/聊天里**。禁用 shell echo key、调试 HTTP 全量报文、包含 secret 的 URL。
6. 最先使用一个全新、无任何公司/投资/客户数据的临时测试目录；**禁止读取或上传 YiPex 私有源码、CRM、投资账户等敏感信息**；不改任何业务代码仓库、不调整全局代理/VPN 或防火墙策略，不安装来源不明的软件。
7. 不要伪装官方客户端身份绕过供应商限制；如中转站只允许某指定客户端或违反其协议，记录兼容性限制并停止，而不是改 User-Agent 冒充。
8. 使用用户允许的极小测试用量，避免长上下文、大量循环或并发压测。先确认计费倍率或上限；无法确认计费则只做配置检查、报告用户需要确认的信息。

## 2. WorkBuddy 执行分工（主责 WorkBuddy）

A. 优先负责**共享本机的 CC-Switch 安装状态检查**，记录“未安装 / 已下载待安装 / 已安装版本 / 正在安装”。若确实需要 CC-Switch 支持 Codex，且检查确认不存在，才从 `https://github.com/farion1231/cc-switch/releases` 获取与 OS/架构匹配的正式版，优先稳定版并核对发布来源、系统要求、可用签名/校验和。**若 Codex 已安装可复用的 CC-Switch，直接复用**。安装前后通知 Codex 确认真实状态；不得通过删目录、覆盖配置解决版本冲突。

B. **WorkBuddy 自身优先用其官方“设置 → 模型 → 自定义 API”入口配置**（腾讯官方说明该入口可接第三方模型）。WorkBuddy 不在 CC-Switch 目前明确的主要直接托管客户端列表内，**不能假定点了 CC-Switch 的“启用”就给 WorkBuddy 生效**。若该版本缺 GUI，先查该版本官方有效的配置路径与格式、备份后最小改动；不要把 WorkBuddy 和 CodeBuddy Code 的 `models.json` 路径当成绝对相同。

C. 确定该中转站到底提供哪一种可用协议：WorkBuddy 若需 OpenAI Chat Completions，应实际验证 `/v1/chat/completions` 与 Opus 5.5 是否相容、工具调用是否可用；不要直接把 `/v1/messages` 当成 OpenAI 接口。若仅有 Anthropic Messages，先核对 WorkBuddy 当前版本是否原生支持或是否存在正式可用的安全转换方案；不支持就报 BLOCKED，**不得擅自编造兼容性**。

D. 为 Opus 5.5 新增一个**独立的自定义 Provider/模型选项**，保留原 WorkBuddy 模型与登录方式。配置实际使用的供应商模型 ID，低成本验证流式文本与一次工具调用；核对工作结果、文件 diff、错误、请求记录和可回退路径（记录脱敏证据）。

## 3. Codex 执行分工（主责 Codex）

A. 开工与真正配置前分别检查一次 CC-Switch、Codex 安装状态，**不要因为任务文档里出现 CC-Switch 就直接重复下载/安装**。先与 WorkBuddy 本机环境结果核对。若 WorkBuddy 已完成安装或正在安装，不要碰安装器；已存在版本低于 3.17.0 且要用 Anthropic 转换功能时，先确认更新兼容、备份现有配置，再协调升级。

B. 识别中转站提供的协议和可用模型：
- **Anthropic Messages（`/v1/messages`）上游**：按 CC-Switch 官方“通过 CC Switch 在 Codex 中使用 Claude 模型”指南操作：Codex 页签新增供应商、真实 Key 仅留本机 CC-Switch、设置实际模型 ID、`上游格式 = Anthropic Messages`，开启**本机路由与 Codex 接管**后启用 Provider；预期 Codex 对本地的 `/v1/responses` 请求由路由转换并转发；路由版本要求 **CC-Switch ≥3.17.0**。按中转文档确认认证头；不允许以身份伪装绕过限制。
- **OpenAI Responses（`/v1/responses`）上游**：若实际可用，可按当前 CC-Switch / Codex 官方格式走原生 Responses 自定义 Provider，**不必强行转换**。
- **只有 Chat Completions（`/v1/chat/completions`）**：先确认当前 CC-Switch 正式文档支持的上游格式路由，再按文档配置；如果路由能力不满足，就报告 BLOCKED；不能只把站点 `/v1` 填进 Codex 并假设它懂 Claude 协议。
- 若第三方明确不允许在 Codex 客户端用某密钥，直接记录限制；不得规避。

C. 保存原 Codex 登录 / 模型配置，在本机私有备份；不要清除其它模型、会话或 MCP。更改后**重启 Codex 进程/终端会话**以加载配置。验证模型 ID 实际发送正确、路由已启动、一次简短对话与一次对无敏感数据临时文件的工具调用确实成功；核对返回状态、工具调用结果、被扣费的模型名（供应商声称）与耗量。**中转站返回的名字不等于独立证明底层模型真实**。

## 4. 两 Agent 协作 / 验收矩阵

先执行各自盘点与**各自配置**，两者不能同时覆盖 CC-Switch 共享配置。WorkBuddy 优先管理安装器；Codex 只管理 Codex 的路由/Provider；WorkBuddy 自己管理 WorkBuddy 的自定义模型。重复检查以支持一个 Agent 已完成安装的情况。任务成功需要填写下面实际结果（空白不能填 PASS）：

| 检查项 | Codex | WorkBuddy |
| --- | --- | --- |
| App / CLI 与版本实测 | 待填 | 待填 |
| CC-Switch 版本 / 安装状态（是否复用） | 待填 | 待填 |
| Provider 端点协议（脱敏） | 待填 | 待填 |
| 模型 ID、返回模型与供应商分组（非真实性承诺） | 待填 | 待填 |
| 一次真实普通对话（命令、结果） | 待填 | 待填 |
| 一次 Agent 工具调用 + 临时文件 diff | 待填 | 待填 |
| 失败/错误分类与可重复步骤（不含 Key） | 待填 | 待填 |
| 费用/额度增量（可核实才填） | 待填 | 待填 |
| 原配置备份路径（只记录安全的路径，不记录内容）+ 回滚实测 | 待填 | 待填 |
| 对方独立审查及 REVIEWED / REVIEW_BLOCKED | 待填 | 待填 |

**反误报**：安装包存在 ≠ 已安装；CC-Switch 显示 Provider ≠ 运行时生效；文本对话成功 ≠ Agent 工具可用；模型下拉框显示 `Opus 5.5` ≠ 第三方确实调用官方 Opus 5.5；两个都配置过 ≠ 两个都经独立审查。失败按 **环境/权限 → 版本 → 认证 → 协议 → 模型 ID/供应商分组 → 路由 → 客户端加载 → 工具调用** 定位，避免不断盲改重试。

## 5. 交付物（必须做到，或明确阻塞）

1. 本机配置完成且独立复核后，两个工具分别产出 **新建且不覆盖他人** 的 `handoffs/2026-10-22-<agent>-opus55-local-config.md`（同名冲突时追加精确时间或序号）；写入执行时的 **Context revision pinned**、状态、工具版本、无敏感信息的命令及真实测试输出、未解决问题、回滚方法、是否有独立审查与审查证据。
2. 如一方先完工，把自己的脱敏报告同步到 GitHub，另一方**pull 后再继续**，避免重复安装及配置冲突。
3. 只有当两边均经独立验证、能够实际工作时才对用户报 **BOTH VERIFIED**；一边失败报 **PARTIAL / BLOCKED**，不能用“另一个能用”代替。
4. 本次仅修改**本机工具连接设置和本仓库中新建 handoff**；**不得触碰** YiPex、Investment OS 或其它业务项目的文件、密钥、发布/部署。
5. 最终以中文向用户简报：做了什么、已验证什么、谁审查、费用范围、主要风险与一个明确的回滚入口。用户无需学习或手动编写配置文件；**仅在确实没有办法安全取得其已购 API Key 时，让用户通过本机安全输入完成一次密钥提供**。

## 参考链接（执行前查当前文档，不照抄旧版 PDF 的 3.16.0 示例）

- CC-Switch 官方版本与安装：https://github.com/farion1231/cc-switch/releases
- CC-Switch 官方 Codex ← Anthropic Messages 路由：https://github.com/farion1231/cc-switch/blob/main/docs/guides/codex-claude-routing-guide-zh.md
- CC-Switch Codex 配置说明：https://github.com/farion1231/cc-switch/blob/main/docs/user-manual/en/2-providers/2.1-add.md
- 腾讯 WorkBuddy 官方模型配置：https://cloud.tencent.cn/document/product/1831/134445
- Anthropic Opus 5.5 官方模型 ID：https://platform.claude.com/docs/zh-CN/models/opus-5-5/overview

**发起授权范围**：用户明确授权 Codex 和 WorkBuddy在其有权限的本地环境中为自己配置“已购 API Key + Opus 5.5”并检查 CC-Switch；未授权向任何共享仓库提交密钥，未授权以规避服务限制的手段获取能力。
