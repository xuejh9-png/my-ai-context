# Handoff 20261019T043000000000Z_workbuddy_stop-runner

- Project: yipex
- Agent: workbuddy
- Timestamp (UTC): 2026-10-19T04:30:00+00:00
- Status: VERIFIED（本地代码 + 浏览器验收；未提交、未推送代码）
- Context revision pinned: `ecc76b7`（my-ai-context `main`）
- Source: `yipex-content-factory` @ `33f577f` + 本次工作副本改动（未 commit）

## Task

负责人报两个界面问题（与 Issue #1 的 P0 重叠，但范围更窄）：

1. **「停止任务」点了不能立刻停**。
2. **「设置 → 高级 → 网页实现方式」选了没用**（他选的是 CodeBuddy CLI）。

## Root causes（已实证）

1. **停止慢的根因**：模型调用是非流式的 `urllib.urlopen().read()`，超时 180 秒；
   worker 阻塞在里面时回不到编排循环顶部，停止位要等这次调用返回才生效。
   外部进程（Codex / CodeBuddy CLI）本来就有 0.25s 轮询，不是瓶颈。
2. **CodeBuddy 跑不起来的根因**：WorkBuddy 桌面版只装 `cli/dist/codebuddy-lite-wb.mjs`；
   而 `bin/codebuddy` 用 `-p` 时先找 `dist/codebuddy-headless`、再回退 `dist/codebuddy`，
   两个都不存在 → 直接 `Cannot find module '../dist/codebuddy'` 退出。
   运行器用的是白名单干净环境，没传 `CODEBUDDY_FORCE_LITE_WB_BUNDLE`，所以必然命中这条路。
   任务 `2026-10-19_稳定币收款…` 的 blocker 就是这句原文（重试 4 次都失败）。
3. **选择「没用」的第二层原因**：下拉 `change` 只切换「接力模型」字段的显隐，**不保存**；
   保存按钮在另一个标签页，提示消息也写到别的标签页，用户看不到反馈。

## Actions / results

- `yipex_factory/cancel.py`：新增 `call_cancellable(fn, job_id)` —— 后台线程执行阻塞调用，
  主线程每 0.2s 检查停止位；命中即抛 `JobCancelledError`。取消优先于「刚好返回」。
- `yipex_factory/orchestrator.py`：`_call_with_retry` 用 `call_cancellable` 包装所有模型调用；
  `run()` 捕获 `JobCancelledError` → `cancel()`（落 FAILED + 中文 blocker）。
- `yipex_factory/web.py`：`job_detail` 新增 `stopping`（= 已请求停止 **且** worker 仍持有该任务，
  防止 worker 意外退出后按钮永久禁用）；`failure` 推导排除 `CANCELLED` 记录（停止不伪装成失败）；
  `BLOCKER_HINTS` 新增 `cannot find module` → 可操作中文提示。
- `yipex_factory/codebuddy_runner.py`：`_sanitized_environment()` 无条件设置
  `CODEBUDDY_FORCE_LITE_WB_BUNDLE=1`（CLI 自带 lite→headless→full 逐级回退，版本兼容）。
- `yipex_factory/web_ui.py`：
  - 停止按钮点击后立刻变「正在停止…」并禁用；面板标题同步；
  - 轮询间隔在 stopping 时 1s（平时 5s）；
  - 「网页实现方式」change 即保存（`saveRunner`），提示写到「高级」标签自己的消息区，并说明
    「下次开始或重试生效，运行中的任务不受影响」。
- 文档：`docs/V3-IMPLEMENTER.md` 新增第七节（CodeBuddy bundle 约束 + 两段式停止机制）。

## Evidence

- `tests/test_v3_cancel.py`：15/15（新增可取消调用 3 项、stopping 可见性 1 项）。
- `tests/test_codebuddy_runner.py`：22/22（含既有 `__dict__` 契约与 UI handler 契约）。
- `tests/test_v3_implementer.py::CodeBuddyBundleTests`：3/3。
- `node scripts/verify-v3-cancel.cjs`：**21/21 PASS**（真实浏览器；含「点停止 → 正在停止 → 下一步」
  全链路、无 JS 错误）。
- 临时浏览器脚本（已删）验证「下拉改完无需点保存即落盘」：4/4 PASS。
- CLI 实测：`--version` → 2.161.0；`-p` 位置参数与 stdin 两种传 prompt 均返回预期结果。
- Python 全量一轮（458 项）：4 failures + 7 errors。其中 8 项是 CodeBuddy 相关，**已修复并单文件复验通过**；
  剩余 3 项为既有基线：
  - `test_recovery_never_kills_a_live_pid_when_ownership_does_not_match`（沙箱禁 `ps`）
  - `test_settings_validate_prices_budgets_and_model_routing`（断言「Codex 超时」，实现文案已是「官网实现的超时…」）
  - `test_codex_usage_limit_failure_gets_an_actionable_hint`（断言提示含「内建 DeepSeek 实现官」，实现写「实现官」）
  - **未重跑全量**（单轮约 13 分钟），如实标注。

## Remaining / risks

- 停止时**已经发出的那一次模型请求无法掐断**：会在后台自然结束，结果丢弃、不写状态。
  代价是最多浪费一次已付费调用；换来任何阶段 0.2s 内停下。这条已写入 `cancel.py` 注释。
- `node scripts/verify-v3-knowledge.cjs` 目前**未全绿**：脚本断言的数字与现状漂移
  （知识库统计卡 5 张、分类 16 项等），与本次改动无关；本次只修了它的两处导航入口
  （V4 接管视图后 `#nav-settings` 不可见）与「网页实现方式」选项数 3→4。
  要全绿需要单独一轮脚本适配，不建议混进功能修复。
- 代码未 commit / 未 push（按 AGENTS：提交权属负责人）。
