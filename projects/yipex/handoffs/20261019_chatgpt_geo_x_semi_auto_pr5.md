# YiPex handoff · GEO 半自动实验 / X 导流双模式（2026-10-19）

- State: **REPORTED_UNVERIFIED**（已提交 GitHub 代码，未执行 Mac 本机测试）
- Context revision pinned: `5a2594746ebab50af32f5422204a3135c57b77a6`（本轮方案核验时读到的 Context Hub 版本）
- 源码仓库：`xuejh9-png/yipex-growth`
- 修改前源码：`33f577fb3a268d3d4512914279cba6223d13ac79`（创建 feature 分支时的 main SHA）
- 修改后代码：`ae485c08ec43b498978e9f7cedf43bb912eee244`
- 分支：`feat/geo-manual-observatory-20261019`
- Draft PR：<https://github.com/xuejh9-png/yipex-growth/pull/5>
- 需求跟踪：<https://github.com/xuejh9-png/yipex-growth/issues/3>
- 相关既有 P0（不可绕过）：<https://github.com/xuejh9-png/yipex-growth/issues/1>
- 部署：**NOT_DEPLOYED**；线上 SHA：**UNKNOWN**；Mac App：**NOT_VERIFIED**

## 做了什么
1. `yipex_factory/geo_observatory.py`：新增冻结的 8 条中英 GEO 测试问题、平台访问入口元数据、人工粘贴回答的保守引用提取、时间与原文证据、原子存储、相同问题×平台历史比较。
2. `yipex_factory/web.py`：复用当前服务提供 `GET /api/geo`、`POST /api/geo/observations`，保留本地 Host/Origin 防护；X 两种链接模式传递。
3. `yipex_factory/web_ui_distribution.py`：在原「数据/实验」页内操作 GEO 问题与保存结果；分发页提供 X 主帖链接/首评原文模式及必要的双回执 UI。
4. `yipex_factory/distribution/service.py`：免费 X Web Intent 预填新增链接位置选择，首评模式要求主帖和首评真实 URL 才能被人工登记为已发布。
5. `prompts/channel_x.md`：写作目标分开简短文章导流与独立洞察，保留批准事实边界。
6. `tests/test_geo_observatory.py`、`tests/test_x_link_placement.py`：新增负例、事实抽取、持久化、收据检查等离线测试文件。
7. `docs/GEO-SEMI-AUTO-AND-X-MODES.md`：使用、验收和回滚说明。

## 真实性与验证
- GitHub 创建分支/提交/PR：**已执行，GitHub 返回成功**。
- Python 单测：**NOT RUN**（当前环境没有 GitHub 私有仓库的完整可执行本地副本）。
- 全量 regression / Browser QA / WKWebView / 打包：**NOT RUN**。
- GitHub PR 是 draft；未合并；没有将 0 引用当作业务失败，也没有开启自动网页抓取或付费 API。
- 无新增 Python 依赖或第三方 API Key，不更改正式官网生产环境。

## 待 WorkBuddy 本机验收（优先级）
- 先保障既有 P0 Issue #1 恢复链路/模型选择问题；不得把本功能强行合入影响当前生产。
- `python3 -m unittest tests.test_geo_observatory -v`
- `python3 -m unittest tests.test_x_link_placement -v`
- `python3 -m unittest tests.test_distribution -v`
- `python3 -m unittest discover -s tests -v`
- 实际工作台数据页完成 GEO 复制/打开/粘贴/持久化/趋势浏览器检查；分发页双模式完整验证（不要实际发布测试文案）。
- 按 `docs/GEO-SEMI-AUTO-AND-X-MODES.md` 检查误报、Mac WKWebView、新 App 打包、真实任务数据与旧工作流回归。失败先修复再交负责人验收。
- 下一步：将实际测试命令、输出、失败 ID、Mac App 打包记录、源码 SHA 追加一条新的 VERIFIED 或 BLOCKED handoff。没有真实运行不允许填 PASS。

## 风险与回滚
- 引用识别只覆盖**人工复制文本里的显式域名 URL**，不是在线平台真实引用 API，也不是完整 AI 搜索曝光。
- 首评模式必须人工发布；回填仍以人眼核对的真实链接为准，没有 X API 校验父子关系。
- 不合并即可留在功能分支；合并后需要回滚时对 feature commits 做 `git revert` 并回归，**不强推**、不自动删除本地用户试验记录。
