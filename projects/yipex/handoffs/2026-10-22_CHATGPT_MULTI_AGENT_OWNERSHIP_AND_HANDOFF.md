# 2026-10-22 · YiPex 多 Agent 防覆盖与交接规则统一

- 类型：协作规则/文档变更（不是业务代码迭代）
- OWNER：ChatGPT
- 状态：GitHub 文件已创建并远端回读验证；Mac / Claude Code 实际加载尚未验证；未部署业务系统
- 用户要求：WorkBuddy 继续主力，Codex/Claude Code 可接手，防止互相覆盖；每次任务结束 GitHub 留精简施工说明并提醒验收；积累的旧任务和无价值说明应有审阅后清理机制；中文直接与 Claude 交流。
- 唯一协议：根 `SYNC_PROTOCOL.md` 补充“多 Agent 并行与接班”；根 `AGENTS.md` 增加入口；YiPex 决策 `D-072`；官网与工作台各新增 `CLAUDE.md` 并指向现有 `AGENTS.md`，两个代码仓库的 `AGENTS.md` 添加同步协议指针。
- 本次代码仓库只改说明文件，不改业务逻辑。
- Context Hub commits：`45809d23ca8555db32802f1f1fb655f34c149a54` (SYNC_PROTOCOL), `733a3407d094be3d4d36082cba33a3f940141de1` (AGENTS), `c19b06bfba0b646953dc68cb097953fdd0ab5003` (D-072)
- 官网仓库 commits：`111b5a2072ee373bb3c65980c226b78edaded2b9` (CLAUDE.md), `9bcc2dcb96868c4f6aed0120e28fb36ec8942309` (AGENTS)
- 增长仓库 commits：`92f55fc75270371b1071d7766cf5b33fe78d031e` (CLAUDE.md), `946920d85d1af4b0283d47fa6121a22cb6664987` (AGENTS)
- 测试：使用 GitHub connector 重新读取 7 个目标文件，确认分别存在 `多 Agent 并行与接班`、`跨 AI 的施工协作`、`D-072`、`@AGENTS.md`、`跨 Agent 作业交接`。7/7 远端内容静态核查为真；**未运行本地编译 / CLI / 浏览器测试，非必要的业务代码未变更；Claude 本机实际规则加载 NOT VERIFIED。**
- 生效机制：Agent 必须在各自实际本地克隆拉取最新 GitHub commit 后才会获取这些指令；目前不能声称已自动同步到 Mac 本地文件，更不能声称 WorkBuddy 正在执行。
- 当前已有相关工单：官网资源栏目软下线 `yipex-website#6`；Claude Code 中转站配置 `my-ai-context#7`；Claude Code 私有上下文读写验证 `my-ai-context#8`。
- 遗留：本地模型返回来源与实际工具能力未验；一次跨 Agent 接班/冲突防护的实测未做；已有冗余历史资料**尚未盘点或删除**。
- 风险：GitHub 说明文件是软约束，不能代替真实分支保护、文件写权限或自动锁；同一工作目录并发执行仍可能产生覆盖，需靠每个 Agent 的执行检查和真实交接验证。
- 回滚：在获得回滚授权后，对上述说明文件变更依赖 GitHub 的实际共享主分支历史按顺序 `git revert <commit SHA>`；不强推、不删历史。
- 下一步：请正在工作的执行者先拉取最新 Context Hub 和各自代码仓库，核对新规则，并在原 Issue 留自己的 OWNER 和远端 HEAD。ChatGPT / 负责人验收后关闭过期工单；只有明确列出的非权威重复草稿被确认无价值时才清理，不能自动删本记录或重要审计证据。
