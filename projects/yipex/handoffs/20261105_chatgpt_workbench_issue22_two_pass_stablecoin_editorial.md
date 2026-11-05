# YiPex 工作台｜2026-11-05 方案B选题编辑审查 · GitHub任务交接

**状态：TASK_CREATED / NOT_IMPLEMENTED / NOT_DEPLOYED。** 负责人明确要求：参考“DeepSeek 生成选题 → DeepSeek 独立审核”的双调用设计，把实现任务发布到 GitHub 供 WorkBuddy 执行。**本次授权仅为任务发布**，不代表批准 PR 合并、上线或内容发布。

## 任务入口
- **唯一执行工单**：[yipex-growth Issue #22：两次模型调用，稳定币产业优先的选题编辑审核](https://github.com/xuejh9-png/yipex-growth/issues/22)。完整需求、禁区、测试与验收以此 Issue 的当前内容及负责人后续明确反馈为准，不在本文件重复一份可能过时的任务书。
- **待返工 PR**：[PR #21：v0.7.2 内容策略与编辑质量](https://github.com/xuejh9-png/yipex-growth/pull/21)，本次读取状态为 **Open / 未合并 main**；当前分支 `feat/editorial-v072`，head `bc6e966c0efc870750a65791fd15eceb89e65cb7`。该 SHA 是 GitHub 读取时状态，不代表 WorkBuddy 本机当前 HEAD。
- **Context revision（本次只读任务发布时）**：`dd3d8735fee3ba505ff8ffec2312d31661fee043`（`my-ai-context/main`）；执行端开工前必须重新拉取、锁定自己实际看到的最新 revision。
- **代码基线（本次只读）**：`yipex-growth/main` `cce772569bd0ed6a36a2c482ec71f097b2718ea2`，PR #21 head 见上；执行端不得假定本地与远端同步。

## 负责人确认的新编辑要求
1. 主要是**搜索并挑选稳定币产业故事**，不是泛金融科技、一般银行结算或所有链上资金新闻；重点覆盖发行商、产业竞争、区域商业化、企业支付采用、重大稳定币资产事件。不设四类硬配额。
2. 标题应像行业媒体主笔写的故事，体现具名行动/矛盾/商业变化，而非“机构名 + 冒号 + 数字 + 新闻摘要”。不禁止数字、冒号或问句本身，也不硬编码几个喜欢的标题。
3. 选择**方案B：一次操作触发两次不同的 DeepSeek API 调用**；第一轮生成候选，第二轮带真实来源独立核查并作 KEEP/REVISE/RESEARCH/DROP。二审不信任初稿模型的自评分；二审不能凭空生成新闻事实。
4. 最终目标 4–6 个**独立且合格**方向，若不足4个要提示，不伪造、不补低质题；只在负责人选择后进入现有正文流程。
5. 当前 PR #21 实测4题编辑效果未获认可；工程测试与模型分数不能代替真实标题、选题的负责人审查。Issue #22 明确包含同源对照、未见材料迁移、真实两次 API、成本/异常恢复及安全回归。

## 修改与风险边界
- ChatGPT 本轮**未修改** `yipex-growth` 任何源码、PR 状态、main、官网、CRM、已批准正文及授权/凭据；未运行程序、没有新付费调用。**只创建 GitHub 工程 Issue 和本交接记录**。
- 第二次 API 将增加成本与失败点；不得暗改单批预算，需记录两次费用、失败、可恢复状态，防止审稿失败时把未经审查候选当合格结果。
- 已有官网 USDC / 通用“稳定币”公开口径、事实溯源、事件去重、原有人工发布审批、禁自动合并等继续有效。
- 本任务与现有 PR #21 直接相关：优先在同一 PR 连续返工，若本机脏工作树/分支冲突需先核对并保存，严禁强推或盲覆盖。
- WorkBuddy 实施后将真实 SHA、同源前后对照、测试 ID、费用与未完事项写回 Issue/PR，并依 `SYNC_PROTOCOL.md` 追加交接；先状态 `READY_FOR_REVIEW`，等负责人确认编辑效果再决定是否合并。

## 本轮验证
- GitHub Issue 创建成功：`https://github.com/xuejh9-png/yipex-growth/issues/22`。
- GitHub PR #21 在本轮读取时为 Open、merged=false。
- 没有实施代码测试（本轮任务范围仅发布需求），`ENGINEERING_NOT_STARTED`。
