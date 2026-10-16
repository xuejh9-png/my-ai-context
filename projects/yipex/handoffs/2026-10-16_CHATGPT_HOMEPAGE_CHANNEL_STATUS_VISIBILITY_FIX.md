# Handoff — YiPex Growth 首页渠道状态（官网待检测 + X 免费版黄灯）修复（2026-10-16）

- **执行者**：ChatGPT；直接经 GitHub Connector 修改 `xuejh9-png/yipex-growth`，**未访问负责人 Mac 本机**。
- **用户问题**：首页渠道状态截图显示 X「免费网页版」为黄色、官网「待检测」仍为黄色；负责人明确表示官网已上线，要求刷新时可以检测并在可用时显示绿色。页面还显示微信公众号未连接、飞书 CRM 已连接。
- **源码基线**：处理时 GitHub `yipex-growth/main` @ `eeb124c52b93550a830b06307c02adfa57645c4f`（已有同期其他 AI 新提交，修复均用最新 blob SHA 乐观并发写入）；本轮完成后 HEAD @ `33f577fb3a268d3d4512914279cba6223d13ac79`。
- **Context 基线**：`my-ai-context/main` 在写入前为 `10c5d70cdab0fa24cda270f3ee9f096e0d42b22b`，沿用 D-014、D-040、D-053、D-061、D-065、D-066。
- **状态**：源码提交/远端回读 + 实际 JS 语法/状态颜色模拟 VERIFIED；Python unittest、Mac 原生 App 重新编译和真实点击 **NOT RUN / NOT VERIFIED**。没有任何生产网站部署、X 官方 API 调用、飞书记录变更。

## 根因（实际源码）

1. `DistributionService.platform_view()` 已有 `platforms.check_homepage()`，但首页 `DistributionService.overview()` 仍直接 `platforms.overview()`（缺 `homepage_online` 参数）→ `website_status` 永远进入「待检测」。
2. X 免费模式的 `x_status()` 正确标记 `connected=False, usable=True`，但首页只传 `connected` 且以前端 `p.connected ? ok : warn` 渲染 → 错误的黄色。
3. 首页刷新仅重新读取未检测的 overview；即使曾在平台详情页完成检测也不显示真实结果。
4. 官网绿色只应基于当前工作台真实探测成功，**不能因为已上线陈述或前端改色就伪造检测通过**。

## 本次修改（仅 yipex-growth，无官网仓库改动）

- `yipex_factory/distribution/service.py`：`overview(probe_homepage=False,force_homepage=False)` 新增按请求探测模式。在网页请求首页时走已有 `check_homepage(force=...)`（默认 180 秒缓存，手动刷新强制绕过），把结果传给平台状态映射；返回 `connected` + `usable` + `reason` 给 UI；只读离线调用默认不发外网请求。
- `yipex_factory/web.py`：`GET /api/distribution/overview` 开启 `probe_homepage=True`；`?force=1` 代表用户手动强制重查。
- `yipex_factory/web_ui_distribution.py`：主页 `loadHome(forceRefresh)` 区分常规/手动刷新；`platformTone(p)` 合并 `connected||usable` 作为绿色条件，`未连接/待检测/检测失败` 均用**中性灰**而不是误导黄/红；官网探测失败时显示服务端原因；平台详情页同一视觉口径；X 测试连接也按 `connected||usable` 着色；文案明确 X 免费版能预填、正式发帖需负责人点击，不假装有 X API 授权。
- `tests/test_distribution.py`：新增 4 个离线回归测试（官网探测成功、探测失败不得染绿、普通 service 调用不触网、前端使用真实可用能力及强制刷新），并在服务测试中 mock 飞书 CRM 状态避免误碰外部连接。

## 验证记录

- ChatGPT 从 GitHub 回读提交后的 `web_ui_distribution.py`，提取真实内联 JS 使用 V8 的 `new Function(js)` 编译 → `PASS`。
- 从真实 `platformTone` 函数运行 4 个 UI 模拟：
  - X `connected=false usable=true status=免费网页版` → `className=ok`（绿）；
  - 官网 `connected=true status=官网在线` → `className=ok`（绿）；
  - 官网 `connected=false status=检测失败` → `className=''`（中性灰）；
  - 微信未连接 → 中性灰。
- 验证 HTTP handler 传 `probe_homepage=True`；前端手动刷新通过 `?force=1`；4 项新单测存在。
- **外部公共网页信息（不同环境，与 Mac 探测不可等价）**：2026-10-16 ChatGPT 网页读取 `https://yipex.tech/` 成功，首页标题与内容可读；但该结果不能伪造为用户 Mac 的 `check_homepage()` 实测。
- 未运行 Python `unittest` / 全量测试 / Mac Swift 编译 / 工作台 Chrome UI / 实机 4180 服务请求；这些必须交给本机有权限的 WorkBuddy 执行，状态不能直接标 PASS。

## 本机下一步验收

1. 读取最新 GitHub Context + 此 handoff，安全同步到 `yipex-growth` 提交 `33f577f` 或更后经审核提交（先检查未提交改动，保护现有数据库、批准稿、真实 X Post 记录；不要强杀后留下旧服务）。
2. 执行 `python3 -m unittest tests.test_distribution -v` 及全量失败 ID 基线对比；重建 Mac `YiPex Growth.app`，确认工作台加载此修复版，而不是旧孤儿服务。
3. 打开「首页 → 渠道状态」：X 免费网页版应**绿色**、公众号未连接中性灰、飞书已连接绿色；官网首次加载真实探测通过则「官网在线」绿色；如当前网络访问失败，则显示「检测失败」中性灰 + 具体原因，不得强制伪绿。
4. 点击首页「刷新」→ 应触发 `GET /api/distribution/overview?force=1` 并绕过 180 秒缓存；确认网络恢复后可由「检测失败」转「官网在线」绿。
5. 进入「平台」页再刷新、点击官网「测试连接」，与首页同一探测事实匹配；**首页绿灯仅说明官网首页通，不代表具体文章或 CRM 归因链路完成**。
6. 保护 WorkBuddy 已报告的 P0「重新生成先覆写草稿再 InvalidTransition」，未取得独立修复验收前不要在正式库触发生成；本轮只改渠道状态/路由 UI。

## 风险与回滚

- **本轮风险**：ROUTINE，前端状态计算+只读首页网络探测。首次加载可能额外等待最多约 5 秒，之后默认共用 180 秒缓存；手动强刷主动触发新探测。
- **保留边界**：X 免费 Web Intent 是功能可用而非 API 连接；正式 X 发帖只能用户手动点击；公众号未连接仍中性；官网实时探测失败时不得绿色。
- **回滚**：检查同期提交后按真实 Git 历史用新 revert commit 撤销本轮具体提交；**不强推、不重置共享分支、不覆盖生产数据**。
