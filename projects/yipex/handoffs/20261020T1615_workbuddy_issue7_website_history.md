# Handoff · Issue #7 官网历史文章接入工作台（P0/P1 实施，P2 只读核对）

- 时间：2026-10-20 16:10 (+08)
- 仓库：`xuejh9-png/yipex-growth`
- 分支：`feat/issue7-website-history-20261020`
- 提交：`18bfc02`（测试加固）→ `63d0c42`（界面补列）→ `d7a6085`（主体）
- 对应任务：GitHub Issue #7
- 状态：**代码与自动化测试完成；未合并 main、未做 Mac 真机 UAT、未发布**

## 0. 一句话结论

官网 9 篇文章已能只读接入工作台：**4 篇命中既有工厂任务、5 篇新接入、0 冲突、0 需人工映射**。
重复扫描幂等；来源正文变更只更新来源版本，既有分发/发布记录一条不删。
**内容级归因仍未打通**：CRM 只接收 `utm_source`（变成「来源」列），`utm_content` 在留资接口边界丢失。

## 1. 做了什么

### P0 · 盘点与只读接入
- 新增 `yipex_factory/distribution/jsliteral.py`：只解析官网源码里的数据字面量
  （对象/数组/字符串/模板字面量/`bi(zh,en)`），**不执行 JS、不依赖 Node**；超出范围抛错。
- 新增 `yipex_factory/distribution/website.py`：
  - 按 `src/pages.mjs` 的 `bilingualArticles` + `chineseOnlyArticles` 顺序抽文章；
  - 字段：`source_repo_sha / source_file / source_hash / slug / category / title_zh|en / lang /
    canonical_url_zh|en / source_publication_metadata / online_verified / existing_job_id / sync_status`；
  - 抽不全（双语稿缺一边、只有小标题、语法不支持）→ `NEEDS_MAPPING` + 原因，**不用 AI 补写**。
- 匹配：标题精确 → `matched`；同 slug 不同标题 → `conflict`（不覆盖）；正文相似 ≥0.90 → `probable`（等人工）；
  都没有 → `website_only`（可接入）；已接入 → `imported`。
- 兼容 job：`web-<slug>`，状态 `FINAL`、`provider=website`；正文写 `website/zh.md`、`website/en.md`，
  **不写 `codex/`**（那两个文件名代表工厂批准稿），不产生 Writer/Reviewer 运行记录，
  只写一条真实 `job.imported` 事件。`storage.import_job()` 只建 `logs/` 与 `social/`。
- 幂等：同 SHA 重扫不新增；来源变更 `import_version + 1`、`source_hash` 更新，
  `social/units.json` 因 `source_version` 不匹配标记 stale；历史分发记录不删。

### P1 · 旧文分发与 UTM
- `localize.read_source(..., origin="website_import")` 从 `website/` 读取；
  单语文章只要求本渠道语言存在，另一语言由 router 判为不可生成。
- `utm_content` 改为 `tracking.content_token()`：渠道前缀 + `sha1(article_id)[:8]` + 变体名（≤24 字符），
  由 `.factory/distribution/utm_index.json` 反查唯一 `distribution_id`；撞车时**写入前停止**。
  历史记录不重写。
- 文章路径按 `category` 生成（`resources/{category}/{slug}`、`zh/resources/{category}/{slug}`），不写死 `guides`。
- 界面：分发页顶部「官网已有内容」卡片（登记/已接入/待接入/工厂已有/冲突计数、
  扫描、线上检测、逐篇状态表含 X/公众号状态），列表支持「全部 / 工厂批准稿 / 官网已发布」筛选。

### P2 · 归因字段契约（只读）
- `tests/node/attribution-fields-test.mjs`：直接 import 线上同源的 `buildFields()` 与 `resolveSourceLabel()`，
  32 项断言全部通过。结论：只有 `utm_source` 落成「来源」；其余 attribution 字段全部丢失。
- 报告 `docs/ATTRIBUTION_CONTRACT_20261020.md`；数据健康页新增「归因能力」分档（未接通写「未接入」）。
- 未改生产端点、未改飞书表结构、未创建测试 Lead。

