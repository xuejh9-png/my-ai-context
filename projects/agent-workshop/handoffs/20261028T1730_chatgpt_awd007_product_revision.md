# Agent Studio v1.2 / AW-D-007 产品修订交接（2026-10-28）

## Status
- **VERIFIED（远端 GitHub 写入）**：已新增 v1.2 规范并追加 AW-D-007 决策、更新 CURRENT_STATUS 和旧 Issue #10。
- **IMPLEMENTATION NOT VERIFIED**：当前没有修改 `agent-workshop-cn` 源码，没有访问本机工作树、运行本机测试、连接 Codex/Claude/WorkBuddy、修复设置保存或实现流式功能。负责人的截图是新需求来源，不等于工程验收。

## Context revision pinned / source inspected
- 本轮初始实际读取的 Context Hub `main` SHA：`9d2a65144c3d455f86f66f2cc51d218a5eea9b80`（GitHub Connector 远程读到；**未执行本机 `git pull --ff-only`**）。
- 读到的私有工程源码 `main` SHA：`c4bd71058a4ab8fe6014db78351bd4ffa5644fc8`，阅读 README.md、CURRENT_TASK.md、app.js、index.html、server.py、runtime.py 等（通过 GitHub Connector 远端查看，未在本机运行）。
- M2 历史实测见 `20261028T1718_codex_m2_real_execution.md`，验证范围只对原 M2 功能有效。

## 变更与依据
- 新需求文档 `projects/agent-workshop/PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_V1_2.md`：提交 `8b958a11f777555921c795d13d114cf9172ae23b`。
- 追加权威决策 `projects/agent-workshop/DECISIONS.md`（AW-D-007）：提交 `65c1ff1b51ca1ebdab671bb198d9e0ce6ee56825`。
- 更新 `projects/agent-workshop/CURRENT_STATUS.md`：提交 `712f934ecbd418028475a1498903c3d2f109d031`。
- 更新原始 Issue `https://github.com/xuejh9-png/my-ai-context/issues/10` 的最新需求置顶提示，保留历史 Issue 正文。
- 原因：用户确认「项目经理」身份，输入框仅管理经理宿主+勾选员工，具体型号在设置预配，设置持久保存，真实思考状态/流式文字，多项目与多对话侧栏，WorkBuddy DeepSeek/Claude，多次调用上限去 UI。

## 快速代码定位（远端只读）
- `app.js` 的 `renderExec/renderModels/updateHint` 仍在输入框提供旧执行器与具体模型双下拉；`renderRun` 当前轮询完成后直接展示 `run.answer`，无真实内容增量；`renderSidebar` 只显示当前 workspace 的最近对话，工作空间切换由 `workspaceDialog` 弹窗承载。
- `app.js` `saveDefaults` 已有 `POST /api/settings` 与成功 toast；`server.py` `update_settings` 已通过 SQLite Store 写入——**无法依据代码存在断言保存按钮在用户本机正常工作**，必须有后端读回、重启持久性和真实运行模型参数验证。
- `server.py` 使用 `engine=auto/codex`、`maxCalls` 1/2 与单 `model` 参数；`runtime.py` 仅 CodexAdapter。升级需兼容旧 SQLite、旧 run、权限限制，不得照单把 UI 标签改名。
- 真实 WorkBuddy/Claude Code 不在当前适配器能力内，不能虚假启用。

## 下一个执行 Agent 的首要动作
1. 本机确认 `git status` / `git diff`、`git fetch` + `pull --ff-only`、远端 HEAD、当前任务分支、之前未提交代码；有冲突报告 STALE / BLOCKED，保留已有用户数据与历史。
2. 依照新 v1.2 中 AT-19～AT-30 施工；优先正确的后端模型配置持久化 + 经理/员工授权模型，之后对话流式体验和项目导航，不改变已通过整体视觉；旧 v1.1 非冲突需求保留。
3. 对 WorkBuddy 桌面可控/DeepSeek/Claude 切换、Claude Code 接入分开做真实可用性测试；无接口标 UNSUPPORTED/BLOCKED，不能假接入。
4. 对认证、权限边界、数据迁移、进程执行等高风险变更独立安全复核；测试设置重启读回、真实模型请求、超过 2 次模型调用、多项目历史、停止/断连，以及 1440/375px 截图。
5. 源码 commit/push 后在本项目下追加新 handoff 并更新同一 Issue #10 `READY_FOR_REVIEW`；不得将本次文档标注为已实现。

## Tests / limitations
- 仅通过 GitHub Connector 远端文件读取和写入结果确认文档提交；**没有运行** JS/Python 单元测试、GUI 回归或真实 CLI。
- 未改工程源码，没有新源代码 SHA；源代码仍以查询到的 `c4bd71058a4ab8fe6014db78351bd4ffa5644fc8` 作为本轮观察快照，不保证本机实际工作树匹配。

## Rollback
- 文档更改可在确认远端 HEAD 与后续依赖后，通过普通 `git revert` 撤销本轮三个文档提交（不能 `--force` 或覆盖他人的增量变更）。
- Issue 说明可编辑恢复旧措辞；不可未经负责人授权清除历史 AW-D-007 或实际 M2 证据。
