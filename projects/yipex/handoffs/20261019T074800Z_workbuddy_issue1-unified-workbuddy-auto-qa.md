# Handoff 20261019T074800Z_workbuddy_issue1-unified-workbuddy-auto-qa

- Project: yipex
- Agent: workbuddy
- Timestamp (UTC): 2026-10-19T07:48:00+00:00
- Status: **VERIFIED（本地代码 + 真实 Mac App 服务 + 浏览器验收）**；正式 S3 发布 **UNVERIFIED / 待授权**
- Context revision pinned: `9b2f181`（my-ai-context `main`）
- Source: `yipex-growth` @ `33f577f` + 本次工作副本改动（**未 commit**，按 AGENTS §11 等负责人批准）

## Task

执行 Issue #1 最新三块（2026-10-19 14:34 负责人确认 + 13:19 P0）：

1. 删除独立的第 9 步人工网页验收；
2. 内容 FAQ 必须在网页实现之前准备完整；
3. 网页实现后自动技术检查。

同时收口 13:19 的 WorkBuddy 默认/统一入口/模型列表 P0，并让当前第 8 步 job 真正跑完。

## Root causes（已实证）

1. **设置页模型下拉空白**：V4 导航 `web_ui_distribution.showView('settings')` 只切视图，
   没有调用旧脚本的 `settings()/renderSettings`。设置页是空壳：模型 select 0 项、
   实现方式停在静态默认 `codex`。与模型清单/后端无关。
2. **第 8 步 CodeBuddy 失败**：桌面版只装 `dist/codebuddy-lite-wb.mjs`，旧进程未带
   `CODEBUDDY_FORCE_LITE_WB_BUNDLE=1`，CLI 直接 `Cannot find module '../dist/codebuddy'`。
   本次运行 attempt 8 已用该变量成功。
3. **批准正文「缺 2 段」是误报**：FAQ 折叠按钮 `<span aria-hidden="true">+</span>`
   被 `html_text` 当成可见正文，导致「问题+答案」比对失败。页面本身 5 条 FAQ 全在。
4. **双实例会误回滚在跑任务**：第二个服务启动时把 CODEX_RUNNING 当成崩溃遗留，
   走人工接力的 `recover()` 直接回滚官网并重置状态。已复现并修复。
5. **第 9 步人工验收**：`gates.required` 仍包含 browser_qa/mobile_qa，
   `FactoryApp.complete` 仍强制人工记录；第 9 步标签仍是「最终 QA」。

## Changes

### 统一 WorkBuddy / 模型
- `project.py`：默认 `implementer.runner='workbuddy'`；旧 `codex` 配置一次性迁移
  （`.factory/backups/project.json.<ts>.bak` + `.factory/migrations.json` 审计）；
  显式 `deepseek`/`codebuddy` 不覆盖。
- `workbuddy.py`：模型清单优先读 `~/.workbuddy/cache/acc-product-config-v3.json`，
  回退 `product.json`；本机 41 个可用模型；默认按版本选最新 DeepSeek
  （当前 `deepseek-v4.1-flash`）；提供 `auto_capability()`。
- 新增 `workbuddy_runner.py`：`WorkBuddyRunner` 继承 CodeBuddyRunner，
  `--model` 取 `workbuddy.model`；无 CLI/密钥时退回人工接力。
- `codebuddy_runner.py` + `codex_runner.py`：执行回执记录 CLI init/modelUsage 的
  `runtime_model` / `runtime_models`。
- `web_ui_distribution.py`：设置页切换时调用 `window.yipexOpenSettings()`（根因修复）。
- `web_ui.py`：只显示一个 WorkBuddy 入口 + 模型下拉；Codex/内建/CLI 收进「开发者高级」；
  模型 0 项时显示原因而不是空白；删除「实际未核验（人工接力路径工厂控制不了…）」等提示词式文案。

### 状态互斥 / 队列
- `web.py::_public_job` 新增 `effective_status`、`queue_position`、`next_action`；
  队列优先于失败；`can_retry` 在排队时为 false；`WEBSITE_QA` → `next_action='publish'`。
- `JobQueue.submit` 重复提交不再放第二个队列项（幂等）。
- `web_ui.py` 只渲染一个主面板；`implPanel` 只显示「实际执行模型」或「期望模型；尚未执行」。

### 取消人工验收 / 自动技术检查
- `gates.py`：browser_qa/mobile_qa 固定为 LEGACY（历史审计，不再要求）；
  新增 `auto_technical_qa` 门（读 `metadata.site_qa.ok`），并加入 done_ready 必需项。
