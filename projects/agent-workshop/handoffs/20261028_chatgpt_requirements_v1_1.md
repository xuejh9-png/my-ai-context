# Agent Studio｜v1.1 全需求归档与交接（2026-10-28）

- 任务：Context Hub Issue #10 — https://github.com/xuejh9-png/my-ai-context/issues/10
- 责任：ChatGPT 将负责人多轮反馈汇总到权威私有上下文；后续工程由本地授权 Claude/Codex/WorkBuddy 接手。
- **Context revision pinned**：本轮通过已连接 GitHub 直接读取 main 当前文件并原子提交，**没有本机 git pull --ff-only 或可验证的读取前完整 HEAD SHA**，因此入场基线标为 UNKNOWN / NOT VERIFIED；不得用先前 handoff 的 affb63f... 冒充本次读取 HEAD。执行者在本机接手时必须自行 pull --ff-only 并记录其实际完整 SHA。
- 本次上下文文档源码仓库：xuejh9-png/my-ai-context / main。
- 工程源码仓库（仅供后续施工）：xuejh9-png/agent-workshop-cn。本轮**没有修改工程代码**，工程代码 SHA 不变更也未核验最新 HEAD。
- 当前功能：M1 前端视觉认可，M2 真正模型调用**未完成**。NOT_DEPLOYED。

## 已执行并有 GitHub 工具返回证据的提交

1. 新增 products requirements：projects/agent-workshop/PRODUCT_REQUIREMENTS_AND_ACCEPTANCE_V1_1.md；提交 SHA：2795d644c59336281e357223b5ebefff9a3939bc。
2. 追加 AW-D-006 到 projects/agent-workshop/DECISIONS.md（不改旧决策）；提交 SHA：ae97d4dfafe0ca54ab4a503d11e90d752e77166e。
3. 更新 projects/agent-workshop/CURRENT_STATUS.md，纠正旧“M0/M1 尚未开发”等过期状态；提交 SHA：27ab2f894e537ea54fde675a8ed486309e28d45a。
4. 本 handoff 与 Issue #10 评论在下游追加；各自以后实际提交/评论为准。

## 本轮完成了什么

- 汇总所有需求（**不包括正式起名**）并按业务目标、视觉、主控模型、具体模型/费用、三个内部执行路径、设置、知识、附件、产物、审核、恢复、权限、个人资料、开发分期整理。
- 明确主控模型而非固定规则引擎为主要调度者；简单问题主控一次回答，复杂任务才委派或协作；后台模型及成本由用户配置，三路径自动而非强制用户手选。
- 保留方案 B 视觉，临时 a. Logo 待改造但不决定名字；对前轮只模拟任务/费用/文件的事实明确标 NOT VERIFIED。
- 按 M0/M2/M3/M4/M5 写 AT-01～AT-18 验收标准；要求证据和回滚。

## 测试与验证范围

- VERIFIED：GitHub 连接器成功读取现存私有规范、Issue、最新 handoff；成功写入并返回上列三个文档提交 SHA；后续需 read-back 校验文件内容。
- NOT RUN：任何本地代码构建、npm/python 单元测试、CLI/模型调用、真正 E2E 测试、文件上传、审核/费用功能、回滚演练。不能写 PASS。
- 未新增或修改授权密钥、生产数据、公开仓库、YiPex/Investment OS 工程。

## 接手者必须先做

1. 在本机进入已有工程仓库（根据前一份 handoff /Users/c0437/Desktop/agent-studio-v01），先保护工作树变化，核对 git status/diff/branch、git pull --ff-only、远端 HEAD、开放 PR 及既有测试；Context Hub 同理 pin 完整 SHA。
2. 阅读 AGENTS.md、SYNC_PROTOCOL.md、AW-D-006、v1.1 规范、原 Issue #10，并以最新工程 README、evidence/VERIFICATION.md 为基线。不要重建仓库/重做前端。
3. 先交真实模型响应与 CLI 文件任务，不要堆更多 DEMO；逐项提交可核验证据，按根规则审查高风险权限/凭据变更。

## 未完成与风险

- 主控模型如何连接、每个 CLI 能否受控切换具体型号、是否继承现有订阅额度：必须在本机实测；未证实为 NOT VERIFIED / BLOCKED。
- WorkBuddy 桌面版的第三方可控性完全独立于 CodeBuddy CLI，不能互相冒充。
- 单价/Token 不总有精确数据；没有来源就显示未知，成本估算不得当真实收费。
- 需求发布不等于正式产品交付。最终名字独立后续议题，暂用工程代号。

## 回滚

本轮是三次普通 Git 文档提交，不触碰工程代码。若负责人后续要求撤销，先核对当前 main HEAD 和其它人的新提交；依次对具体文档提交执行普通 git revert（2795d644...、ae97d4d...、27ab2f8...），核对 diff，保留审计历史；**禁止强推/reset 历史**。本 handoff 本身也可单独以 revert 撤销，旧日志不覆盖。
