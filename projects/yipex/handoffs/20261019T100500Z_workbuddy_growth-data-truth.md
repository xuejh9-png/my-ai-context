# Handoff 20261019T100500Z_workbuddy_growth-data-truth

- Project: yipex
- Agent: workbuddy
- Timestamp (UTC): 2026-10-19T10:05:00+00:00
- Status: **VERIFIED（数据已修正 + 代码已修 + 37 项测试通过）**
- Context revision pinned: `my-ai-context` @ `b25f250`
- Source: `yipex-growth` @ `98403e1`

## 负责人问的那句话，直接回答

> 「这些数据你确认吗？…你的 CRM 有没有做实时更新？」

**不能确认（当时）。** 四个数字里有三个是错的，现在已修。

## 三个缺口（都已用实测证据确认）

### 1. CRM 不是实时更新，而且删除不回传

- `growth_sync_run` 显示：上一次飞书同步是 **2026-10-12 17:52**（全表 655 条），
  之后 7 天没有任何同步。系统里唯一的触发点是界面上那个「同步数据」按钮
  （`POST /api/growth/sync`），**没有定时任务，也没有打开应用自动同步**。
- 更严重：`sync_leads()` 只 insert/update，**从不删除**。
  负责人在飞书删掉的 4 条测试记录，本地一直留着继续计数。
- 实测：飞书现存 **651** 条，本地 **655** 条 —— 差的 4 条正是他删掉的。

### 2. 发布台账不认识「App 内发布」

- `growth_publication` 的官网行只读旧字段 `official_url / official_url_verified`，
  而 2026-10-19 的 App 内发布写的是 `metadata.publish`。
- 结果：今天 17:40 已经真实上线，看板仍是 **已发布内容 0**。

### 3. 工厂删任务，增长库留孤儿行

- `sync_content()` 同样只 upsert。三篇测试任务删掉后，`growth_publication`
  里还留着 3 行 `web:<测试任务>`（属于已删除的任务）。

## 本次改动（`yipex-growth` @ `98403e1`）

| 文件 | 改动 |
| --- | --- |
| `growth/store.py` | 新增 `delete_missing(table, keys)`：只允许对三张镜像表批量删，分批避免 SQLite 变量上限 |
| `growth/service.py` | `sync_leads` 删除源表已不存在的线索；`sync_content` 删除工厂已不存在的内容/发布 |
| `growth/service.py` | `_publication_records` 同时认 `metadata.publish`（status/live_urls/published_at） |
| `growth/service.py` | `_pending_publications` 排除「已上线」，新增 `_undated_publications`；说明文案区分两者 |
| `tests/test_growth.py` | 新增 4 项：发布回流计数、孤儿行清理、飞书删除同步、无日期措辞 |

**安全护栏（重要）**：删除只在「本次是完整读取」时执行 ——
读到 0 条、或本次条数低于上次的一半、或存在 rejected 行，一律不删，
并在同步记录 note 里写明"N 条未删除（本次读取疑似不完整）"。

## 实测前后对比（真实库，非模拟）

| 指标（最近 30 天） | 修前 | 修后 |
| --- | --- | --- |
| 有效线索 | 2 | **1** |
| 原始新增线索 | 7 | **3** |
| 待判定 | 4 | **2** |
| 已判无效 | （0 显示） | **0** |
| 已发布内容 | 0（错） | **1** |
| 发布台账里的孤儿行 | 3 | **0** |
| CRM 记录数 | 655（含已删） | **651**（与飞书一致） |

说明：被删的 4 条里含 1 条「有效」、2 条「待判定」、1 条「无效」，都是测试数据。

## 测试证据

```
python3 -m unittest tests.test_growth  → Ran 37 tests … OK
```

## 未完成 / 待确认 / 已知缺陷

- **未验证**：定时同步。目前仍然只有手动点「同步数据」。是否要加
  「打开应用自动同步一次 + 每 N 分钟一次」属产品决定，未做（涉及飞书调用配额）。
- **已知缺陷**：运行中的 App 仍是旧代码，本次代码改动要**重启应用**才生效；
  数据修正已经落库，立即生效。
- **已知缺陷**：`growth_content.slug` 有两条与线上真实路径不符
  （09-22 记 `stablecoin-receipt-splitting-reconciliation`、09-18 记
  `how-enterprises-pay-overseas-suppliers-with-stablecoins`）。
  目前没有代码用该字段拼链接，未改。
- **待确认**：「有效线索」仍是工作口径（阶段 ∈ SQL / 商机 / 成交），未被业务方正式确认。

## 回滚

- 数据：`.factory/backups/factory.db.20261019-175449.bak`（清理测试任务前）、
  `factory.db.<ts>.before-growth-sync.bak`（本次同步前）。
- 代码：`git revert 98403e1`。
