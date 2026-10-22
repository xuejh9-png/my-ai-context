# YiPex 官网搜索展示与 URL 发布 QA — 2026-10-22 ChatGPT 交接任务

- **性质**：当前负责人要求整理的工程执行任务书（PROPOSED / 待执行），不是已批准上线记录。
- **执行入口**：优先沿用 [yipex-website Issue #2](https://github.com/xuejh9-png/yipex-website/issues/2) 及相关 Issue #5 的未完成搜索验收；**不要另造重复工单或平行 SEO 工程**。
- **代码仓库**：`xuejh9-png/yipex-website`，开工时 observed main `9ea8e238127b67b1d3ea0e58518a434dc85835f4`（2026-10-22；执行前须重新 pull、核对真实 HEAD、未提交改动和 PR）。
- **上下文基线**：`xuejh9-png/my-ai-context@7a8eed7e3baeb901f8acb4142c83a5defa5bdc3c`（本交接创建前观察到的远端 HEAD）。
- **事实/代码依据**：官网 `SEARCH_INDEXING.md`、`docs/20261022_HANDOFF.md`、`scripts/build.mjs`；上下文 `projects/yipex/handoffs/20261022T0010_codex_search_followup.md`、`20261021T1107_codex_bing_gateway_evidence.md`、`20261022_workbuddy_resource_categories_soft_hide.md` 和 `SYNC_PROTOCOL.md`。
- **边界**：仅 YiPex **官网**的检索结果、URL 一致性与发布后检查。**不修改 YiPex App，不把 `?from=AppAgg.com` 当成 App 代码缺陷**。这只是搜索到的来源参数变体；第三方 App 分发渠道/应用商店描述归相应负责人独立确认。

## 负责人当前要求（不要扩成官网改版）
1. 向用户解释页面 URL 改动及 301。SEO 不应每次上线都依赖人工逐页申请重抓。
2. 解决 Bing 中文首页摘要从业务页抽取 `客户数币账户 USDT/USDC YiPex SUPER ACCOUNT KYT KYA AML 兑换…` 等 UI 文本拼接，导致品牌检索可读性差的问题；核实原因，**不要先把“Meta Description 未配置”当根因**。
3. 排查搜索结果站点图标仍可能显示通用地球图标的原因（已有 favicon.svg/favicon-96.png/favicon.ico，先查线上响应、规格、爬虫实际可取和缓存）。
4. 修补 URL 规范化与旧索引：`/zh/` 对 `/zh/index.html`、带/不带末尾斜杠、`/index.html`、`/?from=AppAgg.com` 变体；只对**确有相应规范页面**的别名设计精确 301，保留合法 UTM / 线索来源参数，不误伤来源归因、资产、API、语言路由。
5. 将发布后 SEO 核查纳入当前官网构建/发布流程：页面增、改、删自动派生 sitemap 与 canonical/hreflang，并对**实际变更的 URL**选择性触发 IndexNow；后台监测重要 URL 的 Index/Live，不承诺 Google 必须逐页申请或 IndexNow 覆盖 Google。

## 现有能力与证据（**不要重复开发**）
- `scripts/build.mjs` 已自动生成 robots.txt、sitemap.xml、每页独立 title/description、canonical、双语 hreflang 与 favicon link。
- 2026-10-20 审计一度为 52 个规范 URL；当日 Bing IndexNow 通知返回 HTTP 200（仅说明接收通知）。
- 2026-10-22 00:10 UTC 搜索跟进：Bing **英文首页 Live 成功、可索引**，但正式索引/旧参数摘要/部分新文章仍未验收；不得重新标记首页 Live 仍持续失败。
- 2026-10-22 18:20 北京时间官网已批准并生产发布资源中心两个空栏目下线：中英文 `blog` 与 `case-studies` 的四个 URL 已从站点地图移除，远端精确清理旧对象并后续检查 404；构建 50 页 / 25 路由。**不要把这些已完成的下线当作新的待开发工作**。
- 旧参数 `/?from=AppAgg.com` 被观察到搜索结果仍含旧 Web3.0/Somei 介绍；当时对应 URL 真实 HTML 已是新版。同一结论不能自动套用今天中文摘要的确切来源，必须继续取证。
- 2026-10-20 `SEARCH_INDEXING.md` 原记网关 301 未实施；2026-10-22 仍未见 301 完成证据；执行前复核当前线上。
- 关于 Bing Webmaster：记录有已登录后台和 Live 检查成功证据，但 2026-10-22 另一次施工报告又写“Bing 站长工具从未开通”。**两份资料矛盾**，以实际账号可访问、站点属性和审计证据为准，不自行融合。

## 精确执行步骤（Audit → Minimal Fix → Validate）
### A. 只读事实与差距核查（先做）
1. 检查生产 `/`、`/zh/` 的 HTTP 状态、最终 URL、HTML `title` / Meta Description、可见正文（尤其中文资金流 SVG / 标签）、meta robots、canonical、hreflang、favicon 图标链接和图标响应；检验普通浏览器与真实平台 Live，模拟 UA **不能**称作真实 Bingbot。
2. Bing Webmaster 分别核对英文首页、中文首页、参数首页、中文代表文章的 **Index vs Live**；保存具体时间、索引版本、搜索摘要截图/文本，区分缓存、正式抓取与实时 HTML。必要时对比谷歌。旧索引残留不能由网站当前源码单独解释。
3. 核实 SEO 展示有无碎片化可抓取 HTML/SVG 标签导致的摘要不连贯；评估页面可读性与 Meta Description 是否匹配。不要未经证据大量改写官网正文。
4. 导出**当前** URL 矩阵：规范首页、双语首页、至少两对双语文章、index.html 别名、无斜杠别名、已下线分类以及 `/?from=AppAgg.com`；报告 status / Location / final URL / canonical / sitemap / 内链 / 索引资格。只用真实部署域，不让 404 自动回首页。

### B. 最小修复，控制影响范围
1. 针对 **中文品牌摘要**：优先修正 Meta Description 与网页可摘取的连贯语义段落。对证据明确指向的装饰性 UI 标签或无上下文片段，可小范围试用 `data-nosnippet`；先核对 Google/Bing 的正式支持、实际 HTML 元素适用性及对 Bing/Copilot 摘要/可见性的影响，**不可全站广泛禁止摘要或遮住重要产品信息**。中文/英文分开 QA。
2. 对已确认规范页的多 URL 别名制定**精确规则**（服务端 301 优先），不重定向已真正删除且无对应替代内容的地址（保留真实 404/410）；非规范参数不能粗暴丢弃 UTM / form 来源追踪；网关/CDN 改动需单独审批和回滚方案。
3. 检查 favicon 实际响应及图标可访问性、适配规格，不因搜索结果旧缓存就重新设计品牌 Logo。
4. 保持现有 `build.mjs` 的 Sitemap/robots/canonical 自动派生；根据真实差距补自动化回归，增加发布变更 URL 清单/IndexNow **最小**通知流程。优先复用 `scripts/indexnow.mjs` 的 dry-run + 显式 URL 机制；删除 URL 的通知方式必须另外核对协议和现有 CLI 支持，不能因 CLI 不支持就伪称已上报；严禁全站无差别推送。
5. 如果目标只是用户看到的具体搜索结果，不扩大到 SEO 文案重写、业务定位调整、App 更新、CRM/表单或内容工厂重构。

### C. 验收 / 成功定义
- 工程验收：生产页 HTTP/HTML 可抓取；相关 Title/Meta/hreflang/canonical/站点地图一致；精准重定向与 404 在真实网关校验；无断链、无双语错指、无表单归因损坏；真实 favicon URL 可返回正确文件。
- 展示验收：Bing 中文品牌检索摘要不再是 UI 字符堆叠、品牌信息准确；英文品牌结果与实际官网一致；图标正确显示 **需要观察搜索引擎更新，无法承诺当天见效**。
- 监测验收：保存每个重要 URL 在 Google Search Console / Bing Webmaster 的索引状态与抓取时间。区分 `SOURCE_FIXED`、`LOCAL_TESTED`、`PRODUCTION_DEPLOYED`、`ENGINE_ACCEPTED_NOTIFICATION`、`SEARCH_RESULT_UPDATED`，不能把 HTTP200 当收录成功。
- 发布流程验收：在至少 3 种变更场景做干跑验证：增加双语文章、修改已有页面 metadata、下线空栏目；观察 sitemap 数量、老链接状态、通知 URL 集与来源参数是否符合预期。
- 输出：实际命令和结果（不能编造）、before/after URL 表、搜索截图时间、改动文件/SHA、是否部署、待确认/失败点、回滚步骤；按 `SYNC_PROTOCOL.md` 追加式更新 handoff。CI 未配置时标记 NOT VERIFIED。

## 授权/安全门
- 当前只**整理工程交接任务**：本次 ChatGPT 未修改网站代码、未运行构建/浏览器测试、未操作 Bing/Google 后台、未发送 IndexNow、未执行部署。
- 其他执行 Agent 可按 Owner 现有工程协作规则读取最新上下文、审计并实现**已授权范围**内的必要修改及本地测试；正式上线、网关/CloudFront/APISIX/S3/IAM 修改、远端删除/大范围失效需另外获得明确授权及回滚核验。
- 不得上传凭据、敏感生产日志、客户信息；不覆盖别人的未提交改动；接手先核对最新 GitHub SHA、工作区与未合并 PR。
- 需要公司/业务负责人批准的新公开说法、App 描述改动或合规声称不由 SEO Agent 决定。

## 交接记录（本次 ChatGPT）
- **范围**：仅新增本 Markdown 任务定义，并关联现有 Issue；官网源码 `9ea8e238127b67b1d3ea0e58518a434dc85835f4` 为只读观察到的起点，不是本任务改动。
- **测试**：未运行网站测试，原因是此轮只有 GitHub 文档交接；测试状态 NOT RUN。未部署：NOT_DEPLOYED。
- **未完成**：实际官网技术修复、平台抓取与摘要更新、精确 301、发布集成均待执行者核查与推进。
- **撤销**：仅需在本上下文仓库对本次任务书提交执行普通 `git revert <该 handoff 提交 SHA>`（需授权）；官网无需回滚，因为未改官网。
