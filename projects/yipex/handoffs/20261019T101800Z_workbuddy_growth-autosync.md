# Handoff 20261019T101800Z_workbuddy_growth-autosync

- Project: yipex
- Agent: workbuddy
- Timestamp (UTC): 2026-10-19T10:18:00+00:00
- Status: **VERIFIED（后台同步实跑通过；75 项测试通过）**
- Context revision pinned: `my-ai-context` @ `e340a77`
- Source: `yipex-growth` @ `5e93baf`

## 负责人要的三件事

> 「肯定加啊，三十分钟有点慢了，花钱吗？现在的应用没有显示花钱啊」

1. **加自动同步** → 已加，默认 **5 分钟**一轮。
2. **30 分钟太慢** → 默认 300 秒；可用环境变量 `YIPEX_GROWTH_SYNC_SECONDS` 覆盖（最小 60 秒）。
3. **花不花钱** → **不花钱**。见下。

## 成本口径（明确回答，不留模糊）

| 项目 | 是否收费 | 说明 |
| --- | --- | --- |
| 飞书开放平台接口调用 | **不收费** | 自建应用读写多维表格按次不计费，只有频率限制（QPS / 分钟级） |
| 一次同步的实际消耗 | 约 **2 次请求** | 651 条 ÷ 每页 500 条 = 2 页 |
| 5 分钟一轮的日调用量 | 约 **576 次/天** | 远低于飞书的限流阈值 |
| DeepSeek 模型调用 | 收费 | 只有生成文章才产生，记在任务成本里，跟 CRM 同步无关 |

所以「应用里没有显示花钱」是正常的 —— 这件事确实不产生费用。

## 实现（`yipex-growth` @ `5e93baf`）

- `FactoryApp.start_auto_sync()`：守护线程，启动 20 秒后先跑一次，之后每 5 分钟一轮。
- 失败退避：2 倍递增，最长 30 分钟；成功立刻回到 5 分钟。
- `FactoryApp.sync_growth()`：手动按钮与后台同步**共用一把锁**，并发时直接返回
  「上一次同步还没结束」，不会两次全表读同时写库。
- `/api/growth/overview` 增加 `sync` 字段：`enabled / interval_seconds / last_run_at /
  last_success_at / last_status / last_error / next_run_at / runs / failures`。
- 界面「数据截至」改为**上次同步成功时间**（之前是页面生成时间，看起来像实时数据，实际不是），
  并追加「自动同步：每 5 分钟（下次 …）」和「飞书接口不按次收费」。
- 同步接口保留旧返回结构（`content` / `leads` 仍在顶层），两处按钮无需改动。

## 实测

```
start_auto_sync(interval_seconds=300, initial_delay=1) 后逐秒观察：
   8s runs=0（同步进行中）
  24s runs=1 status='ok' next=+5min
一轮实际耗时约 16 秒（飞书全表 651 条 + 工厂内容）
```

界面校验（临时端口起同一份代码）：页面含「飞书接口不按次收费 / 自动同步 / 尚未同步 CRM」，
`/api/growth/overview` 返回 `sync` 字段，`已发布内容=1`。

## 测试证据

```
python3 -m unittest tests.test_web tests.test_growth tests.test_publish
→ Ran 75 tests … OK
```

新增 4 项：状态记录、并发拒绝、飞书凭据缺失要如实上报、间隔与下次时间上报。

## 未完成 / 已知缺陷

- **必须重启应用**才生效（运行中的进程仍是旧代码）。
- 未做「整点/秒级」实时同步：飞书多维表格没有推送订阅，只能轮询；
  5 分钟是轮询成本与新鲜度的折中，再快收益很小。
- 同步期间（约 16 秒）界面数字不会变，属正常；`sync.runs` / `last_run_at` 可判断是否在跑。

## 回滚

`git revert 5e93baf`。
