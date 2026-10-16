# Handoff — 修复 YiPex Growth 首页「最近文章 → 查看详情」无反应（2026-10-16）

- **执行方**：ChatGPT（GitHub 连接器直接读写；未访问用户 Mac）
- **用户问题与证据**：用户发来 YiPex Growth 首页「最近文章」截图，多个「查看详情」按钮点击后看起来没有打开。
- **授权**：沿用负责人当前 YiPex 工程任务的修复与 GitHub 交接授权；只修改明确的导航 Bug 及回归测试；不操作官网线上、不修改 X 发布、安全凭据和原文章。
- **Context revision pinned**：`my-ai-context` main @ `d5220837ba01b0cd24d24ce1ddd40b9d95d14d99`，由 GitHub 远端 ref API 读取；未宣称用户 Mac 工作副本同步。
- **代码仓库**：`xuejh9-png/yipex-growth` main，修复前 `dc9712c337e8636d84f11b688c5370f0eaa5c859`；修复提交 `89485db899438376e27ae60904a9790cb0db712d`；测试提交 `a91e9d007a984d6a9e09f15144f9b3738f58d3f1`。**没有升产品版本号。**
- **风险/审查**：ROUTINE / REVIEW_OPTIONAL（只改现有界面的导航与不执行的新回归测试）；没有在 Mac 上真实完成产品验收。

## 发现根因（直接阅读实际代码）

1. 首页的「查看详情」按钮生成 `data-v4-open="<job_id>"`，全局点击代理调用 `openArticle(jobId)`。
2. 旧的 `openArticle` 只改变 URL hash 为 `#dist/<jobId>`，发 GET 请求并向 `v4-dist-body` 写入详情。
3. 但是调用发生于首页时，`V4.view` 仍为 `home`，承载 `v4-dist-body` 的 `v4-dist` 仍因 CSS `.view.v4{display:none}` 被隐藏。故数据可能正确加载但用户看不到，外观为「按钮没反应」。

## 最小修改

- `yipex_factory/web_ui_distribution.py`
  - `openArticle` 先保存 `V4.hashJob`，如果尚未进入分发视图就调用 `showView('dist')` 并返回；该函数复用已有按文章 ID 打开详情的分支，无重复网络请求。
  - `showView` 改为保留 `#dist/<jobId>` 深链接，而不是用 `#dist` 覆盖它。
  - 「返回分发列表」和其他明确前往分发列表的导航会清除 `V4.hashJob/V4.detail`，防止下一次继续自动打开旧详情。
  - 「刷新分发列表」同步清理 hash 与缓存状态。
- `tests/test_distribution.py`
  - 新增 `test_dashboard_article_detail_switches_to_visible_distribution_view`，静态回归检查当前真实页面源码中必须保留入口、显示切换、hash 保留和清理的约束。

## 本次真实执行的验证（仅静态与模拟）

通过 GitHub `fetch_file` 获取刚提交的实际 `DISTRIBUTION_HTML` 内联 `<script>`；在 JavaScript V8 函数编译器中解析，结果：`jsSyntax=true`，没有语法报错。
然后**从这份实际内联脚本提取** `showView(name)` 与 `openArticle(jobId)`，在模拟 DOM、hash/history 和单次 Promise API 响应条件下执行：
- `openArticle("job-123")`（起始 `V4.view=home`）→ `view=dist`、`location.hash=#dist/job-123`、详情模拟渲染结果 `demo`、接口调用次数 `1`、列表加载次数 `0`。
- 模拟返回列表时清理状态并调用 `showView('dist')` → `hash=#dist`、`hashJob=""`、接口调用次数仍 `1`、列表加载次数 `1`。
- GitHub 再次回读：`uiNavigates=true`、`uiBackClear=true`、`uiHash=true`、`testRegistered=true`；main SHA `a91e9d007a984d6a9e09f15144f9b3738f58d3f1`。
**注意：模拟 DOM 不是真实浏览器验收；Python `unittest` 新用例只已写入未执行。**

## 后续验收（下一个有 Mac 权限的执行方）

1. 从 GitHub 读取本 handoff 与最新规则；安全检查 Mac 工作区未提交变更后同步代码到 `a91e9d0`，勿覆盖本地数据和已有修复。
2. 运行 `python3 -m unittest tests.test_distribution -v`；根据已记录失败基线核对其他测试 ID，不能仅比失败数量；记录真实输出。
3. 用既有 `build_mac_app.command` 编译/更新 Mac App 后，在实际 `YiPex Growth.app` 上检查首页每一个「最近文章 → 查看详情」都进入可见的分发详情，返回分发列表可恢复列表，再点另一篇可以正确切换；URL `#dist/<jobId>` 的刷新直达也应正常。
4. 若仍失败，优先看后台 `GET /api/distribution/articles/<jobId>` 的 HTTP 状态及前端错误提示，区分旧 App 缓存、API 异常、真实导航故障；**不得无依据再重构**。
5. 官网正式部署与 X 真实发帖仍是另外的验收环节，遵守先预览再正式发布的 D-014；本轮没有触发部署或外部发帖。

## 风险、遗留与回滚

- **未验证**：Mac 真实页面点击、真实接口响应、Python 用例与全量失败集合、原生 App 编译。
- **待确认**：不需要新增产品决策；负责人本地完成验收即可继续原定官网 + X 联调。
- **已知缺陷**：本轮没有发现新的独立数据错误，但既有 `v4Error` 会把详情接口响应或渲染错误统一写成「连不上本地服务」，后续若发生需看实际错误值。当前不扩展修复范围。
- **回滚**：如验证发现回归，检查新提交后的分支变动，使用新 revert 提交逆向撤销 `a91e9d0` 和 `89485db` 并重新测试；**不强推、不 git reset 覆盖别人历史、不碰生产 S3**。