- `FactoryApp.complete`：不再要求人工逐语言/逐视口记录，只看 `site_qa.ok`。
- `web.py::pipeline`：`qa=自动技术检查`、`complete=官网发布与线上验证`。
- `web_ui.py`：删除人工验收表单与「我已完成浏览器验收」按钮；
  第 8 步「网页实现与自动检查」、第 9 步「官网发布与线上验证」；
  `WEBSITE_QA` 状态标签「待授权发布」；不再展示模型自述长文。
- `site_qa.py`：新增 `faq_landed` 检查；统计 12 项；移除「仍需人工打开网页」文案；
  重跑检查时同步更新任务 blocker。
- `textcheck.py`：`html_text` 忽略 `aria-hidden="true"` 装饰元素（修复 FAQ 误报）；
  新增 `faq_pairs()` 解析中英 FAQ。

### FAQ 前置冻结
- `pipeline_v2.approve_package`：解析中英批准稿 FAQ；任一侧为空或数量不一致
  → 拒绝进入网页实现（`FAQ 未准备完整` / `FAQ 中英数量不一致`）；
  记录 `faq_counts`；`CODEX_TASK.md` 写明条数并要求逐条渲染。
- 当前 job 已补记 `faq_counts={'zh':5,'en':5}`、`faq_frozen_at`。

## Evidence

- 当前 job（`2026-10-19_稳定币收款…`）：
  - `state=WEBSITE_QA`、`state_label=待授权发布`、`next_action=publish`；
  - `codex/execution.json` attempt 8 `SUCCEEDED`，`runtime_model=deepseek-v4.1-flash`；
  - `site_qa` 12/12 通过：`自动技术检查 12 项全部通过`；
  - blocker：`网页实现已完成。 自动技术检查全部通过；正式发布需要生产环境授权。`
  - 中英 FAQ 各 5 条，页面逐条命中。
- 设置页（浏览器实测 127.0.0.1:4180）：
  - `#workbuddy-model` 41 个 option；默认 `deepseek-v4.1-flash`；
  - 选中 `deepseek-v4-pro` → 保存 → 冷启动 App → 仍为 `deepseek-v4-pro` → 再切回 `deepseek-v4.1-flash`；
  - `auto_technical_qa` 与 `workbuddy` capability 均正常；无 JS 错误。
- 详情页：`manualSelects=0`、`completeButtons=0`、无「控制不了」等提示词文案。
- 测试：
  - 148 项关键集全过：
    `test_web` / `test_v15_gates` / `test_v3_site_qa` / `test_v2_pipeline` /
    `test_v3_assets` / `test_workbuddy_unified` / `test_ui_settings_save` / `test_resume_retry`
  - `test_v3_implementer` 34 项（3 项断言已按新口径更新后通过）；
  - `test_codebuddy_runner` + `test_v3_cancel` 34 项全过。
- 修复双实例：`serve()` 在端口被占但无心跳时等待并拒绝再起实例；
  启动恢复对自动执行走进程身份核验，人工接力才走 `WorkBuddyHandoff.recover`。

## Incident / cleanup

- 为截设置页建过 `/tmp/YiPexGrowthQA.app` 临时壳，被负责人看到 Dock 图标；
  **已删除**（含 Saved State/Preferences/Caches），桌面只剩 `YiPex Growth.app`。
- 该临时壳因心跳超时曾起第二个服务，误回滚了正在跑的 attempt 6；
  部分产物归档在 `_归档/失败运行-20261019-1402/`，官网已恢复干净（`949d2e5`）。

## Remaining / risks

- **未验证**：正式 `deploy-s3.sh --yes` 上传、线上 URL Smoke Test、CDN 旧内容检查、
  上一版回滚证据 —— 需要负责人明确生产发布授权。当前第 9 步只显示「待授权发布」，
  **不会自动上传**。
- `deploy-s3.sh` 的快照真实性（Issue 14:34 指出：当前脚本可能在发布后 tar dist 当旧版）
  尚未修改；在接入自动发布前必须先修。
- 代码未 commit/push（AGENTS §11：提交权属负责人）。本 handoff 记录工作副本状态。
- 历史人工验收记录保留只读；新任务不再要求填写。

## Next（给 ChatGPT / 架构）

1. 先修 `deploy-s3.sh` 的「发布前基线快照」与回滚证据，再做自动发布。
2. 生产授权确认后，接第 9 步：发布 → 线上 URL/正文/FAQ/canonical/hash 检查 → 自动打开；
   任何硬问题不得显示已发布。
3. 若要做自动化浏览器多视口，复用仓库 `verify-v73.mjs` / Playwright，不新增第二套。
