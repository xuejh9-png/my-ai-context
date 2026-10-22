# Claude Code 接入 Context Hub — ChatGPT 初始入口交接

- 日期：2026-10-22
- 主体：ChatGPT 通过已连接的 GitHub 权限执行
- 任务：应负责人要求，为私有 `my-ai-context` 增加 Claude Code 的上下文入口，不创建第二份业务决策。
- Context revision pinned（变更前实际观测 main）：`fbf356baf528dae334b48bc57d03de96ac482c0b`
- 新增根文件：`CLAUDE.md`，提交 SHA：`5cd42f0e53803b6ddff40ec205a61a4ff279d9f5`
- 文件验证：通过 GitHub connector 重新读取 `CLAUDE.md` 成功，Blob SHA：`6c781357f9a0f60c710dd3921f371e387c4ae1f3`；首行是 `@AGENTS.md`，后续仅写 Claude 入口、项目文档路径和读写 QA 约束；未修改 `AGENTS.md` / `DECISIONS.md` / `CURRENT_STATUS.md`。
- 云端工单：[Issue #8](https://github.com/xuejh9-png/my-ai-context/issues/8) — 在实际 Claude Code 环境验证 private Git 的读取、追加 handoff push 能力；接在 [Issue #7](https://github.com/xuejh9-png/my-ai-context/issues/7) 的 Claude Code/中转站配置之后。
- 已有官网执行任务：[yipex-website Issue #6](https://github.com/xuejh9-png/yipex-website/issues/6)。截至本轮只确认 Issue 为 Open 且无 Assignee；GitHub Copilot 云端自动指派曾返回 403，不能声明编码 Agent 已启动。
- 真实验证范围：文件已远端创建/回读（**VERIFIED**）；Claude Code 启动、Claude 是否自动加载指令、读取/写入私有 Git、本机密钥与模型、实机编译/测试（**NOT VERIFIED**）。没有执行本机命令、没有调用 Claude 模型、没有修改 YiPex 业务代码、没有生产部署。
- 执行后由实际 Agent 在 `handoffs/` 新增另一条不覆盖本文件的完成记录，注明 Context SHA、测试输出、Git read/write 状态、回滚方案。
- 回滚：对新增 `CLAUDE.md` 的提交执行经授权的普通 `git revert 5cd42f0e53803b6ddff40ec205a61a4ff279d9f5` 并 push；**禁止** `git push --force` 或删除其他上下文历史。
- 安全：未存储 API 密钥、GitHub token、客户数据或任何运行时敏感凭据；权限变更待用户在其本机/供应商侧明确批准。
