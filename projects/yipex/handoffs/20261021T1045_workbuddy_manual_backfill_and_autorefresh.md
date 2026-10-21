# 2026-10-21 · 手工帖补登 / 「我已发出」报错 / 状态文案 / 自动刷新

- 代码：`yipex-growth` main @ `1d2317b`（在 v0.6.5 tag 之后；版本号未动，按负责人要求）
- 起因：负责人连续四条反馈
  1. 品牌置顶帖 2026-10-20 就发过（还置顶了），工作台却当作没发；
  2. 点「我已发出，标记已发布」报「本条内容尚未通过审核/确认，不能再次发帖」；
  3. 首页「X: 已发布 1 条」——「已发布一条就是已发布」；
  4. 首页「2 个文章渠道等待发布或确认」看不懂指什么；
  另加：页面应自己更新状态，不用手动刷新。

## 改动
- **补登**：`record_manual_publish()` + `/api/distribution/articles/<job>/manual-publish` + 界面「补登为已发布」折叠表单。
  用于「确实手工发过、但不是从这里生成的帖子」：`content_mode=manual`、`evidence_source=human_confirmed_backfill`、
  不写 landing_url / UTM、不冒充 Post ID；一篇文章只补登一条。
- **修按钮撒谎**：`confirm_x_web` 现在允许 `NEEDS_HUMAN_APPROVAL`（点「我已发出」＝确认 + 登记，
  先原子推进 READY_TO_PUBLISH 再走 PUBLISHING→PUBLISHED）。旧实现只放行 READY/SCHEDULED，
  而界面在待确认时也显示这个按钮。
- **文案**：`_channel_summary` 的 business_state 从「已发布 N 条」改为「已发布」。
- **待办点名**：`overview()` 的 todos 增加 `items`（渠道名在前，界面截断也不会丢渠道）。
- **自动刷新**：首页与分发列表每 15 秒静默刷新；数据未变不重绘；`document.hidden` 或正在输入时不刷。

## 真数据
- 品牌文 `web-enterprise-stablecoin-payments-emerging-markets`：
  补登 2026-10-20 置顶帖（内容取自负责人截图的真实推文），X 变「已发布」，列表自动沉到底部已发布区。
- 首页待办从「2 处」变「1 处」，并点名：`微信公众号 · 企业稳定币收款后，如何进行多订单分账与自动对账`。
- 未连接渠道那条也点名：`微信公众号`。

## 验证
- `tests.test_distribution` **118 项 OK**（新增：待确认可登记、手工补登、待办点名、自动刷新）。
- 真实 Chrome：首页副标题「共 9 篇文章 · 12 条渠道内容 · 每 15 秒自动更新」；
  17 秒内 overview 请求 1 → 2（轮询生效）；console error 0。

## 边界
- 补登不产生追踪链接，所以这条帖子永远无法归因到官网访问；统计里按「已发布」计入，不按「有归因」计入。
- 自动刷新只覆盖首页与列表；详情页不自动重绘（避免打断正在编辑的内容）。
