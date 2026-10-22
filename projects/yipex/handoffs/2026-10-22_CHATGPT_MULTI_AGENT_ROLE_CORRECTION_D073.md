# 2026-10-22 多 Agent 协作误解勘误（D-073）

**状态**：规则变更已在 GitHub 提交并远端回读；Mac 本机是否已拉取/是否由 Claude/WorkBuddy/Codex 实际加载尚未验证；没有修改 YiPex 业务代码或执行部署。

- 当前负责人明确修订：不设 WorkBuddy 固定主执行者，不把 Codex/Claude 仅作为只读审查方；三者都可在具体任务授权内**依次修改、继续实现、修复、重写**前者代码。防覆盖靠交接时核查 `git status`、未提交 diff、PR 与远端 SHA；可顺序共用干净工作树/分支，仅实际同时写入存在冲突时隔离。
- 决策：`projects/yipex/DECISIONS.md` 新增 **D-073**，明确修订/取代 D-072 的错误角色约束，保留历史行作为纠错轨迹。
- 改动与完整提交 SHA：
  - `my-ai-context/SYNC_PROTOCOL.md`：`d658925e88c4fee35e5eb7b5543ad2501bb33ee1`
  - `my-ai-context/AGENTS.md`：`c4734ec571e66fcd60b7738866ecab2c9dd857c0`
  - `my-ai-context/projects/yipex/DECISIONS.md`：`bfb92579974bd0e42d6c28cf20fca10661bc23d8`
  - `yipex-website/CLAUDE.md`：`829127451c5881aeff88bb0a82b4b5cd808d03f7`
  - `yipex-website/AGENTS.md`：`903561578caae8902fc3360454fe6c085be39ac9`
  - `yipex-growth/CLAUDE.md`：`7febce2cd22d4c27017b8bc729d67a6a2c3e187c`
  - `yipex-growth/AGENTS.md`：`b7a61004d409a289165f531ee442c31c5a076d6e`
- 远端回读：上述 7 个文件均通过 GitHub connector 实际读取，确认存在新版协议条款、D-073 和两仓库 Claude 入口；本轮只做文档验证。三仓主分支观察 SHA 分别为 `bfb92579974bd0e42d6c28cf20fca10661bc23d8`、`903561578caae8902fc3360454fe6c085be39ac9`、`b7a61004d409a289165f531ee442c31c5a076d6e`。**没有运行项目测试/本地交接演练。**
- 受影响的原工单：官网 `yipex-website#6` 和 Claude 接入 `my-ai-context#8` 均添加勘误评论，避免执行者照旧规则工作。
- 历史日志治理：本条仅记录纠错，与上一条误读记录共同形成审计轨迹；未来只有经实际审阅确认无独立价值的重复临时文档才可清理，不删必要证据或未经解决事项。
- 重要认知纠错：厂商自述中文支持或中转站显示的模型名都不能替代真实中文任务、调用路由及代码执行验证。中文可直接尝试，不需把提示词强制转英语。
- 下一步：正在工作的 Agent 先真实拉取最新上下文，并核对原任务状态和未提交代码，再实施接力。若不能访问本机/GitHub，报告 BLOCKED。
- 回滚：仅在后续明确授权下使用普通 `git revert <完整提交 SHA>` 对对应仓库已共享的规则修改逐项反向提交，禁止强推；源代码未受本次改动影响。
