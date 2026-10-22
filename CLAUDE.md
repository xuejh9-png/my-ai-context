@AGENTS.md

# Claude Code — AI Context Hub 接入入口

本文件只负责 Claude Code 的**入口与导航**，不另建一套项目规则、决策、记忆或审查标准。仓库根 `AGENTS.md` 与已批准的项目文件才是权威；有冲突时按 `AGENTS.md` 的来源优先级处理。不要把 Claude 的自动记忆或对话推断直接写进已批准决策。

## 开始工作

1. 确认当前仓库为私有 `xuejh9-png/my-ai-context`，在有授权的本机/云端工作区内运行 `git pull --ff-only`，记录**实际读取到的完整 Context Hub commit SHA**。若无法拉取或发现未解决冲突，标记 `STALE / BLOCKED`，不得假装已读取最新上下文。
2. 只读取与任务相关的项目目录：
   - YiPex：`projects/yipex/PROJECT_CONTEXT.md`、`DECISIONS.md`、`CURRENT_STATUS.md`、`AGENTS.md` 和相关最新 `handoffs/`；
   - Investment OS：`projects/investment-os/` 中的对应项目资料。
3. 工程代码与本 Context Hub **不是同一个仓库**。涉及官网或增长系统实现时，在权限获准且任务明确授权后，再进入 `xuejh9-png/yipex-website` 或 `xuejh9-png/yipex-growth`；遵守该代码仓库的 `AGENTS.md`、锁定正文与测试约束。不能凭上下文资料声称本机项目已检查。
4. 任务完成后按仓库根 `SYNC_PROTOCOL.md` 追加独立 handoff。必须写真实测试、被测源码 SHA、未完成事项、回滚步骤；没跑就写 `NOT VERIFIED`，没有部署就写 `NOT_DEPLOYED`。不要覆盖其他 Agent 的 handoff。
5. 私有仓库权限与模型调用权限是**两件不同的事**：Claude Code 可以调用模型，不代表 Claude 已拥有本仓库读写权限。先做只读拉取测试，再经本任务授权做最小写入测试；没有真实验证不宣称接入成功。

## 安全与适用范围

- 不把 API Key、第三方中转站密钥、GitHub 令牌、客户/CRM 原始数据上传仓库、Issue、PR、日志或聊天。
- 不自动申请或扩大访问权限，不自动发布 YiPex 生产网站；保留现行审批流程。
- Claude、Codex、WorkBuddy、ChatGPT 均遵守同一份已发布业务决策和版本追溯机制；不要因为换模型而改变工程范围。
- 本文件只声明 Claude Code 如何**使用现有 Context Hub**，不声明 Claude Code、CC-Switch 或第三方模型服务已在用户 Mac 上安装、可用或获得授权。

## 一次性接入验证

首次在实际 Claude Code 环境中运行时，记录脱敏证据：能读取本 `CLAUDE.md` 与 `AGENTS.md`；能从私有仓库拉取最新提交并正确指出 YiPex 权威决策文件路径；能够在获准的测试范围中创建、提交并推送一个不含敏感信息的追加式 handoff（或明确报权限阻塞）。三项未全部验收不得标记 `VERIFIED`。
