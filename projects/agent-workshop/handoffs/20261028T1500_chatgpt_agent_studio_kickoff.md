# Agent Studio v0.1 — 负责人批准施工方向与 GitHub 交接（2026-10-28）
## Context revision pinned
- 开工前通过已连接 GitHub 读取的 `main` HEAD：`e5164cfd3ef2a2e2e628210f0692dc8b03d87fb7`。
- 本轮仅通过 GitHub connector 远端操作；**未在用户本机执行 git pull --ff-only，不可声称本机已同步**。
- 本地工程代码目录/CLI 状态：NOT VERIFIED。

## 负责人批准的产品变更
- 不再做“群聊 + 固定三个子 Agent”；统一输入框只对话轻量协调器，调度 WorkBuddy/Codex/Claude Code 等原有 Harness/CLI；内部对话默认隐藏。
- 输入框附近**执行器切换 + 模型切换**是必须项；默认自动路由、执行策略可配置、审核按风险选择。WorkBuddy 施工/Codex 审核/Claude 按需是使用偏好，不是无条件能用的技术事实。
- 视觉为此前用户选择的方案 B；顶部无 Agent 头像，左侧工作区、中央协调对话、右侧按需打开；按钮素材采用统一线性图标，禁止 Sumus 复制风格。
- 复杂工作流/SOP 画布等推迟到后续；先验证跨执行器协作。
- 本轮已授权在独立项目启动 M0/M1 和逐步 P0，不允许操作业务生产环境或擅自公开开源。

## 实际完成的 GitHub 写入（只读回验待本轮完成后确定）
1. `projects/agent-workshop/FRONTEND_SPEC_V1_0.md` 创建，提交 `31faba235d77d8002972618c8c3d2066e61e9b2f`。
2. `projects/agent-workshop/EXECUTOR_ROUTING_SPEC_V1_0.md` 创建，提交 `51d4994dced20b03cdae33b90c5fa78ebc24e0f8`。
3. `projects/agent-workshop/ASSETS_AND_BUILD_CHECKLIST_V1_0.md` 创建，提交 `a79462e7faec0610ebefc8fa3b6c3706d45c4602`。
4. `projects/agent-workshop/DECISIONS.md` 增量追加 AW-D-004/AW-D-005，保留 AW-D-001~003，提交 `5668f94d7e58e55fe9ba8c780af620ed04ff2db6`。
5. `projects/agent-workshop/CURRENT_STATUS.md` 更新到 M0/M1 可开工、未验证事项，提交 `626705544fc9f5e1c8dc6b8a01f535c7e3585032`。
6. [施工总入口 Issue #10](https://github.com/xuejh9-png/my-ai-context/issues/10)，列真实 CLI/model 验证步骤与截屏验收。

## 真实测试/证据
- 本轮没有编写、构建或运行 Agent Studio 的任何工程代码，源码 SHA：N/A；工程测试：NOT RUN；产品 E2E：NOT VERIFIED；发布：NOT_DEPLOYED。
- 已通过 GitHub 连接器执行 create_file/update_file/create_issue 并返回 commit SHA/Issue URL；这证明文档/Issue 远程创建操作被接受，**不证明本地 CLI、UI 或后端运行成功**。
- Codex、Claude Code、WorkBuddy 相关接口可行性依据官方公开文档进行了设计层研究，未在用户电脑实际探测；WorkBuddy 桌面 vs CodeBuddy CLI/权限及既有额度关系必须做 M0 验证。

## 已知限制与后续
- 独立私有工程代码仓库 `agent-workshop-cn` 未在当前可见仓库列表中确认存在；本轮没有创建该仓库（当前工具无此写入能力）；有权限的本机执行 Agent 须检查后处理。
- Opus 前一次视觉原型已被负责人否决；本轮仅提交设计/工程规范，没有生成新版正式可交互 UI 或原生图标资产文件。
- 无必要的图片素材：P0 统一使用开源 Lucide SVG + 系统字体，文字 Logo，实际工程里锁定版本并登记许可。
- 后续开工按 Issue #10；先探测本机执行器和实际模型，再做视觉原型/截图，再按通过的接口实现；不以模型厂商/代理返回的标签当作真伪验证。
- 代码上线/公开开源与生产操作必须另行批准；高风险操作必须独立审查。

## 回滚
- 本轮只涉及 Context Hub 的远端普通 Git 提交与 Issue。必要时应先核实当前 main HEAD 及后续改动，对相应提交逐个 `git revert <sha>`（不使用强推）；Issue 可以按最新决策关闭。绝不覆盖其他 Agent 新增内容。
