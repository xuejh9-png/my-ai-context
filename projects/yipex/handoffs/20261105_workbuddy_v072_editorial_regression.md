---
title: "WorkBuddy · 0.7.2 编辑质量返工交接（Issue #22）"
date: 2026-11-05
author: WorkBuddy
repo: yipex-growth
branch: feat/editorial-v072
commit: 7c466b9
status: READY_FOR_REVIEW(工程) / EDITORIAL_NOT_ACCEPTED(内容)
---

# 0.7.2 编辑质量返工（Issue #22）

## 结论

按 Issue #22 最新 P0 指令完成四类返工：研究选材、二审独立性、证据状态自证、普通合作/演示误放行、摘要式标题。
PR #21 保持 Open；**未合并 main、未发布官网/文章、未重打包 App、未改官网/CRM/数据库结构/凭据**。

## 改了什么

1. **研究层分层选源**（`research.py` + 新增 `industry.py`）：先按稳定币产业价值分层
   （direct / industry / indirect / unrelated / noise），再按新鲜度；间接题材不删除只排后。
   `collection_stats.selection_audit` 输出候选构成、跳过原因、真正相关来源数、
   不足归因（素材/读取/预算）。
2. **二审去锚定**（`_review_candidate_payload`）：移除首轮 `industry_insight`、`information_gain`、
   `support_check`、`eligibility`、`writability`；改为事件事实、候选标题/论点、
   按候选绑定的原文 `source_excerpts`、标注 `generator claim, not evidence` 的待核查主张。
3. **取消自证变 supported**（`_claim_verification`）：KEEP/REVISE 不再无条件写 supported；
   逐条比对 `claim_checks` 与原文短摘录，覆盖不足或定位失败即 `needs_research` 并退出推荐。
4. **A/B/C 三道门槛**（`insight_gate`）：A 稳定币词与产业动作同句；B 通行机制需可核新事实、
   竞品公告需可核竞争变化；C 宣布/演示/试点不得 `full`。
5. **多事件趋势**：`story_scope=regional_trend` 必须有 ≥2 个台账事件，否则降 RESEARCH。
6. **摘要标题**：`headline_shape` 识别「机构+冒号+数字」「财务数字并排」；有行业指标
   （份额/流转/发行量）不误伤。命中后不进入推荐，需人工改写。
7. Prompt 0.9.1 / 0.2.0；选题卡片新增「标题抓住的变化」与摘要提示。

## 真实验收（隔离空 registry）

- 固定 15 篇回放：15 可读、**6/15 内容哈希一致**、9/15 页面正文已变（逐篇记录）。
- 热点：`plan_d85f7205cf2a4a90b11cc73876a6880c`，1 推荐、9 事件，¥0.1557+¥0.0951。
  推荐：`USDC 跑了 79% 的交易量，却只占 27% 的流通份额`
- 灵感：`plan_1d465f7fba8848f2a5f50c02a963415d`，2 推荐、9 事件，¥0.1403+¥0.0809。
  推荐：`币安盗损冻结的 28.5 亿美元，几乎全是稳定币`、
  `USDC 交易量份额升到 79%，Circle 的储备收入和市场份额却在缩`
- **两批合计 3 条，明确未达 4 条，不凑数。**
- ACI/Circle 概念演示、Tereina/SAP 合作 → RESEARCH；HSBC/Uber、香港 EnsembleTX → DROP。
  上一轮 ACI 被判 KEEP 并推荐，这是本轮修复的编辑回归。
- 真实新素材：发现 115 条、选中 15 条（11 direct / 2 indirect / 2 unrelated）、0 推荐，¥0.2312。

## 测试

- 改动前基线 715 项、7 项既有失败；改动后 **727 项**（含新增 12 项回归），
  **失败集合与基线一致，未新增**。
- `test_stablecoin_events` 38 项全过；`test_distribution` 分模块超时、单独复跑 126 项全过。
- 既有失败 ID：article_reliability 3、codex_runner 2、publish 1、uat 1。

## 遗留 / 风险

- 固定材料只能保证同一 URL，不能保证字节级同源（9/15 已变）。
- 两个入口对币安素材结论不同（灵感批次公开口径含 USDT 被拦），需负责人决定是否接受。
- 摘要标题降级后 `commit()` 仍要求 PASS，人工改标题后建单需另开任务。
- 内容仍未通过编辑验收：本轮只证明「不该推荐的被拦住」，不证明「留下的都值得读」。

## 回滚

`git revert 8d4e067 7c466b9`，或 `git checkout a247794 -- <改动文件>`；
无数据库迁移；不影响历史批准稿与发布授权。

## 证据

代码仓库：`docs/20261105_V072_TWO_PASS_REVIEW.md` §11（含 `docs/v072-review-20261105/` 原始 JSON）。
