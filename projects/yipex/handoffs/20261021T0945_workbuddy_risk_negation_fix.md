# 2026-10-21 · 风险门误报：品牌介绍文被判「禁止发布」

- 代码：`yipex-growth` main @ `1e12cae`（**在 v0.6.5 tag 之后**，未进该 tag；版本号按负责人要求未动）
- 起因：负责人截图 ——「为什么它被标记成不能发布了而且不给原因。但是这个是 yipex 的介绍文章。
  你这样肯定不行啊，就是不发不可能。你就不能做一个去敏之类的吗」

## 根因
品牌文里有一句**免责声明**：
「这些数字对应的是 Deck 中展示的特定案例，**不代表所有国家、币种和通道**都具有完全相同的速度或成本。」
`risk.py` 的红词表里有「所有国家」，旧实现是纯子串命中 → 整篇判 Red「禁止发布」，
X 连生成都不让；列表又只显示「待生成」，看不出是被规则拦了。

## 修法
1. `risk.py` 新增**否定/免责语境**识别（`NEGATION_PREFIXES`：不代表 / 并不代表 / 并非 / 并不是 /
   不等于 / 不意味着 / 不是 / 不支持 / 不覆盖 / 未覆盖 / 不适用于 / 不保证 / 不能保证 / 无法保证 / 不承诺）。
   红词命中时若前面是否定语境 → 按「语境命中」处理：**升 Yellow + 强制人工确认**，不直接阻断。
   肯定式主张（「覆盖所有国家」）和「不代表我们不能覆盖所有国家」这类转折**仍然 Red**。
2. `service.articles()`：0 条候选且 `publish_safety=blocked` 时，列表状态改「不可发布」并带 `reason`。
3. UI：卡片直接写「X 不能生成：<原因>」，红色徽标；不再只显示无解释的「待生成」。

## 真实验证
- 品牌文 `web-enterprise-stablecoin-payments-emerging-markets`：
  `publish_safety: blocked → needs_approval`；风险明细标注 `所有国家:negation`、`洗钱:education`。
- 已为它生成 X：`explain-01`（279 加权字符）、`answer-01`（258），`qa.ok`，待人工确认。
- 列表实测：该文回到「待办」第一位，显示琥珀色「可打开 X」；已发布 4 篇仍在最后。

## 测试
- `tests.test_distribution` **114 项 OK**。新增：
  `test_negated_coverage_claim_is_not_blocked`、`test_affirmative_coverage_claim_still_blocks`、
  `test_list_says_why_a_channel_cannot_generate`。

## 说明（口径）
- 这不是「关掉安全门」：否定语境仍要人工确认，自动发布仍然不给。
- 顺带修掉自己引入的一处回归：`overview()` 的 `channels` 被误替换，已还原（4 个用例因此报错）。
- 未验证：真实发帖到 X；英文侧的红词覆盖仍以中文词表为准（英文「all countries」不触发，属既有边界）。
