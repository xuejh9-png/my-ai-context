# 2026-10-26 UTC00:50 · 搜索平台只读跟进

Context revision pinned（开工前已 `git pull --ff-only` 并回读 `PROJECT_CONTEXT.md` / `DECISIONS.md` / `CURRENT_STATUS.md`）：`ce6c20f0e491629801ffb8667deadfc2968fccfb`。本次未修改被测源码，也未跑代码测试；仅平台后台真实界面读取。证据状态：Google 50 页 sitemap 与 Bing Live USDC 页 **VERIFIED**，USDC 版本正式索引/搜索摘要 **NOT VERIFIED**。本机同名报告 SHA-256：`86bc04adba6bb7f0887de00d1ea54fb4def46329cbf47b6b576fb240323786aa`。

范围：YiPex 官网 Issue #5/#9；仅使用独立内置浏览器的既有登录会话。官网 USDC-only 源码 `622705a1df01c9a0c5978ed9eedbf5205621125a` 于 2026-10-23 03:57 UTC 生产发布。未改源码/生产/网关/IAM/数据库/CRM，未重复 IndexNow 或索引申请。

## 本轮新证据

- **Google 站点地图已读取当前规模**：Search Console `/sitemap.xml` 显示“成功”、上次读取 **2026年10月25日**、发现 **50** 个网页。前次后台为 10月20日/52；当前 50 与已核对的生产规范 URL 数一致。该信号只证明地图处理，不证明 50 页都被重抓/收录。
- **Bing 旧参数首页有新抓取记录**：`https://yipex.tech/?from=AppAgg.com` 的独立 URL Inspection 显示 Indexed successfully、Page Fetch Successful，最近尝试抓取 **21 Oct 2026 at 07:28**（界面原文，时区未独立核实）；此前记录为 9月30日。仍早于 USDC 发布。其“View Indexed page”窗口未加载可读的 HTML/响应头，旧摘要是否替换**未验证**。保留 `Meta Description too long or too short` 一项平台警告，不能据此断言当前新版摘要有错。
- **Bing 首页 Live URL 已成功抓到 USDC 新版**：本轮单次切换实时测试，界面显示 `Tested on Today at 05:35`、`URL can be indexed by Bing`、No SEO/GEO issues found。测试页面响应 **HTTP 200**、`Date: Sun, 25 Oct 2026 21:35:36 GMT`、`Last-Modified: Fri, 23 Oct 2026 03:56:28 GMT`；HTML 的 meta description 与 OG description 均为 `USDC collection`，自指 canonical 正确。这证明 Bing 实时测试当前可抓取新版首页，之前的 Live 通用错误此时不再复现。Markup insights 单独显示 Failed to load，不影响本轮 HTML/HTTP 和可索引结论。

## 正式索引与 AI 的边界

- Bing 根首页正式 Index 仍显示上次抓取 **22 Oct 2026 at 13:23**，存档旧版已在上轮核实；Live 成功**不等于**正式索引已更新。Google 根首页正式索引上次抓取仍为上轮的 23 Oct 00:28:06 旧版；本轮独立英文风控材料文章正式已收录，但上次抓取 **20 Oct 2026 19:30:30**，亦早于 USDC 发布。
- Bing 风控材料文章英文、中文两页均仍是 `Discovered but not crawled`（发现时间 20 Oct）；未再发索引请求。Google 对应中文文章本轮查询超时，后续观察仍是英文文章的旧结果，故**未验证**中文页新状态。
- Bing AI Performance 3 个月图表仍截止 **20 Oct 2026**，Total Citations **0**、Avg. Cited Pages **0**。不覆盖 USDC 发布后的时间，也不代表所有 AI 搜索产品。Google/Bing 品牌结果、站内链接语言、旧 App 引用、favicon 图标本轮未取得新可确认展示证据。

状态：`SITEMAP_CURRENT_50 / BING_LIVE_USDC_VERIFIED / FORMAL_INDEX_PRE_RELEASE`。需要继续等正式重抓和搜索结果旧摘要替换；不将地图成功、Live 成功或 IndexNow accepted 写成已更新索引。Issue #2/#5/#9 保持开放，按既有 12 小时安静跟进和 2026-10-27 收尾条件执行。
