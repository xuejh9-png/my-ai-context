# 0.7.2 方案 B：两次调用与独立审稿（2026-11-05）

状态：`READY_FOR_REVIEW`。Issue #22 返工，分支 `feat/editorial-v072`，提交 `eb4818d`；PR #21 保持 Open，未合并 main、未发布。

## 做了什么

- 一次点击 → 生成器 → **独立审稿 API**（同一批原文/事件台账/候选，不看第一轮评分/排名）→ 仅 KEEP/合格 REVISE 推荐。
- 新 `prompts/topic_reviewer.md`（0.1.1）；`topic_planner.md` 加稳定币产业硬门槛（0.9.0）；程序另查证据原文是否出现稳定币/USDC，防止代币化存款、银行间结算、一般支付技术按类比放行。
- 审稿失败 `REVIEW_INCOMPLETE`：保留第一轮与费用，`top=[]`，第一轮候选只供查看；`retry_review` 只重发审稿，不重复生成。部分返回 `REVIEW_PARTIAL`。
- 生成/审稿分别记 usage 与费用；第二次调用前检查本批剩余预算。
- 卡片使用审稿后标题；展开显示第一轮标题→修订、审稿依据、行业故事/稳定币关联；失败项不推荐；UI 提供“只重试审稿”。

## 真实验收

固定 15 源（同一 source_ids/content_hash）：
- 旧单轮 v0.7.2 `plan_0a6dfef9a93142f38018087f8dbcde16`：3 推荐，¥0.2148。
- 新两次调用 `plan_fba1cd37ac834bdaa15e54fa9ff05b39`：2 推荐，¥0.1995（生成 ¥0.1538 + 审稿 ¥0.0457）。
  - Circle Q3：REVISE，标题改为「Circle 盈利季度裁掉约 5% 员工，储备收入下滑 8%」。
  - ACI/Circle 哥伦比亚：KEEP。
  - 汇丰/Uber、香港 EnsembleTX：RESEARCH（原文无稳定币直接变化）。
  - 未凑 4，明确未达。

热点入口 `plan_a0ddee067c53453e8c3317ed0aea051d`：15 源、10 独立事件、审稿 COMPLETE、**0 推荐**，¥0.2157；币安候选因公开口径（正文提及 USDT）被拦，印度支付 API 因原文无稳定币被程序降级，Visa/香港/汇丰等被审稿判 RESEARCH，其余 DROP。

标题→Brief→Writer：任务 `2026-11-05_circle-准备金收入下滑-usdc-交易量与流通份额出现背离`，审稿后标题进入 Brief/Writer，开篇围绕流量 vs 存量；未批准未发布。

证据：`yipex-growth/docs/20261105_V072_TWO_PASS_REVIEW.md`、`docs/v072-review-20261105/`。

## 测试

- 专项 99 项通过；两轮夹具修复后 hot 18 / story 23 项通过。
- 全量分模块 714 项；既有 7 项失败 ID（article_reliability 1F2E、codex_runner 1F1E、publish 1E、uat 1E）保持一致，未新增。
- `node --check` 通过。

## 限制

- 两次调用同厂商，不是跨模型独立；审稿仍是模型判断，程序只校验字段/来源/数字/公开口径/阶段。
- 固定 15 源 2 推荐、热点 0 推荐，均未达 4；没有补低质项。
- 编辑质量、标题是否值得打开仍待负责人逐项判断。
- 未改官网、未发布、未创建批准稿、未改账号/凭据。

## 回滚

revert `eb4818d`（或整个 `feat/editorial-v072`）回到单轮 v0.7.2；无数据库迁移；旧候选因策略 1.6 自动标记需重新生成。
