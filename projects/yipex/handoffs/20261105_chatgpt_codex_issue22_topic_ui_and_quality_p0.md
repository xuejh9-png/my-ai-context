# 2026-11-05 YiPex 工作台｜Codex 选题 UI 与候选质量 P0 修复任务

**状态：TASK_ASSIGNED / NOT_IMPLEMENTED / USER_MANUAL_TEST_PENDING。** 当前负责人明确要求由 Codex 修改，且禁止 Codex 在施工阶段预先付费生成/展示选题标题；待代码完成后由负责人亲自在工作台点击“生成候选选题”实测内容质量。

## 唯一任务入口
- [yipex-growth Issue #22 最新 Codex 执行指令](https://github.com/xuejh9-png/yipex-growth/issues/22#issuecomment-6656454809)；Issue 本体已置顶此指令。此前同 Issue 的完成声明及旧前端恢复要求以最新指令为准。
- 现有 [PR #21](https://github.com/xuejh9-png/yipex-growth/pull/21) 继续作为开发分支，不另开平行任务；本轮检查时为 Open、未合并，远端 HEAD `3c1b2736bc5c7e894180e05bcd0348cec0bc3568`，Codex 开工前必须刷新真实状态。
- 本次共享上下文仓库 main 读取到 `17a0aa6d4300a953e82b4aa843fc7d2a9440ba1a`（写入前的观察值，不是 Codex 自己 pin）。

## 负责人最新验收目标
1. 恢复**合格选题**原有标题选择卡片（标题、行业故事、来源、绿色“用这个”、展开“其它标题”及下游确认），不要让“保留的研究方向”默认大块占据首屏，也不要对未通过的方向提供绕过门禁的选用入口。
2. 重点修改**选题判断逻辑**：有具体稳定币行业变化及来源，才值得作为完整故事；语义混乱、没有独立事件价值的候选应本轮淘汰，不因 `RESEARCH` 就无条件纳入“值得保留”的研究池。自动修订至多一次，只处理可修复且真实值得研究的候选。
3. 追查最新批次为何像“固定”展示旧3条：当前 `latest_topic_plan()` 根据计划 JSON **mtime** 选取，可能受历史批次复审保存影响；必须核对真实 `plan_id`、生成时间和加载竞态，不能直接宣称已找到根因。
4. 负责人**自己点击生成按钮**做真实模型/内容 UAT。Codex 此轮不得代替用户跑付费模型生成新标题或写入真实计划记录；只做隔离 fixture 的逻辑/UI/失败/费用回归，代码测试可以独立完成。
5. 不扩大成新 Agent/系统、不修改官网或 CRM、不改公开口径、不合并 main、不打包部署、不发布文章。

## 本轮已确认执行动作
- ChatGPT 已在 GitHub Issue #22 创建最新评论 `6656454809` 并置顶任务，更新 Issue 标题为「[Codex当前P0] 恢复选题标题选择 UI、修复候选保留门禁及旧批次显示（续 PR #21）」。
- **没有改源代码，没有启动 Codex，没有调用 DeepSeek 付费 API，没有部署或合并**。
- 完成后 Codex 应写真实源码 SHA、测试证据与未完成问题，状态仅 `READY_FOR_USER_MANUAL_TOPIC_TEST`，由负责人点击 App 按钮进行编辑验收。
