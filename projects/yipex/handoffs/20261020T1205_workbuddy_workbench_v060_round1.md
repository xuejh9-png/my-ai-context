# Handoff · YiPex 工作台 v0.6.0 Round 1（本地实施完成，未合并、未发布）

- 时间：2026-10-20 12:05 (+08)
- 执行：WorkBuddy（本机 Mac）
- 仓库：`xuejh9-png/yipex-growth`
- 分支：`feat/app-v060-round1-20261020`
- 提交：`fc964a3`（HEAD，文档）→ `154bfde`（代码）→ `d72c349`（基线修复，见下）
- 对应任务：Issue #6 · 任务书 `YIPEX_WORKBENCH_V0.6.0_PHASE1_ENGINEERING_SPEC_20261020.md`
- 状态：**代码已落盘并推送；Mac 真机 UAT 未做；未合并 main；未打包到桌面；未发布**

## 0. 必须先看的阻断项（影响 main 可用性）

`yipex-growth` 远端 `main`（`5e93baf`）**无法导入**：
`yipex_factory/project.py` 仍 `from .workbuddy import WORKBUDDY_DEFAULT_MODEL`，而该常量在本机未提交改动里已被
`LEGACY_DEFAULT_MODEL` + `workbuddy_default_model()` 取代。表现为整包 `ImportError`，
`tests/test_web.py` 等 24 个用例无法导入——**不是本轮引入**，但会挡住任何人的全量回归。

- 修复已在本地提交 `d72c349`（2026-10-19 会话遗留的 21 个文件），并已随本功能分支推送到 GitHub；
- **仍未合并 main**。请负责人决定：是否先把 `d72c349` 单独合入 main（建议合并，否则 main 不可用）。
- 判定依据：`python3 -m unittest discover -s tests` 在 `5e93baf` 与 `d72c349` 上分别执行，
  前者 24 errors（全部 ImportError），后者可正常收集 503 项。

## 1. 做了什么

### A. 状态 / 风险语义（P0）
- `distribution/router.py`：每个渠道输出三个独立维度
  `generation_eligibility`（ELIGIBLE / INELIGIBLE / UNASSESSED）、`content_fit`（recommended / optional /
  not_recommended）、`publish_safety`（clear / needs_approval / blocked）；
  新增 `override_allowed`（缺语言稿＝False，主题/标记不适用＝True）。
  旧字段 `eligible` / `reason` 保留，语义＝能生成且不被阻断。
- `distribution/service.py`：`article_detail()` 打开即做确定性判定（纯规则、不调模型、不写盘）；
  `assess()` 与 `route()` 分离；`route()` 才落盘 `routing.json`。
- `web_ui_distribution.py`：`channelElig()` 改为三个标签（生成 / 渠道价值 / 发布安全），
  `null` 不再显示「不适合分发」；新增「内容单元」卡片与抽取按钮。
- `generate()` 的三道门：发布安全阻断 → 永远跳过；缺语言稿 → 永远跳过；
  渠道价值不推荐 → 需 `force`。**`force` 不能再绕过红色阻断与语言缺失**（旧实现可以）。

### B. 内容单元（P1）
- 新增 `distribution/units.py`：从中文批准稿按段落确定性抽取 2–5 个候选，
  字段含 `unit_id / core_claim / target_role / source_refs（段落号+章节+hash）/ qualifiers /
  channel_candidates / status / source_hash`；英文稿按段落序号对齐才允许 `x` 候选；
  抽不出返回空 + 原因，不编造。
- 落盘：`social/units.json`（`DistributionStore.PER_JOB_FILES` 新增 `units`）。
- `units_for()` 比对 `source_version`：正文变更 → `stored=False, stale=True`，旧单元失效。
- 新增接口 `POST /api/distribution/articles/<job_id>/units`。

### C. 渠道适配 / D. 内容与 QA
- `content_fit` 用可复核规则（`priority_boost_topics` → recommended，其余 optional），**不含模型打分**。
- 公众号提示词取消「正文 1800–2600 字」，改为按内容需要；`qa.py` 篇幅检查只在明显偏离时提醒。
- 生成前覆盖保护沿用 2026-10-16 的硬门（已有候选 → 零写入停止），未改为版本化重生成（见 §4）。

### 命名与版本
- 新增 `yipex_factory/version.py`：`APP_NAME="YiPex 工作台"`、`LEGACY_NAMES`、`app_version()` 读 `VERSION`。
- `VERSION` → `0.6.0`；`build_mac_app.command` 读 `VERSION`（不再硬编码 0.5.0）；
  `pyproject.toml` 改 `dynamic = ["version"]` + `[tool.hatch.version] path="VERSION"`。
- `CFBundleName/DisplayName` → YiPex 工作台；窗口标题、菜单、启动画面、失败提示、页面 `<title>`、
  品牌名、`/api/ping.product`、启动日志文件名同步。
