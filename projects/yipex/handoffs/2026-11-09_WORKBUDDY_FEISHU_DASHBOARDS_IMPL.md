# YiPex 飞书 CRM 双看板实施记录｜2026-11-09

> 状态：**IMPLEMENTED_IN_FEISHU / BROWSER_UAT_NOT_VERIFIED / PERMISSION_NOT_CONFIGURED**
> 依据：`YIPEX_FEISHU_CRM_DASHBOARDS_REQUIREMENTS_20261109_V1.0.md`

## 1. 做了什么

在 Base「YiPex LTC」（`UBMMbQ7mDaUNztsre3QcH5S5nBg`）内新建两张**原生仪表盘**：

| 看板 | dashboard_id | 组件数 |
| --- | --- | --- |
| 线索转化看板 | `blkPM9OiCzRAEJYP` | 11 |
| 销售业绩看板 | `blkSiv4zVPlKnFoY` | 11 |

既有 4 张仪表盘（总 / 毕 / 余 / 丁）**未触碰**，作为「销售阶段看板」保留原样。
**未改动任何表结构、字段类型或记录**，全部为只读引用 + 新建视图。

## 2. 组件与口径

### 线索转化看板（数据源：拜访表 副本 `tbliodBfvdYmAtoJ`）

- KPI：线索池 651 / 商机 255 / 成交 75 / 回流 36
- 图表：各阶段存量（CRM阶段）、来源分布、按周新增趋势（第几周）、按销售线索量（人员）、按行业分布
- **不显示跨阶段转化率**：`CRM阶段` 是当前状态快照，表内无阶段变更时间戳，无法构成同 cohort 分子分母。

### 销售业绩看板

- KPI：成交客户 59 / 已入网客户 87 / 累计充值交易额 174,272,474.71 / 累计兑换净利 57,443.17
- 图表：月度充值交易额（`月` 公式字段，2025-08～2026-09 共 14 个月）、客户交易额 Top10、按销售成交客户数、入网进度分布、按行业成交客户
- 口径：成交客户 = 客户表 `是否合作` 含「已入网，并产生交易」；交易额只取 `状态=成功` 的实际流水，不用报价或预计流水；净利取流水表内既有利润公式结果。

## 3. 实施中的技术发现（可复现）

1. **`是否合作` 字段存在重复/多余选项**（「已入网」「确定合作，待入网」各出现两次，另有「总计拜访数量」29 条）。
   用 `operator: is` 精确匹配「已入网，并产生交易」时接口返回 `API error: [1]`；改用 `contains` 后正确返回 59。修改口径前需先清理该字段选项。
2. **仪表盘 text 组件会吞掉 `\n`**（`\r\n` 只剩 `\r`，`\u2028` 原样保留但不可依赖），Markdown 换行不可用。改为标题、口径说明拆成两个 text 组件。
3. **`日期` / `添加时间` 字段存在 1970 异常值**，导致 min/max 失真（如充值流水 max 显示 1970/01/22）。趋势图必须走 `月` / `第几周` 公式字段，不能直接用原始日期字段。

## 4. 未完成 / 风险（需业务方决定）

1. **权限未配置（阻塞项）**：该 Base `is_advanced = true`。Reader 角色的 `dashboard_rule_map` 目前只含「仪表盘-总」，新建两张看板对 Reader **默认不可见**；且 Reader 对「入网进度」为 `no_perm`，该饼图对 Reader 为空。
   权限配置属于变更账号权限，按 AGENTS.md §11 未擅自修改，需明确「谁能看哪张」后再执行。
   另：销售业绩看板含跨人员数据（按销售成交客户数、客户 Top10），按需求 §6 应只对主管/管理角色开放。
2. **浏览器 UAT 未做**：无头浏览器无飞书登录态，只能完成 API 层校验（22 个组件 `dashboard-block-get-data` 全部返回非空且与 data-query 逐项一致）。界面渲染、点击下钻、实际筛选未人工验证。
3. **数据质量缺口**（未修改生产数据）：
   - `来源`：651 条中 649 条为空，来源分布实际只有「官网留咨 1 / 渠道 1 / 空 649」
   - 客户表 `是否合作` 含错误选项「总计拜访数量」29 条
   - 拜访表 `已联系时间` 0 条、`推进状态` 650 条空、`流失·回流原因` 651 条空 → 停滞/流失分析暂不可做
   - 客户表地区字段「1」仅 49/459 有值 → 未做业务地区分布
   - `Lead Grade` 650/651 为 C，评分体系未实际使用
4. **未做按人交易额**：流水表 `所属人` 为 lookup 字段，`data-query` 不支持以其分组，仪表盘可否用未验证；销售业绩按人维度只做到「成交客户数」。

## 5. 回滚

删除两个新建 dashboard，无表结构变更、无数据写入：

```
lark-cli base +dashboard-delete --base-token UBMMbQ7mDaUNztsre3QcH5S5nBg --dashboard-id blkPM9OiCzRAEJYP
lark-cli base +dashboard-delete --base-token UBMMbQ7mDaUNztsre3QcH5S5nBg --dashboard-id blkSiv4zVPlKnFoY
```

## 6. 入口

- 线索转化看板：`https://yeepay.feishu.cn/base/UBMMbQ7mDaUNztsre3QcH5S5nBg?table=blkPM9OiCzRAEJYP`
- 销售业绩看板：`https://yeepay.feishu.cn/base/UBMMbQ7mDaUNztsre3QcH5S5nBg?table=blkSiv4zVPlKnFoY`
