# 0.7.1 稳定币事件级选题与新闻源扩充（2026-11-04）

状态：`READY_FOR_REVIEW`。代码已推送到 `yipex-growth` 的 `fix/story-editorial-071`，提交
`b70cf64beabe6442b1a480cadf5f0b4ef8672f83`；未合并 PR #20、未升级版本、未改官网、未发布文章。

## 做了什么

- `prompts/topic_planner.md`：开头明确 YiPex 是 B2B 稳定币跨境支付/交易内容工作台；核心转向稳定币支付/收兑付、跨境资金流、流动性/兑换、支付网络、资产安全、相关监管；Web3/钱包/链上风控/RWA/DeFi 只取真实支付影响。新增指标口径（链上转账量≠真实商贸支付量、行业总量≠YiPex 数据、不同基期不可直接比较）。
- 事件台账：新增 `event_ledger` / `event_key`；至少 8 件不同真实事件；同一事件多篇报道合并、一个事件只算一个推荐；推荐目标 4–6、4 为最低交付；不足时返回 `INSUFFICIENT_EVENTS` / `INSUFFICIENT_RECOMMENDATIONS` / `INVALID_EVENT_LEDGER`，不凑数、不追加付费模型轮次。
- 新闻源：新增 Cointelegraph 稳定币专题 RSS、PANews 官方 RSS（`/rss.xml?lang=zh&type=NEWS`）、TechFlow 官方 RSS、Chainalysis 研究列表；CryptoSlate/TRM Labs 实测 403、RWA.xyz/Visa Allium 数据应用未提取到可复核口径，保留失败/未启用状态。
- 研究扩容：原文上限 16，来源不足时扩到 22 与 7 天窗口；界面显示发现/独立/过门槛/推荐数量，低于 4 题或少于 8 事件显示“本批未达到最低交付”。

## 真实联网验收（同日 2026-11-04）

| 批次 | 计划 ID | 独立事件 | 推荐 | 费用 |
| --- | --- | --- | --- | --- |
| A | `plan_31112a47766c4d1fb06c64ab2942da3a` | 10 | 4 | ¥0.1358 |
| B | `plan_dcdd84cd61f742e8a0d5a5ca72eda564` | 9 | 4 | ¥0.1484 |

两批各推荐 4 个不同事件。程序把 Binance 复盘与冻结比例合并为一个事件，未把 Mercado Bitcoin 误并入；另有 2/3 推荐样本正确返回不足状态。

证据与限制：
- https://github.com/xuejh9-png/yipex-growth/blob/fix/story-editorial-071/docs/20261104_STABLECOIN_EVENT_SELECTION.md
- `docs/stablecoin-events-20261104/batch_20261104_1730.json`
- `docs/stablecoin-events-20261104/batch_20261104_1735.json`
- 界面实拍：`ui_success_batch.png`；`ui_shortfall_sample.png` 为注入样张，仅验证不足文案。

## 验证

- 分五组跑完 700 项测试（新增 11 项）；新增测试全部通过。
- 既有失败集合与 `git archive HEAD` 基线一致：UAT `KeyError: registered`；article_reliability/publish 的 WorkBuddy `mkdir` `FileExistsError`；codex_runner 的 `ps` 权限/进程归属。未新增失败。
- 界面截图 1440 宽、4 张卡片、事件统计可读；`node --check` 通过。

## 限制

- 事件聚类是保守启发式（同日、同攻击语义、共享实体才合并）；其他同事件拆分仍依赖模型台账与人工判断。
- 标题数字单位校验偏严格：标题“3800 万” vs `title_value`“3800 万美元”会被拦，未放宽。
- CryptoSlate/TRM 仍 403；RWA.xyz/Visa Allium 未启用。
- 编辑质量仍需负责人验收；工程绿灯不等于内容达标。

## 回滚

普通 revert `b70cf64` 并重跑测试；无数据库迁移、无版本升级、无官网/S3 发布。
