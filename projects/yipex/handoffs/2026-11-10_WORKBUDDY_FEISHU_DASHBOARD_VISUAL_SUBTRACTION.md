# 2026-11-10 · 飞书双看板视觉减法（执行完成）

依据负责人转达的「YiPex 飞书 CRM 看板视觉减法执行需求」五条执行；范围仅两张目标看板展示层。

## 做了什么

| 项 | 线索转化 `blkPM9OiCzRAEJYP` | 销售业绩 `blkSiv4zVPlKnFoY` |
| --- | --- | --- |
| 组件数 | 15 → 9 | 23 → 16 |
| 删除 | 口径说明、来源填写完整度、阶段口径与数据质量、增长协同观察·数据不足、阶段存量明细、页内标题 | 口径说明、币种与归属口径、行业交易结构·待关联、地域交易结构·待关联、增长协同观察·首次交易未接入、完整净利与净利率·待核验、页内标题 |
| 保留 | KPI×4、漏斗、归属分布、沟通趋势、行业分布、主卡与跟进 | KPI×9、月度 USDT、销售贡献、海外付款、结汇、月度 USDC、客户 Top10/5 |

- 删完两页已无任何纯 `text` 组件。
- 布局按 32:16 主辅节奏重排；客户 Top10 由 32 宽改 48 通栏，修掉客户名截断。两页总高 44 / 58 行，无纵向空洞。
- 13 张指标卡统一 `fontColor #3370ff` + `singleColorTheme singleColor-B`；原 USDC/USD 5 张是无 theme 的黑色。

## 配色依据

「拜访表 副本」`tbliodBfvdYmAtoJ` 的「销售漏斗看板」视图 `vewmEa1WLB`，分组字段 `CRM阶段`：Lead/MQL 紫、SQL/无效线索 橙、商机 青、成交/回流 蓝。未自造色板。

## 三个必须知道的平台约束

1. **`text` 块高度写入后被放大 4 倍**：提交 `h=3` 回读 `12`，提交 `h=4` 回读 `16`。这是删掉页内标题的直接原因——留着会白占一整行。
2. **图表配色只能整套换色板，不能逐段指定**。真实字段是 `viewModel.rules.<type>.colorTheme`（funnel）与 `viewModel.rules.theme.colorTheme`（column/combo/bar/line），值是色板 ID，`rainbowColorSeries@v2` 与 `dashboardEnergeticColorSeries@v2` 实测均生效。按阶段逐段指定会被服务端 schema 拒绝：`seriesRules.<分组值>`、`funnel.colorVisualMap`、`seriesRules.baseSeries.color` 一律返回 `Unrecognized key(s) in object`。
3. **清除颜色字段必须传 `null`**：传空串会留下 `""`，传一个不含该键的对象因深合并无法删除，只有 `null` 能让键真正消失。
4. **图表颜色由负责人本人在网页端维护，执行方不得写入任何颜色字段。** 本轮曾为验证通道临时写入色板，已全部用 `null` 清除并逐块比对零差异。

## 验证

- `python3 tmp/feishu-dash-v14-20261109/fix_layout.py verify` → `ALL_PASS`；9/16 块坐标逐项一致，被删 ID 零残留，`statistics` theme 分组只剩 1 种。
- 截图目检：图表两列对齐，指标卡数字未截断（`qa-lead-open.png`、`qa-sales-check.png`）。

## 未做 / 未验证

- 未动源表、字段、记录、公式、指标口径、权限、前四盘、SLA、机器人、官网；未用 `+dashboard-arrange`。
- 未验证：销售/主管角色 UAT、图表悬浮明细、1440×900 全页目检。本机 Chrome 未授予自动化权限（AppleScript −10004），只能截到可见区域。

## 回滚

`deleted_<dash>_<ts>.json` 存有 11 块完整配置（data_config + 坐标）；`before-subtract_<dash>.json` 是减法前全量快照；`rollback.py` 可重建。不要重跑 `implement.py` / `correct_render.py`。