## 2. 验证（VERIFIED）

| 项 | 命令 / 证据 | 结果 |
| --- | --- | --- |
| 九篇解析 | 真实 `../yipex-v7.3` 扫描 | 9/9 `OK`，无 `NEEDS_MAPPING` |
| 真实扫描 | `scan_website()`（真实 `factory.db`） | 4 matched / 5 imported / 0 conflict / 0 needs_mapping；任务 9 条 |
| 重复扫描 | 同仓库再扫一次 | 5 篇 `unchanged`，任务数仍 9 |
| 新增单测 | `python3 -m unittest tests.test_website_sync` | 18 项 OK |
| HTTP 验收 | `python3 -m unittest tests.test_web_website` | 3 项 OK |
| 定向回归 | distribution / workbench_v060 / publish / growth / website_sync / web_website / web | 183 项：180 通过，2 项为测试脚手架超时/清理噪音；加固后 `test_web_website` 3/3 通过 |
| 全量回归 | `python3 -m unittest discover -s tests -v` | 522 项，1 失败：`test_recovery_never_kills_a_live_pid_when_ownership_does_not_match`（与改动前基线**同一 ID**，非回归） |
| 字段契约 | `node tests/node/attribution-fields-test.mjs` | 32 项通过 / 0 失败 |
| 脚本语法 | 抽出页面 6 段内联脚本逐个 `node --check` | 全部通过 |
| 打包 | `./build_mac_app.command` | 生成 `YiPex 工作台.app`，`CFBundleShortVersionString = 0.6.1` |

**全量的时间边界**：522 项的全量跑在 2026-10-20 15:18 的树上；之后为修「分类路径 / 单语稿 / 导入目录 /
界面列」改了 7 个文件，并对改动范围内的 7 个测试模块重新定向跑过。**全量没有在最终 commit 上重跑**
（本沙箱每次文件操作走代理，全量约 20 分钟/百项）。

## 3. 未验证 / 未做（REPORTED_UNVERIFIED）

1. **Mac 真机 UAT 未做**：需在 App 里点「扫描官网文章」、切筛选、逐篇打开详情；
   本会话无法操作 GUI。
2. **X / 公众号真实生成与发布未跑**：需要模型 Key；发布必须人工在平台点击。当前只有代码路径与门禁测试。
3. **线上状态只实查过一篇**（`stablecoin-global-payroll` 返回可访问）；其余 8 篇的线上状态未逐一检测。
4. **飞书字段变更未做**：需负责人从 P2 报告的三选一方案里选，再单独走生产变更审批。

## 4. 风险与决策点

- **兼容 job 会出现在任务库**：9 条任务里 5 条来自官网（`web-*`、`FINAL`、`provider=website`）。
  内容页与分发页会显示它们；这是设计意图，不是脏数据。
- **UTM 新旧混存**：历史 4 条记录仍用旧 `utm_content`（如 `problem-01`），只影响新生成内容；
  旧链接不重写，避免已发内容失效。
- **单语文章**：`chineseOnlyArticles` 里登记的文章会以中文单语接入，X 判为不可生成并说明原因。
- **待负责人决定**：飞书是否新增 `归因原始串` / 三列字段（见 P2 报告 §5）。

## 5. 回滚

- 代码：不合并分支即可；或 `git revert 18bfc02 63d0c42 d7a6085`。
- 数据：删 `content-jobs/web-*` 与 `jobs` 表里 `id LIKE 'web-%'` 的行即回到扫描前；
  4 条工厂任务的元数据与分发记录未被修改。
- App：`build_mac_app.command` 重新打包即可；本地无版本 tag / Release。

## 6. 建议下一位 reviewer 优先看

1. `website.py` 的抽取边界：`structure` / `blocks` / `ul(v:list)` / `table` 是否覆盖未来新文章写法。
2. `build_manifest()` 的匹配优先级：标题 → slug → 正文相似度，是否存在误配风险。
3. `_import_article()` 的更新分支：`imported_at` 不被覆盖、`import_version` 递增、分发记录保留。
4. `tracking.content_token()` 的可读性与撞车检测是否足够。
