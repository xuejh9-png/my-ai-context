# 官网 Issue #6 资源中心空分类软下线 — 执行完成记录

- 日期：2026-10-22
- 状态：**SOURCE_CHANGED / TESTED / PREVIEW_VERIFIED（本地）/ NOT_DEPLOYED**
- 执行方：WorkBuddy（阿布，本机）
- 任务：[yipex-website Issue #6](https://github.com/xuejh9-png/yipex-website/issues/6)
- PR：[#7](https://github.com/xuejh9-png/yipex-website/pull/7)（OPEN / MERGEABLE，未合并）

## SHA

| 项 | SHA |
| --- | --- |
| 上下文仓库（开工，已 pull） | `fbf356baf528dae334b48bc57d03de96ac482c0b` |
| 官网改动前 main | `9bcc2dcb96868c4f6aed0120e28fb36ec8942309` |
| 前一个补提交（已上线文章） | `5390054e1fb02b806807fd6aabdb7ab6b9361aea` |
| 本次改动 HEAD | `901bd933ac41aa917bfadac98d07996ef97595f0` |
| 线上当前 SHA | `UNKNOWN`（未查询线上部署元数据） |

## 做了什么

4 个文件，+58/−14：

- `src/content/resources.mjs`：新增 `publicCategorySlugs=['guides','faq']` 单一开关与 `publicCategories` 派生；四个分类定义、双语标题、模板全部保留；未知 slug 立即抛错。
- `src/pages.mjs`：资源中心筛选条与分类路由改取 `publicCategories`；资源中心 meta description 不再宣称可浏览洞察/案例。
- `src/components/ui.mjs`：顶栏资源下拉、页脚资源列改取 `publicCategories`。
- `scripts/verify-v73.mjs`：页数 54 → 50（27 → 25 路由）；新增隐藏分类不生成路由 / 不进 sitemap / 无残留内链 / 4 个 URL 真实 404 / guides+faq 双语仍在的断言；原「空分类页仍可访问」断言按新行为改写（未删其它断言）。

`build.mjs` 未改：sitemap、manifest、robots 由 `pages` 派生。

## 真实验证

```
node scripts/build.mjs           → Built 50 complete HTML documents across 25 routes.
grep -c '<loc>' dist/sitemap.xml → 50；含 resources/blog|case-studies 的行 → 0
TEST_URL=http://127.0.0.1:4172 node scripts/verify-v73.mjs
  → {"passed":true,"pages":50,"localLinks":2180,"viewports":17,"interactions":52,"errors":0}
```

基线对比（同一脚本、改动前 `5390054` 干净 worktree、同一台机器）：
`{"passed":true,"pages":54,"localLinks":2580,"viewports":17,"interactions":51,"errors":0}` → 无新增失败。

本地静态服务状态码：`/resources/` 200、`/resources/guides/` 200、`/resources/blog/` 404、`/zh/resources/case-studies/` 404、`/sitemap.xml` 200。

恢复开关双向实测（`review/resource-categories-restore-test.log`，gitignored）：
隐藏 50 页 → 临时恢复四类 54 页 / sitemap 54 / 下拉 4 项 → 改回 50 页。

## 过程中发现的问题（已修）

既有 `verify-v73.mjs` 有一段「空分类页仍可访问、只是不输出空网格」的交互断言，会 `page.goto` 到 `/zh/resources/blog/` 等 4 个 URL。分类下线后这些 goto 变成 404 页面，产生 4 条 console error，使「No runtime page errors」失败。已按新行为改写为公开分类页核对；这是本次唯一一次测试红→绿的真实原因，未放宽其它断言。

## 回滚

```bash
git revert 901bd93 && node scripts/build.mjs
```
或直接把 `publicCategorySlugs` 改回 `['blog','guides','case-studies','faq']` 重建（等效于恢复栏目，不是回滚代码）。

## 未完成 / 未验证

- **未部署**：线上未变更。本地 404 ≠ 线上 404；S3/APISIX 对缺失对象返回 403 还是 404 属既有网关差异，按要求只记录、不改发布配置。
- 未验证真实移动设备，仅 4 个 Playwright 视口（1440/1280/768/390）。
- 恢复空栏目时会同时恢复「只有 hero + 筛选条、无卡片」的空类目页，属既有设计。

## 需要负责人决定

1. 是否批准测试位预览；2. 是否批准正式发布（不在本任务授权范围，按 D-014）。
