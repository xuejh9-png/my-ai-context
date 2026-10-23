# 2026-10-23 20:45 UTC · Issue #9 搜索与旧图直链复核

范围：`yipex-website#9` 的 USDC-only 生产版本 `622705a1df01c9a0c5978ed9eedbf5205621125a`；只读核对，未改生产或源码，未重复 2026-10-23T03:59:35Z 的 42 URL IndexNow，未发索引请求。

## 实质变化：两张旧直链在本次缓存节点已更新

2026-10-23T20:45:08Z，普通 GET（无强制刷新头）读取以下旧路径，均 HTTP 200、`X-Cache: Hit from cloudfront`、`Age: 8530`、`Cache-Control: public, max-age=604800`；返回完整 SHA-256 与已部署新源图一致：

- `/assets/product-dashboard-proof-en-cropped.png`: `970f78d94712988eaa2450cf63fc77eefe67a6f780921d93f1bf576e37730303`
- `/assets/product-dashboard-proof-zh-cropped.png`: `35e281832a8dca061b07f3970c8f1d33d8f4ec134b5a7e94db5c1bbecc0af435`

两条响应 `Date` 均为 2026-10-23 18:22:58 GMT。本次接入的缓存节点已命中新图；其他地区/节点和用户浏览器缓存未验证，不推断有人执行过缓存失效或全球缓存已清零。当前网页引用内容指纹素材，本来不依赖这两个旧直链。

## 后台与剩余限制

- Google Search Console 仍显示 `/sitemap.xml` 上次读取 2026-10-20、成功、52 页；早于 10 月 23 日的 USDC 发布，不能证明新版 50 个规范 URL 已正式重抓或收录。
- Bing Webmaster `/zh/` 仍 `Indexed successfully`，最近抓取 2026-10-15 19:10；根首页只读查询后的观察超时，结果未证实。代表文章、旧参数页、Live URL、最新索引正文和旧 USDT 摘要，本轮均未取得新证据。
- 公开 GET 与 IndexNow accepted 不等于平台正式抓取、收录、搜索结果更新或 AI 引用。搜索验收仍 `PENDING_PLATFORM_RECRAWL`，Issue #9 开放；Issue #2/#5 原遗留继续开放。按已有 12 小时安静跟进与 2026-10-27 收尾期限执行。

完整本机记录：`yipex-v7.3/review/issue9/search-followup-20261023T2045.md`，SHA-256 `51649a1beec1232e63b65d49593d30a630f6d7a77fae5208bd9003bd771bfb9f`。原始截图与账户数据未上传。
