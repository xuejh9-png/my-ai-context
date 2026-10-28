# Agent 工坊（Agent Workshop CN）— PROJECT_CONTEXT

> 状态：PROPOSED（2026-10-28，待负责人确认）；项目 slug：`agent-workshop`。
> 范围：个人自用优先、中文优先、稳定后开源。此文不是已批准的产品决策，也不是已经运行的生产系统。

## 目标与成功条件

用户真正需要的是**低配置成本的可复用 AI 工作空间工厂**：输入中文业务目标，复用授权工具、已有本地 Agent 和项目上下文，快速建立团队并交付结果。不是商业化/积分制/SaaS，也不是为了做一个聊天 UI。

工作流程：
1. 新建工作空间，填任务目标和交付期待。
2. 系统推荐团队结构、模型、执行环境和所需权限；用户能编辑/确认。
3. 协调 Agent 将任务分解为可执行子任务，优先复用已有 Codex / Claude Code 等执行器。
4. 各 Agent 在授权范围内协作执行，统一展示任务状态、文件产物、失败与重试。
5. 高风险操作单独审批，交付须可人工验收；支持再次派活与连续迭代。

衡量：从目标到首次有用产出的耗时、人工配置分钟数、任务完成率、返工率、有效交付总成本。不要把 Token 用量、Agent 数量、消息数量当作成功指标。

## 产品边界

- 中文简体默认；术语首次出现中文 + 英文；浅色/深色主题。
- 本地优先、单人优先。默认不连接云、不上传文件；跨空间资料必须明确授权。
- 可接第三方兼容 API 与本地 CLI Agent，但“可兼容”不能替代真实 E2E 验证。
- 优先研究 AionUi Team Mode 的可用接口/扩展点；证据不足时用独立 Adapter，**不得直接魔改或宣称已经集成**。
- 商业化、计费、角色市场、多租户、公开部署第一阶段不做。
- 后续开源须先审查上游依赖许可证、权利归属、安全与密钥泄漏，用户明确批准后再公开。

## 当前可用的参考源码

本次 ChatGPT 会话生成 `agent-workshop-cn-v0.1.zip`（本地附件；**尚未上传到 GitHub 代码仓库**）：
- Python 标准库 `app.py`：API、SQLite、模型网关、固定四步协作；
- `static/index.html`、`app.js`、`style.css`：中文单页前端；
- `tests/test_app.py`、`tests/test_gateway.py`：8 项本地测试；
- `docs/DECISION.md`：此前探索记录，仅供参考，不替代本私有库批准决策；
- README、MIT LICENSE、启动脚本。

ChatGPT 已在本次会话环境执行 `python3 -m unittest discover -s tests -v`：8/8 PASS，但源码不在 Git 仓库，**没有被测源码 commit SHA**，也未运行真实模型/CLI Agent E2E 测试，不能将这些结果标为 GitHub CI 已验证。现有代码允许 Claude 在真实审核后保留、重写薄弱部分；禁止未经检查就全盘删除。

## 协作与仓库

权威协作规则：根 `AGENTS.md`、`SYNC_PROTOCOL.md`、`CLAUDE.md`。
- 本私有仓库 `xuejh9-png/my-ai-context` 只放产品资料、决策和 handoff。
- 正式工程源码应进入**独立的新私有代码仓库**（建议 `xuejh9-png/agent-workshop-cn`，需确认已创建并获得实际权限）；不得把 ZIP 当作本私有上下文仓库的源码备份。
- 交给 Opus 5.5 的具体任务：`OPUS55_TASK_BRIEF.md`。
- 待批准 UX 方案：`UX_PROPOSAL_V0_2.md`。

## 重要未知

1. 用户是否最终批准当前三栏布局及功能优先级。
2. AionUi 有无稳定、适合我们复用的 Agent 接口与授权机制。
3. 用户机器上 Claude Code / Codex / WorkBuddy 的实时运行状态、网络及权限。
4. 参考源码 ZIP 是否已交给实际执行环境；任何 Agent 不得假装已下载。
5. 模型中转站标注“Opus 5.5”不等于模型真实性经独立证明。
