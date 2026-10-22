# YiPex 搜索验收只读复核（2026-10-22T12:24–13:25Z）

范围：官网 Issue #5 的平台验收及 Issue #2 新增的搜索展示问题。只使用独立内置浏览器的已登录 Google Search Console / Bing Webmaster 会话和新建的内置搜索标签；公开站点仅定向 GET。没有源码、生产、网关、IAM、数据库、CRM 修改，没有索引请求、IndexNow 或重复全站审计。

## 当前可确认

- 网站于 2026-10-22T10:17Z 左右发布了新版本：公开 `sitemap.xml` HTTP 200、50 个 URL。晨间旧版为 52 页；当日新增一篇双语文章后为 54 页，再下线 4 个双语空栏目页面，最终为 50 页。`/`、`/zh/`、风控材料文章中英页均 HTTP 200，根首页仍为英文、自指 canonical。`/favicon.ico` HTTP 200、`image/x-icon`、3166 字节。上述是网站可访问证据，不是搜索引擎抓取证据。
- Google Search Console 已登录，站点地图 `/sitemap.xml` 仍显示成功、已发现 52 页、上次读取 2026-10-20；这是新版本发布前的读取记录。待 Google 重新读取后应核对 50 页；不将旧 52 记录判为新地图故障。
- Google 搜索 `yipex`、`hl=en`，页面显示基于日本东京的个性化环境：官网根首页为新版英文标题和英文摘要；本次可见站内链接为 `https://yipex.tech/about/`、`https://yipex.tech/products/index.html`、`https://yipex.tech/solutions/`、`https://yipex.tech/resources/`、`https://yipex.tech/resources/faq/`，没有中文站内链接。`/products/index.html` 属已知非规范别名，仍可被 Google 选用；不能推断其他地区/语言已同步。
- 同次 Google AI 概览描述当前企业级稳定币支付业务，引用官网 `/`、`/products/payments-payout/`、`/resources/faq/`、`/resources/`、`/solutions/`、`/zh/`；本次 AI 概览未引用 Apple。Apple App Store 旧 Web3.0 文案仍作为下方普通搜索结果出现，说明第三方旧资料尚未清除。搜索结果没有提供 AI 概览的独立更新日期，不能推断其首次更新时间。
- Bing 公开搜索 `yipex`：官网根首页新版标题和摘要可见；中文结果指向规范 `/zh/`；两条 YiPex 结果前的图标仍标记「全球 Web 图标」。官网 favicon 当前可访问，因此图标展示仍是 Bing 的处理/展示问题，尚无单独 favicon 抓取时间证据。该次首页结果未展示旧参数 `/?from=AppAgg.com`，不等于其旧索引已清除。
- Bing Webmaster 已登录。站点地图汇总仍为 2 条记录/102 URL、错误和警告均 0；可见 Submitted 地图最后抓取 2026-10-20、Success、发现 50 URL。当前公开地图同为 50 URL，但平台最后抓取日期早于本轮发布，不能称其已读取今天的新版本。首页 Bing Index 为 Indexed successfully，最近抓取 2026-10-19 18:30（后台显示时间，时区未标明），晚于该时间的新版正式抓取尚无证据；后台继续报 1 项 Meta Description 长度问题，可能是旧记录。首页 Live 于此前 2026-10-22T00:24Z 曾 PASS，本轮切换 Live 标签超时，未取得新的结果。
- Bing AI Performance 仍显示 2026-07-21 至 2026-10-20，Total Citations=0、Avg. Cited Pages=0；不覆盖今日版本，且只涵盖 Microsoft Copilot 与伙伴来源，不把零引用当成网站故障。

## 待验证与判断

- Google/Bing 对 10:17Z 新地图的正式再读取、四个关键 URL 的今天发布后正式抓取、Bing 旧参数首页的正式索引与摘要更新均未验证。Google 站内链接语言及 AI 概览存在地区、个性化和时间波动，单次 Tokyo `hl=en` 只能证明本次展示。Bing 默认地球图标仍在，官网 favicon 公网 200 已复核；暂没有证据要求改官网源码。
- 独立内置浏览器仍有间歇超时；本轮新建 Google 标签在打开时超时，但随后观察到已创建并成功读出；Bing Live 切换超时后未盲目重试。没有使用负责人日常 Chrome，也没有要求重新登录。
- 技术入口与部分公开搜索展示已改善；整体验收仍 `PENDING_PLATFORM_RECRAWL`。Issue #2/#5 保持开放，原定到 2026-10-27 的只读跟进继续。下次优先读平台抓取日期和旧参数索引；不重复提交。
