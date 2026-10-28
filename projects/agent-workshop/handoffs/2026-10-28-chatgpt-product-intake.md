# Agent 工坊 — ChatGPT 项目接收及 Opus 5.5 交接

**日期：** 2026-10-28

**Context revision pinned（本次读到的远端 HEAD）：** `5eaf0b72a55111a2ba0e0189120c1b8cce1e2c7f`（通过 GitHub connector 查询；**未在用户设备执行** `git pull --ff-only`，因此本地同步状态 NOT VERIFIED；真实执行 Agent 接手时必须自行拉取确认）。

**状态：** 项目目标和前端设计均为 **PROPOSED**；当前参考 v0.1 代码在 ChatGPT 会话容器可用属于 VERIFIED（局部），真实本机与新源码仓库均 NOT VERIFIED。

## 读过什么

- 根 `README.md` / `AGENTS.md` / `SYNC_PROTOCOL.md` / `CLAUDE.md` / `CLAUDE_STATUS.md`。
- 代码 `agent-workshop-cn-v0.1.zip` 已在本次会话容器解包检查，核心文件包括 `app.py`、`static/*`、`tests/*`。
- 没有找到已建立的 `agent-workshop-cn` 独立 GitHub 仓库（依据当前连接器可见的仓库列表；若权限范围变化须再查）。

## 真实测试及证据

1. 路径：`/mnt/data/agent-workshop-cn`（**会话容器路径，不是用户电脑路径**）。
2. 命令：`python3 -m unittest discover -s tests -v`。
3. 输出摘要：`Ran 8 tests in 1.621s; OK`。测试覆盖创建工作空间、固定 4 步演示、缺失密钥、路径校验、Token 上限检查、API 响应与用量、CSRF/文件路由。
4. 被测 Git SHA：`N/A`（未进源码 Git；源自上次交付的 ZIP）。**不能作为 CI 通过或真实模型 E2E 证据。**
5. 前端独立交互设计 HTML 通过 Playwright `page.set_content`：页签、新建弹窗、主题切换，`pageerror=[]`。浏览器 URL 导航因当前容器策略被拦截；HTML 是静态示意，无真实后端运行。

## 已交付附件（未同步 GitHub 源码）

- `agent-workshop-opus-handoff-v0.2.zip`：v0.1 原始源码 ZIP + HTML 前端原型 + PNG 截图 + 使用说明。
- 附件在当前 ChatGPT 会话中提供给用户；**Opus 必须实际获取附件**，不可从本 MD 推断字节已经位于它的电脑。
- 工程源码应在用户创建或授权新 private repo 后正常提交。

## 待确认 / 待验证 / 已知限制

- 待用户批准：三栏前端信息架构、P0 优先级、是否以 AionUi 作可选底座。
- 待验证：本机 Claude Code/Codex/WorkBuddy 的真实接入、AionUi 真实 API、完整权限隔离、重启恢复、真实 Token/计费记录。
- 已知限制：v0.1 是固定四步模型链路，不是多进程 Agent；原型中的模型、产物及成本有明确的模拟数据。

## 风险与回滚

- 本次只增加独立项目文档，**不修改现有业务源码仓库和用户机器**；回滚：对本次新增 Markdown 文件进行普通 Git revert（在取得现有版本 SHA 后执行），保留 Git 历史。
- Claude 接手时如发现已有相关工作或本地未提交差异，先核对、不得覆盖。
- 安全审查等级：目前文档提案 ROUTINE；未来接入 Shell/密钥/本机执行器为 HIGH，必须独立审查。
