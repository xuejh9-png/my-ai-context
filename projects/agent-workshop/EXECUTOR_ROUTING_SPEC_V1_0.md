# Agent Studio 执行器与模型路由技术规范 v1.0（2026-10-28）
> 状态：IMPLEMENTATION SPEC；此文描述目标与官方接口能力，**不是已连接的证明**。

## 1. 必须严格区分的四件事
- **Model**：实际推理模型；型号与权限按实际返回确认。
- **Execution host / Harness**：WorkBuddy、Codex、Claude Code、AionUi 内置 Agent 等，拥有各自的工具、权限、工作循环。
- **CLI / App Server / SDK / ACP**：调用某个执行系统的协议或入口；CLI 不是模型 API，CLI 也不自动赋予对桌面版的控制权限。
- **Coordinator**：可用最简单的任务调度器实现，不强制使用另一个 LLM 才能选择执行器。
目标：调用**现成 Harness**，不制造固定的“主管加三名子代理”表演流程。

## 2. 优先接入顺序与真实证据
1. **Codex**：优先尝试 App Server（`model/list`、thread/turn、审批与事件），或 `codex exec --model/-m`；实际版本与账号模型列表决定可选项；App Server 的模型 catalog 不等于账号 entitlements，必须以成功运行验证。
2. **Claude Code**：`claude -p ... --model ... --output-format stream-json` 等官方机制；会话恢复、权限、输出解析逐一测试。官方支持模型别名，但不等于任意第三方模型在同一 Claude Code 中可用。
3. **WorkBuddy**：桌面产品内部有 Auto/自定义模型选择，但**尚未验证是否可由第三方程序通过其当前桌面版账号调用、切换或继承付费额度**。单独核查 WorkBuddy 官方开放接口、可用的本地 CLI/CodeBuddy CLI、ACP、SDK 及账号/企业额度的关系；不可把 CodeBuddy CLI 就断言等同于 WorkBuddy 桌面版。如不支持，Adapter 标记 NOT_SUPPORTED，不准模拟调用。
4. **AionUi**：若有稳定的现成 ACP/CLI 桥与会话管理可复用则先试验；优先 Adapter，不为引入它重写已有程序。技术栈选择要以真实 E2E、维护成本和许可为依据。

参考官方资料（由执行者再核对本机版本）：
- Codex: https://learn.chatgpt.com/docs/app-server ; https://learn.chatgpt.com/docs/developer-commands
- Claude Code: https://code.claude.com/docs/en/cli-reference
- WorkBuddy model: https://www.workbuddy.ai/docs/zh/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Model
- CodeBuddy CLI（产品可能不同）: https://www.codebuddy.ai/docs/cli/cli-reference
- AionUi ACP: https://github.com/iOfficeAI/AionUi/wiki/ACP-Setup

## 3. Adapter 能力合约（必须在实际代码里实现；具体字段可调整）
```text
probe() -> {installed, authenticated, version, reachable, evidence, limitation}
listModels() -> [{id, displayName, verifiedAvailable, reasoningOptions, source}]
start({workspaceId, task, engineId, modelId|null, permissionPolicy, workingDir, contextManifest}) -> {runId, nativeSessionId, events}
resume(runId), cancel(runId), health(), readUsage(runId)
```
- 可选特性（capabilities）必须基于真实检测：model_selection、resume、stream、approval、file_access、cost_metering、isolated_review、context_restore。
- 不能支持的特性返回明确的 `UNSUPPORTED`，不能吞掉参数或默默回退；不返回金额则界面显示「未知」，估算须清楚标明。
- 模型选择状态持久化范围：workspace 默认值 / 本次任务覆盖 / 审核者覆盖；更新记录请求值、实际执行值、来源与失败原因。
- 关键区别：切换「执行器」不等于切换「模型」；两个下拉分离且依赖各自的能力映射。不要显示无权使用的模型作为可用项。

## 4. 协作/交接的最小编排
- 用户任务→Coordinator 判断简单任务直接执行或拆出协作/审核步骤→选择宿主→Adapter 真实启动→结构化事件→成果→（若触发）独立审核→汇总给用户。
- 默认可设置“WorkBuddy 优先施工、Codex 审核、Claude 按需”，但仅对**实际探测为可用**的执行器启用；不可用时不伪装开工，允许用户手动选备用执行器。
- 至少支持顺序执行、一次独立审核、失败重试和手动继续；第一期不开发复杂递归、自主无上限组队、可视化 SOP 画布。
- 用工作目录、文件 manifest、Git SHA、任务目标、必要工具权限和审查清单实现**可控的共享上下文**；不同 Harness 的私有聊天状态不可能自动合并。
- 审核默认新会话与隔离工作树/只读副本，只注入需求、规范、原始素材、修改 diff、测试证据；不得注入施工者完整内部对话或直接让审核者复述施工者的自评。
- 并行写同一项目必须隔离 worktree；后手接力须检查 Git 状态、远端 HEAD、前一轮差异和 handoff。

## 5. 事件与状态管理
- 真实运行记录最少含：runId、workspaceId、engineId、requestedModel、actualModel（如可得）、nativeSessionId、start/end、状态、审批记录、工作目录、输出路径、错误、审查结果。
- 状态：queued → running → completed / failed / cancelled；运行中可 waiting_approval / waiting_engine / reviewing。离线重连后服务端重新读取真实状态，不能仅凭前端倒计时。
- 尽量复用提供方的事件流；若采用统一 SSE，应有重连同步及重复事件去重；重启后关键状态仍可恢复。
- 权限：Shell、删除文件、跨工作区读取、对外联网/发送、Git push、生产发布均区分；本地 CLI 的危险跳过审批参数不得成为默认。
- 安全：密钥存系统凭据或安全配置，不写 GitHub、前端、日志、聊天。CLI 命令参数不能用不可信输入直接做 shell 拼接；路径限制与命令授权必须由后端执行。
- 取消并不等于已回滚；不得静默重试具有写副作用的任务。超时和断网必须可观察。

## 6. P0 验证关卡
T01 读取本机执行器版本与可用模型（至少 Codex 与 Claude Code之一真实可用）；T02 从 GUI 手动切模型，后端实际使用对应模型且有证据；T03 指定不同执行器进行两次独立任务；T04 WorkBuddy→Codex 施工/独审只有实证支持才算完成，否则明确 BLOCKED 并选择实际可用的替代组合；T05 断连/取消/权限拒绝/失败重试；T06 重启可恢复任务记录；T07 审核与施工会话隔离；T08 移动/窄屏及无障碍；T09 真正文件输出、预览与验证；T10 用量显示数据来源。
每次测试记录实际执行器版本、命令/请求（脱敏）、结果、Git SHA；不能把一个模拟多角色模型当作跨 Harness 协作。
