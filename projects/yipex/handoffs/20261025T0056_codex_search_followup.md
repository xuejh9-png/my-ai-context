# 2026-10-25 · YiPex 搜索后台只读续验

Context revision pinned（拉取并读取已发布 `PROJECT_CONTEXT.md` / `DECISIONS.md` / `CURRENT_STATUS.md` 时）：`dc0f1fa3993d0b6692fb2c942711315634d1bbf6`。被测线上版本为官网 2026-10-23 发布的源码 `622705a1df01c9a0c5978ed9eedbf5205621125a`；本次 Bing 存档是该发布之前的旧版，未复跑代码测试。证据状态：Bing 根首页旧存档 **VERIFIED**；USDC 新版平台重抓 **NOT VERIFIED**；完整本机报告 SHA-256 `4544b3299e3acf69c9958ae4c22f3a536102917a0f9db0c05dec594a729f07f3`。

范围：Issue #5/#9；独立 Codex 内置浏览器中已有的 Bing Webmaster、Google Search Console 登录会话。仅查询后台，未使用日常 Chrome；未提交索引请求、IndexNow 或修改生产配置/源码。

## 新证据：Bing 根首页的正式索引仍是 USDC 发布前版本

- Bing Webmaster URL Inspection 对 `https://yipex.tech/` 显示 **Indexed successfully**、Crawl allowed **Yes**、Page Fetch **Successful**、Indexing allowed **Yes**、No SEO/GEO issues found。界面“Last crawl attempted”显示 **22 Oct 2026 at 13:23**（界面时区未单独核实）。此前记录的根首页最近抓取为 19 Oct，故这是新增的正式抓取证据。
- “View Indexed page”实际打开后，保存的响应为 **HTTP 200**，`Date: Thu, 22 Oct 2026 05:23:23 GMT`、`Last-Modified: Thu, 22 Oct 2026 03:09:02 GMT`。已收录 HTML 的首页 meta description 与 OG description 仍写 `USDT/USDC collection`，正文网络图也包含 `USDT`。这些是 Bing 存档中的旧版本，不是当前公开网页的实时内容。
- USDC-only 版本在 **23 Oct 2026 03:57 UTC** 才生产发布。上述响应明确早于发布，故 **Bing 已收录首页 ≠ Bing 已抓取/收录 USDC 新版**。本轮未发现官网对 Bing 返回抓取失败的证据，也没有新版正式重抓证据。

## 同轮其余平台信号与限制

- Google Search Console `/sitemap.xml` 仍显示上次读取 **20 Oct 2026**、成功、发现 **52** 页；该数据早于当前已核对的公开 50 个规范 URL。本轮首页检查操作超时，正式索引的新抓取结果**未验证**，没有因超时重复提交。
- Bing AI Performance 的 3 个月图表截止 **20 Oct 2026**，Total Citations **0**、Avg. Cited Pages **0**；不覆盖 23 Oct 发布后，也不代表所有 AI 产品。
- Bing 旧参数首页 `/?from=AppAgg.com` 的输入虽已填入，但本轮页面 URL 和结果仍停留在根首页；**不能将根首页的 22 Oct 抓取归给旧参数页**。该页及中文首页、代表文章的本轮正式索引、旧摘要替换和 Live URL 最新结果仍未验证。
- 旧截图直链的当前接入节点新图证据已在 23 Oct 交接记录，本轮无内容变化，未重复全站 HTTP 审计；favicon 与 Google 站内链接/AI 概览无新证据。

结论：`PENDING_PLATFORM_RECRAWL`。Bing 首页抓取链路在 22 Oct 曾成功，但 23 Oct USDC 版本的正式抓取、旧 USDT 搜索摘要替换、AI 引用仍等待平台证据。Issue #2/#5/#9 继续开放；无需负责人新增操作。按既定 12 小时只读跟进及 27 Oct 收尾条件执行。

## 同轮续读补证：Google 根首页旧版存档

前述“Google 首页检查操作超时，正式索引的新抓取结果未验证”是**第一次动作后的阶段记录**。超时后没有重复提交，稍后观察发现导航已完成。Google Search Console 对 `https://yipex.tech/` 显示“网址已收录到 Google”、抓取成功、抓取及索引允许、用户声明与 Google 选择的规范网址均为根首页；上次抓取时间界面显示 **2026年10月23日 00:28:06**（界面时区未单独核实）。“查看被抓取的网页”HTML 仍含 `USDT / USDC`，因此该正式索引内容仍为 USDC-only 发布前旧版，**不能作为 23 Oct 03:57 UTC 新版被正式抓取的证据**。没有点击“请求编入索引”。

更新后的本机报告 SHA-256：`65971b93fc87590a820d5a8024b00fdfffb846f2714fe24dd63ca1d6a75af936`。本轮 Google/Bing 首页正式索引均是已确认的旧版；新版正式重抓、文章与旧参数页、搜索摘要及 AI 引用仍待验证。记录为追加，不改变前述 Bing 证据或 Issue 开放状态。
