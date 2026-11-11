# Airwallex / Alta 双语长文首段导语精修（已上线）

- 日期：2026-11-11 22:05（GMT+8）
- 仓库：`xuejh9-png/yipex-website`，PR #17（`design/airwallex-lead-vi-aligned-20261111`），fast-forward 合入 `main` 后 GitHub 记为 MERGED（mergeCommit 787df99）。
- 线上：`yipex.tech` 中英两条路由均 200；样式表已生效。

## 为什么改

上一轮 27px 宋体导语**改错了组件**：改的是顶部摘要 `.article-standfirst`，不是正文首段。负责人截图要求「不重做视觉体系，只把现有体系在长文阅读里用得更好」，中文明确「苹方优先，19px / Medium」。

## 改了什么（唯一选择器）

`[data-typography="editorial"].article-body>p.article-intro`
- 中文：PingFang SC 19px / 500，行高 1.78，左侧 2px 绿线 + 21px 缩进，下边距 28px
- 英文：Inter 19px / 500，行高 1.7
- ≤640px：两侧 17.5px，缩进 14px

同时删除上一轮试排整块样式与重复两遍的 `@font-face`（27px 宋体摘要、正文 17.5px 覆盖、强调句衬线、790px 加宽全部撤回）。顶部摘要回到模板默认 17px。全站仅本篇带 `typography:'editorial'`，其他文章零影响。

## 验证（实跑）

| 项 | 结果 |
| --- | --- |
| 构建 | 64 页 / 32 路由；内容闸门 `{"files":178,"violations":[]}` |
| 全站回归 `npm run verify` | `{"passed":true,"pages":64,"localLinks":2890,"viewports":17,"interactions":52,"errors":0}` |
| 专项浏览器 QA | 中英 × 1440/1024/768/414/390/375/360 共 14 组：全 200、横向溢出 0、断图 0、控制台 0 错误 |
| 线上同脚本复测 | 14 组与本地逐项一致；`/assets/site.css` 中 `YP Serif` 残留 0 |
| 发布 | 178 个文件 → `s3://pro-aws-hk-yipex-s3/website/assets/site/`，public-read，未 prune；快照 `dist-20261111-214854.tar.gz` |

说明：`npm run verify` 前两次在本机分别超时于「supplier-payments 懒加载图片」和「mass-payout FAQ 点击取稳」，与原改动无关，第三次原样重跑全绿。

## 遗留

1. `public/assets/fonts/*.woff2`（5 个、约 115KB）已无 CSS 引用，成为死资源；本次未删，待负责人决定是否清理。
2. 导语样式目前只作用于本篇；是否推广到其他长文未定。
3. 回滚：`./scripts/deploy-s3.sh --rollback --yes`。

详细施工说明见代码仓库 `docs/20261111_HANDOFF.md`（22:05 一节）。
