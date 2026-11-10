# 2026-11-10 WorkBuddy｜洞察栏目恢复 + 两篇双语文章（已上线）

负责人 2026-11-10 明确批准两篇内容包，要求「直接在官网实现、恢复洞察、两篇放进洞察」，并在同日 18:3x
追加两条要求：**封面必须按已选定的那张来**、**直接上线不要停在本地**。三项均已完成，站点已发布。

## 结果

- 代码：`github/main` = **373946c**（基于 f19e541 的快进提交），分支 `feat/insights-20261110` 同步同一 commit。
- 线上：`deploy-s3.sh --yes` 上传 157 个对象到 `s3://pro-aws-hk-yipex-s3/website/assets/site/`，public-read；
  远程 144 → 158 个对象（未 prune，未删除任何远程文件）；发布前快照 `dist-20261110-184559.tar.gz`。
- 洞察恢复：`publicCategorySlugs=['blog','guides','faq']`，业务案例仍下线。
- 两条双语路由：`/resources/blog/euro-stablecoin-qivalis-cross-border-payments/`、
  `/resources/blog/canada-stablecoin-bank-subsidiary-rules/`，中文在 `/zh/` 下。
- 正文、H2、`[n]` 引用逐字来自已批准稿；引用为 `#source-n` 锚点；两篇无独立 FAQ，不输出 FAQPage。
- 封面：欧元篇用批准选定的 HERO-01（Dr. Thomas Liptak / Wikimedia Commons, CC BY-SA 4.0，5184×2916 原件），
  裁 1800×1013 首屏 + 1200×630 分享图，页面保留作者、原始文件页、许可链接与「已裁切」；加拿大篇用 Unsplash 授权摄影。
- 按负责人要求：来源标签「原始候选新闻」→「原始新闻」。

## 验证

- 构建：56 页 / 28 路由，公开内容闸门 `violations: []`；干净 worktree（github/main 基线）复现同一结果。
- 全站回归：`{"passed":true,"pages":56,"localLinks":2546,"viewports":17,"interactions":52,"errors":0}`。
- 线上实测：洞察分类页、两篇中英文章、两张封面图全部 200；sitemap 含两条新文章；
  页内「候选」0 次，引用锚点 18 / 27，来源 11 / 8。

## 备注

0. **2026-11-10 18:52 追加**：负责人要求删掉欧元篇正文后的独立提示块（「如需评估企业跨境收款…本文不表示 YiPex 已支持
   EURC、EURCV…」）。已从页面移除，同一句声明仍在文末 CTA 说明里；重建 + `verify-v73` 全绿后重新发布，
   线上实测该块 0 次。最终 commit `49dd5c3`。

1. **取图方式**：curl 走代理对 `upload.wikimedia.org` 全部超时，第三方图片代理被 Wikimedia 429；
   最后用 Chromium（Playwright）直连取回原件，属同一文件的原始分辨率，许可与署名未变。
2. **D-074 边界**：欧元篇按批准稿客观提及第三方 EURC/EURCV，结尾保留「不表示 YiPex 已支持」的原文声明；
   官网自身支持范围文案未改。以负责人「完全批准、直接上线」的指令为准执行，记录备查。
3. 未设 `YIPEX_CF_DISTRIBUTION`，未做 CDN 失效；新 URL 首访回源，实测已为新内容。
4. 回滚：`deploy-s3.sh --rollback --yes`（回到上一版），或 `git revert 373946c` 后重建再发。

详细施工记录：`yipex-website/docs/20261110_HANDOFF.md`。
