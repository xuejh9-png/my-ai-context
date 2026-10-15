# 增长系统失败基线（带测试 ID）— 2026-10-15

- **状态**：`VERIFIED`（干净环境实测，输出原样留档）
- **被测源码**：`github.com/xuejh9-png/yipex-growth` @ `a7f429c`（main）
- **运行环境**：全新克隆到 `/tmp/growth-baseline-20261015`（克隆后 `git rev-parse HEAD` 与
  `git ls-remote` 均为 `a7f429c5b8852ae5c2c1c7bb9e8e4a80970b777e`）
- **运行命令**：`python3 -m unittest discover -s tests -t .`（Python 3.13.12，纯标准库）
- **完整输出**：本机 `/tmp/growth-baseline-20261015-full.txt`（515s）

## 结果

```
Ran 417 tests in 515.368s
FAILED (failures=10, errors=1)
```

## 失败集合（11 项，测试 ID ＋ 真实失败原因）

| # | 测试 ID | 真实失败原因（原样） | 类别 |
| --- | --- | --- | --- |
| 1 | `tests.test_v2_pipeline.PipelineV2Tests.test_gates_and_translation_checkpoint` | `AssertionError: 'FAILED' != 'HUMAN_REVIEW_REQUIRED'` | 干净环境夹具缺失：流水线在到达人工审核前提前 FAILED |
| 2 | `tests.test_v2_pipeline.PipelineV2Tests.test_split_seo_auto_retries_one_truncated_language_with_higher_limit` | `AssertionError: 'FAILED' != 'HUMAN_REVIEW_REQUIRED'` | 同上 |
| 3 | `tests.test_v2_project.V2ProjectTests.test_settings_validate_prices_budgets_and_model_routing`（subTest error='Codex 超时'） | `AssertionError: "Codex 超时" does not match "官网实现的超时需介于 10 和 7200 秒。"` | 文案断言过时（配置校验文案已改） |
| 4 | `tests.test_v3_cancel.OrchestratorCancelTests.test_cancel_carries_a_warning_when_the_process_could_not_be_verified` | 断言 `没能确认并终止那个 Codex 进程`，实际文本 `…实现官进程…` | 文案断言过时（界面词改「实现官」） |
| 5 | `tests.test_web.WorkbenchHttpTests.test_assets_view_skips_the_website_library_scan_unless_asked` | `AssertionError: 0 != 1`（scan 未被调用） | 行为断言与现实现不一致 |
| 6 | `tests.test_web.WorkbenchHttpTests.test_codex_usage_limit_failure_gets_an_actionable_hint` | 断言含 `内建 DeepSeek 实现官`，实际提示语已改写 | 文案断言过时 |
| 7 | `tests.test_web.WorkbenchHttpTests.test_settings_expose_and_save_each_agent_model_and_the_implementer_choice` | `AssertionError: 400 != 200` | 干净环境夹具缺失（settings 校验路径） |
| 8 | `tests.test_web.WorkbenchHttpTests.test_settings_offer_the_workbuddy_relay_and_its_model` | `AssertionError: 400 != 200` | 同上 |
| 9 | `tests.test_v16_topics.PlannerCostGuardTests.test_single_run_cost_ceiling_blocks_the_call`（ERROR） | `project.save_config → self.website(cfg)` 抛 `ConfigurationError` | 干净环境夹具缺失（website 路径校验） |
| 10 | `tests.test_codex_runner.CodexRunnerTests.test_recovery_never_kills_a_live_pid_when_ownership_does_not_match` | `AssertionError: FactoryError not raised` | 进程归属保护分支，条件性红（本机无该进程形态） |
| 11 | `tests.test_editorial_integrity.EditorialIntegrityTests.test_upstream_hash_change_stales_every_downstream_artifact` | `AssertionError: 'FAILED' != 'HUMAN_REVIEW_REQUIRED'` | 干净环境夹具缺失 |

## 使用规则（判回归）

1. **判回归 ＝ 出现"不在上表中的新失败 ID"**；不是比总数。
2. ⚠️ **两次干净环境运行之间失败集合不完全稳定**：2026-10-15 早间的另一次干净环境运行为
   `12 failures + 4 errors`（当日 `TEST_READINESS_2026-10-15.md`），与本表 `10 failures + 1 error`
   的差异主要来自夹具缺失类的时序/路径敏感项。**凡新失败 ID，先重跑一次确认稳定再定性。**
3. 历史记录（未带测试 ID，仅作参考，不可用于集合比较）：
   - 2026-10-13 14:33 本机实测 `5 failures + 1 error`（`CURRENT_TASK.md` 记 `6 failures + 1 error`，两处口径矛盾）。
4. **禁止**用删测试、放宽断言、跳过预算护栏的方式"消红"（D-106）。
5. 修这些失败的正确姿势（沿用工程规范初始化报告的分类）：
   - 文案断言过时 → 更新断言文本，**保留**边界校验；
   - 夹具缺失 → **补测试夹具**，**不得**放宽生产路径校验；
   - 进程归属 → 稳定模拟"身份不匹配 / 已退出"分支。

## 已知修复未做的原因

本表只固化基线，不修测试（修测试须按 D-061 同步约定另行成任务，且逐项带验收）。
