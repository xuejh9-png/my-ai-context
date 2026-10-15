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

---

# 2026-10-15 下午补充（以本节为准）：真机对照基线 + 四类分类（D-064）

## 一、两条基线并存（对照用）

| 基线 | 被测 SHA | 运行环境 | 结果 | 输出留档 |
| --- | --- | --- | --- | --- |
| **真机基线**（新增，2026-10-15 下午） | `4ce7a22`（用户机器工作区） | 用户本机（含全部同级目录） | `Ran 417` → **failures=6, errors=1**（7 项） | `/tmp/growth-local-baseline-20261015.txt` |
| 干净环境基线（上一节） | `a7f429c`（全新克隆） | /tmp 干净克隆 | `Ran 417` → failures=10, errors=1（11 项） | `/tmp/growth-baseline-20261015-full.txt` |

**运行命令（两条一致）**：`python3 -m unittest discover -s tests -t .`

**差异解读**：11 项干净环境失败 = 7 项真机也失败 ＋ 4 项只在干净环境失败（缺同级目录/夹具）。
真机 7 项与历史记录（`5F+1E` / `6F+1E`）**同一量级**，即真机失败集合是"现有失败集合"，历史数字缺测试 ID 无法逐项比对。

## 二、四类分类（全部 11 项，不豁免任何一类）

### ① 网站联调依赖 —— **0 项**

当前 11 项失败**没有一项**需要"等官网上线"才能处理（全部是本地单元/集成测试）。
按 D-064：独立单元测试、数据安全 / 预算 / 状态机异常**不能**以"官网尚未上线"豁免。

### ② 独立测试夹具 —— **7 项**

**2a. 真机＋干净环境都失败的 3 项**（根因：`资料路径不存在：shared_resources`，即
`../Yipex资源` 目录不存在；`project.py:128` 校验三个资料路径必须存在）：

| 测试 ID | 表现 |
| --- | --- |
| `tests.test_v16_topics.PlannerCostGuardTests.test_single_run_cost_ceiling_blocks_the_call` | ERROR：`save_config → ConfigurationError: 资料路径不存在：shared_resources` ⚠️ **修完夹具后仍须验证「超限不调用模型」**（预算护栏，属高风险区） |
| `tests.test_web.WorkbenchHttpTests.test_settings_expose_and_save_each_agent_model_and_the_implementer_choice` | `400 != 200`（save 校验不过） |
| `tests.test_web.WorkbenchHttpTests.test_settings_offer_the_workbuddy_relay_and_its_model` | `400 != 200`（同上） |

- ⚠️ **追加实测发现（2026-10-15）**：`Yipex资源` 目录**在用户真机上也已不存在**（全盘检索零命中），
  且 `.factory/project.json` 与 `project.py:74` 默认值都指向 `../Yipex资源` ⇒ **配置与现实漂移**。
  修复方向二选一（**需负责人决策**）：补回该目录，或更新配置指向实际位置；
  **不得**用"放宽生产路径校验"消红。

**2b. 仅干净环境失败的 4 项**（缺同级目录/夹具；真机通过）：

| 测试 ID | 干净环境表现 |
| --- | --- |
| `tests.test_v2_pipeline.PipelineV2Tests.test_gates_and_translation_checkpoint` | `'FAILED' != 'HUMAN_REVIEW_REQUIRED'` |
| `tests.test_v2_pipeline.PipelineV2Tests.test_split_seo_auto_retries_one_truncated_language_with_higher_limit` | 同上 |
| `tests.test_web.WorkbenchHttpTests.test_assets_view_skips_the_website_library_scan_unless_asked` | `0 != 1`（library scan 未触发） |
| `tests.test_editorial_integrity.EditorialIntegrityTests.test_upstream_hash_change_stales_every_downstream_artifact` | `'FAILED' != 'HUMAN_REVIEW_REQUIRED'` |

- 修复方向：让测试在干净克隆里**自建夹具**（tmp 目录/桩），使"新环境可复现"达成；
  修时先在干净环境复现，逐一确认具体缺失项。

### ③ 过时断言 —— **3 项**（真机＋干净环境都失败）

| 测试 ID | 断言 vs 实际 |
| --- | --- |
| `tests.test_v2_project.V2ProjectTests.test_settings_validate_prices_budgets_and_model_routing` | 断言 `"Codex 超时"`，实际 `"官网实现的超时需介于 10 和 7200 秒。"` |
| `tests.test_v3_cancel.OrchestratorCancelTests.test_cancel_carries_a_warning_when_the_process_could_not_be_verified` | 断言 `没能确认并终止那个 Codex 进程`，实际 `…实现官进程…`（界面词已改「实现官」） |
| `tests.test_web.WorkbenchHttpTests.test_codex_usage_limit_failure_gets_an_actionable_hint` | 断言 `内建 DeepSeek 实现官`，实际提示语已改写 |

- 修复方向：更新断言文本以匹配现行文案，**保留**原有边界校验；改前先确认"新版本文案是有意为之"。

### ④ 高风险核心逻辑 —— **1 项**（真机＋干净环境都失败）

| 测试 ID | 表现 |
| --- | --- |
| `tests.test_codex_runner.CodexRunnerTests.test_recovery_never_kills_a_live_pid_when_ownership_does_not_match` | `FactoryError not raised`（进程归属保护：自愈不得误杀他人进程） |

- 属状态机/进程安全区，**不得豁免**（D-064）。修复方向：稳定模拟"身份不匹配 / 已退出"分支。

## 三、判回归（本节口径）

1. 新失败 ID 不在上表 11 项内 = **新回归**（先重跑一次确认稳定）。
2. 真机日常判回归用**真机基线**（7 项集合）；验证"干净环境可复现"用干净基线（11 项集合）。
3. 两次干净环境运行之间集合不完全稳定（见上节第 2 条），差异集中在 2b 类。

---

# 2026-10-15 傍晚补充：②a 类已解决（字段移除），基线更新

- **授权**：负责人确认「这个没有用了可以删掉」（指 `shared_resources` / `Yipex资源`）。
- **处理**：按功能移除执行（不是补夹具）——字段在代码、界面、校验、测试中全部移除；
  见 `handoffs/20261015T064718688450000Z_workbuddy_150bb60fb8.md`（提交 `c419fe3`）。
- **基线变化**（真机 @`c419fe3`，`python3 -m unittest discover -s tests -t .`）：

| | 改前 @`4ce7a22` | 改后 @`c419fe3` |
| --- | --- | --- |
| 结果 | `failures=6, errors=1`（7 项） | **`failures=4`（4 项）** |
| ②a 三项 | ✗ 失败 | ✅ 全绿（settings×2 保存 200；费用护栏 ERROR 消失） |

- **现役真机失败集合（4 项，2026-10-15 傍晚起）**：
  1. `tests.test_v2_project.V2ProjectTests.test_settings_validate_prices_budgets_and_model_routing`（过时断言）
  2. `tests.test_v3_cancel.OrchestratorCancelTests.test_cancel_carries_a_warning_when_the_process_could_not_be_verified`（过时断言）
  3. `tests.test_web.WorkbenchHttpTests.test_codex_usage_limit_failure_gets_an_actionable_hint`（过时断言）
  4. `tests.test_codex_runner.CodexRunnerTests.test_recovery_never_kills_a_live_pid_when_ownership_does_not_match`（高风险核心逻辑）
- **判回归继续以"新失败 ID"为准**；②b 类（仅干净环境）4 项不受本次影响，仍按原节处理。
