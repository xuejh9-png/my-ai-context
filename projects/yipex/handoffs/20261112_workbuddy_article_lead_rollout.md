# 长文首段导语推广到全部文章（已上线）

- 日期：2026-11-12 10:35（GMT+8）
- 代码：`yipex-website@8eeb9d8`（`main`）
- 线上：`yipex.tech` 全部资源路由逐页实测通过；发布 179 个文件，快照 `dist-20261112-102945.tar.gz`

## 依据

负责人 2026-11-12：「这次效果很好，所有长文都这样整」。上一版只作用于空中云汇篇。

## 改动

1. `src/styles/v73.css`：导语选择器从 `[data-typography="editorial"].article-body>p.article-intro` 改为
   `.article-body>p.article-intro`，全站长文统一（新文章自动继承）。
   发薪指南用的 `article-lead` 组件同步对齐：绿线画在导语段落本身，灰色说明用 padding 对齐文字。
   补 `@media print` 回落，打印排版维持原样。
2. `scripts/build.mjs`：样式表改为内容哈希路径 `assets/css/<hash>/site.css`，旧路径仍写一份干净副本。

## 为什么改构建

首次发布后有部分页面仍是旧版（21px、无绿线）。定位：**这层 CDN 忽略查询串，不同边缘节点对同一
`assets/site.css` 分别缓存了新旧两份**（浏览器拿到 189,837B 旧版、curl 拿到 184,905B 新版，两边都是 `x-cache: Hit`）。
部署用的 IAM 用户没有 CloudFront 权限（`ListDistributions` AccessDenied），无法主动失效。
按仓库既有 `versionedAssets` 约定改用哈希路径，一次解决，后续改 CSS 不再被旧缓存挡住。

## 验证

| 项 | 结果 |
| --- | --- |
| 构建 | 64 页 / 32 路由；内容闸门 0 违规 |
| 逐页扫描 | 40 路由 × 1440/390：30 页导语，桌面 19px / 手机 17.5px / 2px 绿线 / 溢出 0 / 控制台 0 错误 |
| 全站回归 | `{"passed":true,"pages":64,"localLinks":2890,"viewports":17,"interactions":52,"errors":0}` |
| 线上复测 | 同一脚本，结果与本地逐项一致；指南页 1440/390 单独复核通过 |

中途一次真实回归：绿线起初画在 `.article-lead` 容器上，导致 768px 首段外框左 51 / 右 28，触发验收脚本
「单栏留白一致」断言。改成画在段落本身后恢复 28/28，**未修改测试**。

## 遗留

1. `typography:'editorial'` 与模板里的 `data-typography` 已成惰性标记，样式不再读取，下次可清理。
2. `public/assets/fonts/*.woff2`（约 115KB）仍是无引用死资源。
3. `app.js` / `config.js` 仍走同名路径，改这两个文件同样会遇到 CDN 旧缓存，本次未扩范围。
4. 回滚：`./scripts/deploy-s3.sh --rollback --yes`。

详细施工说明：代码仓库 `docs/20261112_HANDOFF.md`。
