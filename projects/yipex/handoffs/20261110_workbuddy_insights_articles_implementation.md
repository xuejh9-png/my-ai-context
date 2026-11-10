# 2026-11-10 WorkBuddy｜洞察栏目恢复 + 两篇双语文章工程实现

负责人 2026-11-10 明确批准两篇内容包并要求「直接在官网实现、恢复洞察、两篇放进洞察」。
本轮完成工程实现与全站验收，**未部署正式站**。

## 结果

- 分支 `feat/insights-20261110`（基于 `github/main` d987686），commit **e5f9cfc**，已推 `xuejh9-png/yipex-website`。
- 恢复「洞察 / Insights」：`publicCategorySlugs=['blog','guides','faq']`；业务案例仍下线。
- 新增两条双语路由（ZH/EN 同 slug）：
  - `resources/blog/euro-stablecoin-qivalis-cross-border-payments`
  - `resources/blog/canada-stablecoin-bank-subsidiary-rules`
- 正文、H2、`[n]` 引用逐字来自已批准稿；引用渲染为 `#source-n` 锚点；两篇均无独立 FAQ，不输出 FAQPage。
- 素材：4 个已批准 SVG（zh/en × 桌面/手机）+ Unsplash 授权封面（1800×1013、1200×630）+ 2 张由 SVG 渲染的 1200×620 分享图；
  四项二进制已进 `public-image-audit.json`。

## 验证

- `node scripts/build.mjs` → 56 页 / 28 路由，公开内容闸门 `violations: []`。
  同一构建在干净 worktree（github/main 基线）复现通过，排除本地脏树影响。
- `verify-v73` → `{"passed":true,"pages":56,"localLinks":2546,"viewports":17,"interactions":52,"errors":0}`。
- 定向浏览器检查 1440/390/360 × ZH/EN：无横向溢出、无破图、无 console 错误；数据图 ≤820px 切手机竖版。
- `file://` 直接打开正常（负责人双击即可）。

## 阻塞与待确认

1. **欧元篇首屏摄影 BLOCKED**：HERO-01 在 Wikimedia Commons，本机网络对 `upload.wikimedia.org` /
   `commons.wikimedia.org` 连接超时，原图未取得。按该篇交接步骤 C 的允许做法「不放 Hero、不以替代图充数」处理。
   取到原图后取消 `euro-stablecoin-qivalis-article.mjs` 里注释掉的 `hero` 并重建即可，署名（CC BY-SA 4.0 / cropped）已备好。
2. **未发布**：按红线等负责人看过再发；上线前把 `published/modified` 改成实际上线日。
3. **D-074 边界**：欧元篇按批准稿客观提及第三方 EURC/EURCV，结尾保留「不表示 YiPex 已支持」的原文声明；
   官网自身支持范围文案未改。以负责人「完全批准」的指令为准执行，记录在此备查。

## 回滚

`git revert e5f9cfc` + 重建；或只把 `publicCategorySlugs` 改回 `['guides','faq']`（栏目撤下、文章不公开）。

详细施工记录：`yipex-website/docs/20261110_HANDOFF.md`。
