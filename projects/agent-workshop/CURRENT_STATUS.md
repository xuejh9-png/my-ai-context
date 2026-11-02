# Agent 工坊 — CURRENT_STATUS

**更新时间：2026-10-28｜状态：M1 视觉基线获负责人认可；M2 真正执行尚未验收。**

## 已批准权威决策

- AW-D-003：保留既有源码、审计证据和历史。新 Agent 先核对本地未提交差异、当前分支/远端 SHA，不随意重建、覆盖、清理。
- AW-D-004：统一输入框＋轻量协调＋调用外部已有 Harness/CLI，左侧工作区、中间聊天、右侧按需详情；无固定三 Agent、无内部群聊主界面。
- AW-D-005：按 M0/M1→M2… 分阶段工程实施，禁止以演示冒充真实任务调用。
- **AW-D-006（最新）**：负责人对现有方案 B 的前端视觉整体满意，保留布局与交互基调；替换粗糙“a.”临时标识，**名称延后**。由用户选定实际具体型号的**主控模型**自主判断简单直接回答/单 Harness/复杂协作。设置可精确选择主控、每执行器、独审的具体模型及成本权限；项目知识与附件必须真正可用；按验收用例端到端测。

## 本轮统一施工规范（必读）

[PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_V1_1.md](./PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_V1_1.md)

