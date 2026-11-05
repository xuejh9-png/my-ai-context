# YiPex 工作台：Codex 接手 Issue #22 自动修订闭环（2026-11-05）

**状态：TASK_ASSIGNED / CODING_NOT_VERIFIED / NOT_DEPLOYED。** 本轮 ChatGPT 仅进行 GitHub 工程任务整理与发布，**没有直接运行 Codex、修改业务源码或 Mac App**。

- **唯一执行入口**：[yipex-growth Issue #22 最新 Codex 指令](https://github.com/xuejh9-png/yipex-growth/issues/22#issuecomment-6655224329)。Issue 标题已更新为 Codex 接手，正文置顶最新版任务。此前 WorkBuddy 实现说明只作历史证据，不覆盖最新负责人要求。
- **改动目标**：保持 Research → 生成 → 独立审稿的现有结构。发现标题不合格/可收窄的论点时，工作台在当前批次预算内**自动最多修订一轮**、重新执行验证；通过则显示实际新标题，不通过则显示初稿、AI 尝试、失败原因/证据缺口，再让人工介入。避免旧标题假装新交付，禁止自动发布。
- **截图失败案例 1**：`银行发稳定币，香港、美元区与欧元区组了三种局`。负责人已认可银行入局路径比较这一**方向**，但原题生硬。应自动改为基于真实证据的自然行业叙事标题，并展示改前改后；不同地区阶段不能混写。
- **截图失败案例 2**：`稳定币先进入银行结算后台，企业付款端还没有跟上`。现有有限试点/合作素材不足以证明一般企业付款端“还没跟上”；应自动收窄成有证据的故事，或清楚列缺口进入 RESEARCH，不继续以旧标题示意已完成。
- **主要代码位置（以 Codex 实际最新 HEAD 为准）**：`topic_planner.refresh_editorial_states()`、`topic_planner.revise_candidate()`、`topic_planner._apply_review()`、`web_ui.topicPendingCard()`、`prompts/topic_reviewer.md`。旧产品需要手动点击复审；本轮要求在初次运行时自动触发一次条件式修订。
- **执行分支与 PR**：`yipex-growth/feat/editorial-v072`，PR #21 在本次读取时 Open / 未合并；读取时 head `13c9262886a7d5e9f4105996863b5c76f4824243`，须开工刷新。**my-ai-context 当前 main** `0354c227847b97492228e3137921537fb1c28c41`（本次写入前，不是 Codex 自己开工的 pin）。
- **验收**：真实失败案例及新素材，不人工输入标题即可显示旧→新→审核结论；模型费用、单批追加次数、零预算/失败不放行、原有审核/公开口径/审批边界完整；代码 SHA、测试命令和失败 ID、真实运行样张、回滚按 SYNC_PROTOCOL 追加 handoff。
- **严格限制**：不另开 Issue，不增加第三个 Agent，不重构研究系统，不覆盖本机未提交工作；不得合并 PR、打包 Mac、发布官网/文章或更改客户/业务/资质/凭据。原内容策略仍需负责人编辑验收。

## 本轮工具验证
- 创建最新 Issue #22 评论成功：`6655224329`。
- 更新 Issue #22 标题及置顶任务指针成功；状态 `open`。
- 未发生任何 Codex 本地执行或付费模型调用；真实工程进度由 Codex 接手后回报。