- **保留不变**：`CFBundleIdentifier=tech.yipex.content-factory`、可执行文件名 `YiPexContentFactory`、
  项目目录、`runtime_root`（数据根）→ 旧任务库原地升级可读，无需迁移。
- 旧 `YiPex Growth.app`：打包脚本在新版生成前**移动**到 `_归档/旧版App/`（不删除）。
- `启动 YiPex Growth.command` → `启动 YiPex 工作台.command`，文案降级为救援入口。

### 旧网页版退役（D-069）
- 审计文档：`docs/WEB_ENTRY_RETIREMENT_AUDIT_20261020.md`
- 结论：仓库内**没有第二套独立网页版副本**；App（WKWebView）与浏览器入口共用 `./yipex web` 同一服务。
  删本地服务＝删 App 运行依赖 → **本轮删除数为 0**，只做命名统一与入口降级。

## 2. 验证证据（VERIFIED）

| 项 | 命令 / 证据 | 结果 |
| --- | --- | --- |
| 分发测试 | `python3 -m unittest tests.test_distribution` | 72 项 OK |
| 新增验收测试 | `python3 -m unittest tests.test_workbench_v060` | 15 项 OK |
| 全量回归 | `python3 -m unittest discover -s tests -v` | 503 项，1 失败 |
| 失败归属 | 同用例在基线 `d72c349` 单独跑 | 同样失败 → 既有失败，非回归（`test_recovery_never_kills_a_live_pid_when_ownership_does_not_match`） |
| 打包 | `./build_mac_app.command /tmp/yipex-apps2` | 成功；Info.plist：Name/DisplayName=YiPex 工作台，ShortVersion=BundleVersion=0.6.0，BundleID 未变 |
| 服务自检 | `./yipex web --port 4199` + `curl /api/ping` | `{"product":"YiPex 工作台","version":"0.6.0"}`；页面 `<title>` 与品牌 `v0.6.0` 一致；`root` 仍为项目目录 |

## 3. 未验证 / 未完成（REPORTED_UNVERIFIED / NOT DONE）

1. **Mac 真机 UAT 未做**：本会话环境无法启动 GUI。需负责人双击 `build_mac_app.command` 重新打包后，
   实际打开 App 验证：Finder/Dock 名称、窗口标题、关于面板版本、旧任务库可读、X 网页 Intent 打开系统浏览器。
2. **X / 公众号真实发布链路未跑**：未调用模型、未真的发帖、未创建公众号草稿（无凭据/不联网）。
3. **内容单元未接模型价值判断**：`content_fit` 目前是规则判断，未实现「按需异步 AI 价值判断 + 缓存」。
4. **版本化重生成未实现**：仍沿用「已有候选则硬停」，未提供带版本号的新候选与历史保留。
5. **旧的 21 文件修复未合并 main**（见 §0），需负责人决定。

## 4. 风险与建议

- **合并策略**：建议先合 `d72c349`（修复 main 不可导入），再评审本功能分支；两步都不宜直接动 main。
- **旧 App 归档**：只有跑打包脚本时才会移动旧 `.app`；若负责人不想动桌面，可先只跑 `git` 侧改动。
- **双实例**：`/api/ping` 已同时识别 `YiPex Growth`，旧实例在跑时不会重复起服务。
- **Round 2**（内容级归因 / 指标完整性）未动，符合任务书禁区。

## 5. 回滚

- 代码：`git revert fc964a3 154bfde`（或直接不合并分支）。
- App：把 `_归档/旧版App/YiPex Growth.app` 移回桌面即可。
- 数据：本轮未改表结构、未迁移数据；`social/units.json` 为新增文件，删掉即回到旧行为。

## 6. 合并记录（2026-10-20 13:57，负责人当场批准后执行）

负责人原话：「肯定要干啊」→ 按建议分两步快进合并，不产生 merge commit：

| 步骤 | 动作 | 结果 |
| --- | --- | --- |
| 1 | `git push github d72c349:main` | `5e93baf..d72c349`（main 恢复可导入） |
| 2 | `git push github fc964a3:main` | `d72c349..fc964a3`（v0.6.0 Round 1 代码进主干） |

- 远端 `main` 现为 `fc964a3`，本地 main 同步；工作树干净。
- 合并后自检：`python3 -c "import yipex_factory.web"` 通过（`__version__ = 0.6.0`）；
  `./yipex web` 起服务后 `/api/ping` 返回 `{"product":"YiPex 工作台","version":"0.6.0"}`。
- **仍未做**：Mac 真机 UAT（需负责人双击 `build_mac_app.command` 后打开 App）、
  X / 公众号真实发布链路、版本化重生成。
- 建议下一位 reviewer 优先看：`distribution/risk.py` 的语境判定是否过宽（宁可多拦）、
  `distribution/service.py` 的 `generate()` 三道门顺序、`units.py` 段落对齐（英中段数不等时不生成 X 候选）。