该文件整合此前已批准的功能、最新用户反馈、优先级、非目标与 AT-01～AT-18 验收标准；未冲突的 FRONTEND_SPEC_V1_0、EXECUTOR_ROUTING_SPEC_V1_0、ASSETS_AND_BUILD_CHECKLIST_V1_0 仍是参考。执行入口继续使用 [Context Hub Issue #10](https://github.com/xuejh9-png/my-ai-context/issues/10)，不要复制新施工 Issue。

## 已有实际证据（注意范围）

- **VERIFIED（通过 GitHub 已发布的交接和截图可核对）**：独立私有工程仓库已由上一轮创建（xuejh9-png/agent-workshop-cn），并上传方案 B 的 HTML/CSS/JS/Python 本地预览原型、evidence/VERIFICATION.md 和截图；负责人本次明确认可整体视觉，但不满意当前“a.”图形。可沿用现有页面。
- **REPORTED_UNVERIFIED（上一轮本机报告、非本次远程实测）**：Codex CLI 0.165.0-alpha.1.2、Claude Code 2.1.308 检测为已安装；CodeBuddy CLI 未找到。旧报告仅检测 --version，不能据此认为已认证、有额度或真的能执行模型。
- **NOT VERIFIED / NOT IMPLEMENTED**：当前产品真实主控聊天、后台实际任务路由、动态可用模型列表、具体型号切换真实生效、项目文件真实读取上传、持久化运行、独立审核、WorkBuddy 桌面版外部可控、真实成本与取消恢复。此前按钮及交付文件为 DEMO。
- **NOT DEPLOYED**：无正式生产部署。无需在本项目之外修改任何其他业务仓库。

## 施工次序

1. **M0 接手核对**：阅读根 AGENTS.md、SYNC_PROTOCOL.md、本目录最新决策/规范/hand-off、工程 README 与证据；由具备本地权限执行者核验 git status、git pull --ff-only、工作区未提交文件、当前分支/HEAD、各 CLI 登录和模型能力；记录 context revision pinned。
2. **M2 实际最小闭环**：真正配置主控具体模型并回答“你是谁”（无工作流卡）、一名真实执行器可读本地授权文件、选具体模型后真实启动、生成实际文件、停止/失败可见、刷新后有真实记录。
3. **M3 设置/知识库**：主控/执行器/审核的可用模型与预算，真正项目知识及附件、文件范围授权、费用/Token 数据源。
4. **M4 跨执行器与独审**：主控自动 A/B/C 分流，第二执行器、隔离新会话审核、真实交接；WorkBuddy 桌面能力单独验证。
5. **M5 可靠性与最终验收**：风险审批、错误/断连/恢复/重复副作用、数据隔离、成本准确性、深浅色和窄屏回归；AT-01～AT-18 逐项用真实证据验收。

## 工作与交接规则

- 工程源码：私有仓库 xuejh9-png/agent-workshop-cn；私有已批准上下文：xuejh9-png/my-ai-context；只复用 Issue #10。
- 该本轮 GitHub 工作**只发布规范/决策/状态/交接**，未运行本机模型、未改本机代码、未接触凭据、未完成 M2/任何生产部署。
- 执行人员按根协议接力：先保护本地差异，推送真实源码和测试记录后，再在 projects/agent-workshop/handoffs/ 新增追加式日志，向 Issue #10 提交 READY_FOR_REVIEW。

## 2026-10-28 M2 本机施工补充（以此实测更新前述“未实现”范围）

- Codex已完成首条真实主控答复、主控→单执行器自动委派、手动具体型号切换、应用内文本附件与MCP真实读写、SQLite记录、真实进程停止与产物预览。Luna/Terra各完成真实调用；不代表上游实际型号或准确费用已验证。
- 被测实现 `5816b185ecf013377f7cabcfd851a69b06f59606`；私有工程交付 `c4bd71058a4ab8fe6014db78351bd4ffa5644fc8`。21项确定性测试、真实GUI/CLI及权限独审通过；独审结论仅允许应用内测试工作区本机验收。
- **M2 READY_FOR_REVIEW，负责人功能验收待确认**。完整M3/M4/M5、外部业务目录、Claude/WorkBuddy、独立产品审核与金额预算仍未完成。NOT_DEPLOYED。
- 最新证据与限制：[本机M2交接](./handoffs/20261028T1718_codex_m2_real_execution.md)。本补充只更新工程实测事实，不更改AW-D-006或擅自批准后续范围。


## 2026-10-28 产品验收反馈：AW-D-007（覆盖先前冲突的 UI 设计）

- 负责人审阅 M2 运行截图后追加更明确交互：**「项目经理」替代协调器**；输入框第一控件仅选项目经理执行环境（Codex / Claude Code / WorkBuddy），具体模型和推理强度在设置预配；第二控件为**「本次允许员工」多选复选框**；移除对话区具体型号下拉。
- 侧栏改为 ChatGPT 式多项目 + 各自对话/资料；不再依赖左上角隐蔽工作空间切换；项目知识归属各项目，而不是全局底部工具。
- 主回复应有处理状态 + 逐步呈现；若无原生 token 增量则不得假称实时模型流。项目经理介绍其角色和 Agent Studio 名称，不仅以 Codex 自称。
- 「保存模型配置」必须真正持久化并作用于后端；去除用户可见单次 1/2 调用上限与原有 maxCalls=2 的多员工硬阻塞；服务器安全边界和成本可观测仍保留。
- WorkBuddy 多型号（特别 DeepSeek、Claude）、Claude Code 接入尚无本次验证证据，不能启用虚拟控件；需单独验证可控接口与型号切换。
- **权威新规范**：[PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_V1_2.md](./PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_V1_2.md)；新决策：[DECISIONS.md AW-D-007](./DECISIONS.md)。v1.1 AT-01～18 非冲突部分继续适用，新增 AT-19～30。
- **STATUS：REQUIREMENTS VERIFIED IN GITHUB / IMPLEMENTATION NOT VERIFIED**。本次 ChatGPT 仅远程读取源代码及已发 M2 证据并写权威需求；未运行用户本机 Agent Studio、未修复按钮、未执行模型/WorkBuddy、未声称新 UI/流式已完成。M2 旧验证结论仅覆盖原任务，不覆盖本次需求。
- 施工继续用 [Issue #10](https://github.com/xuejh9-png/my-ai-context/issues/10)，优先调整设置闭环/输入区模型与员工权限/对话流/侧栏项目树，保留旧 SQLite、权限测试与历史证据，审查后请负责人验收。

## 2026-10-29 本机接力实测：限定源码编辑闭环

- 被测实现 `674efcb1f0568ff863e7f91e703c968230e295aa`，已推送分支 `opus-v12-handoff` 的源码/证据 HEAD `f6e17e06009fec2a290cbdb80bd1f2c6f02332b0`。83项测试、源码快照→独立新会话审核→逐文件确认写入→撤销恢复已本机实测。
- WorkBuddy CLI Key已安全配置，DeepSeek/GLM文本调用已验证；文件工具未通过，源码任务已阻止WorkBuddy。Claude连接重新验证并恢复原配置。
- 独立静态检查及故障修复范围、恢复版本边界、8张界面截图见[本轮交接](./handoffs/20261029_codex_source_edit_and_workbuddy_key.md)。该结论只适用于获授权的本机测试范围；完整G5、全部AT及负责人验收未完成，CI NOT VERIFIED、NOT_DEPLOYED。

## 2026-10-29 G5 本机工程验收完成（最新工程状态）

- 固定实现 `45e9725a8be3381c1ac7d87418f346c99d7c8b8f`，已推送源码/证据HEAD `cda71e9925d98abd0e0d41ce8a03959dd1e83ff5`，分支 `opus-v12-handoff`。
- 91项Python＋12项前端回归、9项真实HTTP边界检查、真实三宿主经理/停止、双员工3次调用、保存/重启/断连/去重和四宽度深浅色矩阵通过；原记录哈希未变化，临时测试环境已清理。
- **G5 LOCAL_ENGINEERING_VERIFIED / HUMAN_ACCEPTANCE_PENDING**；AT-28按WorkBuddy不支持文件工具的禁用/报告路径验收，不放开源码能力。CI NOT VERIFIED，NOT_DEPLOYED，未合并main。
- 详见[G5追加交接](./handoffs/20261029_codex_g5_acceptance.md)及源码 `evidence/v12/g5/REPORT.md`。没有证明一般速度或成本收益，负责人产品验收与业务判断仍保留。

## 2026-10-29 负责人侧栏反馈已调整

- 参照负责人提供的ChatGPT项目截图，将新建对话放到每个项目标题右侧常显，项目下直接列对话；资料与源码收进「⋯ → 项目设置」，没有分享入口。
- 被测实现 `1df4e334d7e28d3195ab0d64ca00b56c9b261cf5`，已推送含证据HEAD `711b53c1a1efef4b79c2647ec86ff45aaa6ad481`。103项回归、真实浏览器导航与桌面/375窄屏深浅色验证通过；没有更改后端、权限或原G5标准。
- 视觉验收待负责人确认；详见[本轮追加交接](./handoffs/20261029_codex_project_sidebar_refinement.md)。原G5状态、WorkBuddy文件工具限制、NOT_DEPLOYED保持不变。

## 2026-10-29 本地文件错误入口修复

- 用户直接从file协议打开HTML造成初始化与保存请求失败；8891服务正常。前端已加入跳转本机入口的保护，13项前端回归和隔离环境新建/刷新保留实测通过。
- 被测实现 `5a9efef748b0240f79c82558d44d1196eb0e5777`，含证据HEAD `ac2a30c35bd22c51c59c4710d0027a2a1dc35a26`。未改整体及聊天字号；原文件页额外缩放情况尚未确认。详见[追加交接](./handoffs/20261029_codex_file_entry_recovery.md)，原G5状态与权限限制保持。

## 2026-11-02 工程仓库已公开并同步默认分支

- 按负责人本轮直接授权，agent-workshop-cn已改为PUBLIC；main快进到 `ac2a30c35bd22c51c59c4710d0027a2a1dc35a26`，与最新开发分支一致。104项确定性回归通过，匿名raw访问200并核对源码一致。
- 只公开工程仓库，不公开本Context或本机私人数据；应用未部署。详见[本轮交接](./handoffs/20261102_codex_public_github_sync.md)。
