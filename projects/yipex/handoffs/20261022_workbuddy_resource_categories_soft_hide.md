# 官网 Issue #6 资源中心空分类软下线 — 执行完成记录

- 日期：2026-10-22
- 状态：**SOURCE_CHANGED / TESTED / PREVIEW_VERIFIED / PRODUCTION_DEPLOYED**（2026-10-22 18:20 正式发布，负责人当场批准）
- 执行方：WorkBuddy（阿布，本机）
- 任务：[yipex-website Issue #6](https://github.com/xuejh9-png/yipex-website/issues/6)
- PR：[#7](https://github.com/xuejh9-png/yipex-website/pull/7)（已合并为 `ab1d775`）
- **代码仓库内施工说明（技术细节以它为准）**：`yipex-v7.3/docs/20261022_HANDOFF.md` 的第三节「资源中心『洞察文章 / 业务案例』空栏目软下线」，提交 `9ea8e23`。当日施工说明统一追加到该文件，不另建第二份。本文是上下文仓库侧摘要；两份冲突时以代码仓库那份为准并回写本文。

## SHA

| 项 | SHA |
| --- | --- |
| 上下文仓库（开工，已 pull） | `fbf356baf528dae334b48bc57d03de96ac482c0b` |
| 官网改动前 main | `9bcc2dcb96868c4f6aed0120e28fb36ec8942309` |
| 前一个补提交（已上线文章） | `5390054e1fb02b806807fd6aabdb7ab6b9361aea` |
| 本次改动 HEAD | `901bd933ac41aa917bfadac98d07996ef97595f0` |
| 合并进 main | `ab1d775`（Merge PR #7） |
| 线上发布时源码 SHA | `ab1d775` |

## 2026-10-22 18:20 正式发布（追加）

- 授权：负责人在对话中明确「直接全部部署吧我同意」。合并 PR #7 → main `ab1d775` → 构建 50 页 → 上传。
- 上传参数与 `deploy-s3.sh` 第 6 步完全一致（三组缓存策略 + `--acl public-read` + 统一对象权限），远程对象数 126 → 126（未删任何文件）。
- **发布脚本本身没能跑完**：第 4 步清理快照临时目录 `rm -rf .deploy-snapshots/.work-*`（128 个文件）被本机批量删除保护拦截，上传未开始。改为按脚本同一参数单独执行上传，未改脚本、未绕过保护。**这是下次发布还会复发的环境问题，需要在发布前预留处理方式。**
- 发布前线上快照：`.deploy-snapshots/dist-20261022-181516.tar.gz`（402 个条目，含下列 4 个待下线页面），回滚命令 `YIPEX_SITE_URL=https://yipex.tech ./scripts/deploy-s3.sh --rollback --yes`。
- **额外动作（超出脚本默认行为，已单独说明）**：S3 上两个空栏目的 4 个旧页面对象仍在（发布脚本设计上不删远程），直连会打开旧版页面（导航还是 4 类）。已精确删除这 4 个 key：
  `website/assets/site/{,zh/}resources/{blog,case-studies}/index.html`。范围仅这 4 个对象，未使用 `--prune`。
- 线上核验（删除后，绕缓存参数）：`/resources/`、`/zh/resources/` 筛选条只剩 faq、guides；首页与中文首页资源链接只剩这两类；`sitemap.xml` 50 条、0 条指向下线栏目；`/zh/resources/case-studies/` 已 404，其余 3 个受 CDN 缓存（页面 max-age=300）影响需等窗口过期后复核。
- 未做 CDN 失效：未配置 `YIPEX_CF_DISTRIBUTION`。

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
