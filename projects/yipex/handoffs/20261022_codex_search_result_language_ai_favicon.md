# 2026-10-22 · Google 中英站内链接、AI 旧 App 信息、Bing 图标

- Context revision pinned：`7a8eed7e3baeb901f8acb4142c83a5defa5bdc3c`；开工及提交前 `git pull --ff-only origin main` 为 `Already up to date`。
- 官网仓库：`xuejh9-png/yipex-website`，`main` 基线 `9ea8e238127b67b1d3ea0e58518a434dc85835f4`；本轮文档提交 `e556c2f154ccd2789a50db059b9b3c5bca0dd38e` 已推 `github/main`，推送后本地与 GitHub SHA 相同。仅改 `SEARCH_INDEXING.md`、`docs/20261022_HANDOFF.md`，没有网站源码或生产部署。
- 负责人任务：查明英文 Google 搜索结果混中文站内链接、Google AI 概览引用旧 YiPex App 信息、Bing 显示默认地球图标，并免去每次手动陪同核验；只用内置浏览器，不接管日常 Chrome。

## VERIFIED（本轮公开网站及文件实测）

- 线上 `/` 200、英文 `lang/title/H1`、自指 canonical、`en`/`zh-CN`/`x-default` hreflang；`/zh/` 为中文并自指 canonical。当前 25 个英文构建页的 title、description、H1 无汉字。`node scripts/audit-search.mjs` 结果 `canonicalPages=50, requests=136, failures=0, aliasWarnings=20`；别名仍 200。截图能证明 Google 的站内链接混排，不能证明官网英文页面变中文。
- Apple 公共 YiPex App Store 页面 `https://apps.apple.com/hk/app/yipex/id6749937516` 仍写 `Somei E-Commerce Limited` 与 Web3.0 旧介绍；负责人 Google AI 截图标注 Apple 来源。当前构建 HTML 未检出这些旧口号。官网仓库无法更改 App Store 元数据。
- 线上 `/favicon.ico` 为 200、`image/x-icon`、3166 字节，含 16/32/48 像素图标；SVG/PNG 也 200，首页 head 有链接，模拟 Bingbot UA 请求为 200，robots 未屏蔽。不能由此断定 Bing 已抓取或更新图标。
- `CURRENT_TASK.md` 和 [Issue #5 当日复核](https://github.com/xuejh9-png/yipex-website/issues/5#issuecomment-6329969901) 已记录 Bing Webmaster 首页收录和 2026-10-22 08:24 的 Live URL PASS。旧施工说明「Bing 站长工具从未开通」已在原文加勘误。更早 Search Console 记录确认英文首页已收录；Google AI 不引用官网不能等同于未抓取。
- `git diff --check` 通过；只改两个 Markdown，未因文档修改重跑网站构建。未提交密钥、客户数据或公开页面内部说明。

## REPORTED_UNVERIFIED / BLOCKED

- 本轮尝试读取内置浏览器中的 Google 搜索标签及后台，多次连接超时；没有取得新的 Search Console/Bing Webmaster 实况，不回退占用日常 Chrome。Google 站内链接目标 URL、Bing favicon 平台处理状态、AI 概览更新日期均未验证。搜索平台展示无法由站点 200 或索引成功推定。
- App Store 商店介绍是否调整及新文案属于业务负责人/商店账号决定；本轮未操作商店账号。非规范入口 200 的网关 301 遗留仍在 Issue #2，不擅改生产网关。

## 已安排的后续

- 既有 Codex heartbeat `yipex-ai` 保持 `ACTIVE`、每 12 小时只读复核；本轮将三项新现象并入提示词。状态不变保持安静，只有实质变化、可操作故障或必须负责人决定时通知；不重复提交索引请求或 IndexNow，最晚 2026-10-27 留限制记录并停用，避免无限轮询。
- 本轮风险级别 `ROUTINE / REVIEW_OPTIONAL`，未委托独立审查。回滚文档：对官网提交 `e556c2f154ccd2789a50db059b9b3c5bca0dd38e` 作普通 `git revert` 并推送；生产站点无回滚动作。自动化提示词如需撤回，在 Codex 自动化设置恢复旧文本。
