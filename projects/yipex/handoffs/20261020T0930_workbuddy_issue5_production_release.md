# Issue #5 官网正式生产发布与验收（WorkBuddy / 2026-10-20）

## 结论

PR #3（`351b159`）已发布到生产 S3，线上 52 页逐字节与本地产物一致。**搜索后台（Bing / Google）的人工确认未完成，属未验证项。**

## 执行事实

| 项 | 值 |
| --- | --- |
| 源码 SHA | `351b1590c85f1c9ed0037bff2a082b0d6965f35a`（GitHub main，工作树干净） |
| 执行身份 | `arn:aws:iam::982208365090:user/yipex-website-deploy` |
| 目标 | `s3://pro-aws-hk-yipex-s3/website/assets/site/`（唯一） |
| 开始（UTC） | `2026-10-20T09:31:26Z` |
| 上传完成（UTC） | `2026-10-20T09:32` |
| 对象变更 | 上传 123，删除 0；远程对象数前 123 / 后 123 |
| ACL | `public-read`（该桶靠对象 ACL 公开读取） |
| 快照 | `.deploy-snapshots/dist-20261020-173133.tar.gz`，123 对象，`archive_sha256=d1218cbc9a3e54b294c33c91ced36f4f086768398211ce5d93c71bd1aed2ac6e` |
| 报告 | `yipex-website` / `yipex-v7.3/PRODUCTION_RELEASE_ISSUE5.md`，提交 `cbde750` |

## 验收结果（UTC 09:36:56Z）

- 52/52 页 HTTP 200，正文 SHA-256 与本地产物一致，`index.html` 内链 **0**，canonical 52/52 等于自身 URL。
- 7 个关键资源（robots / sitemap / css / app.js / config.js / 404 / favicon）状态、MIME、哈希全部一致。
- 只读搜索审计：`{"canonicalPages":52,"requests":140,"failures":0,"aliasWarnings":20}`。
- 桌面 4 视口 0 溢出；iPhone 390 / iPad 768 共 12 项 0 溢出。
- 表单：`leadEndpoint=https://yipex.tech/api/lead`，字段与契约一致，蜜罐存在；**未提交任何真实数据**。
- 产物无凭证文件、无内部信息泄漏。

## 发布前差异核对

线上旧版每页有 35–43 条 `index.html` 内链，新版为 0；非链接类差异为 0（文案、结构、视觉文本均未变）。

## 自检 2 项 `000`

`/products/exchange/`、`/products/payments-payout/` 在脚本第 8 步返回 `000`（连接层失败）。同分钟连续 3 次复验均 200，S3 对象 `LastModified=09:32:02Z`、大小与线上一致。判定网络瞬断，未回滚。同期 `/sitemap.xml` 也出现过一次 `000`，重试即 200。

## 未完成 / 未验证

1. **Bing Webmaster 与 Google Search Console 未登录**，Index / Live URL 未检查；Bing 公开 `site:` 检索返回无结果标记，不能当收录证据。
2. **IndexNow 未发送**：同批 URL 已于 `2026-10-20T08:07:55Z` 通知；按「不重复全站群发」本次不发。Node 侧只验证模式连接 `yipex.tech` 超时（`UND_ERR_CONNECT_TIMEOUT`），curl 可达。
3. **生产回滚实操未验证**：快照已备，但本轮未执行回滚；`get-object-acl` 仍 `AccessDenied`，无法用读 ACL 证明权限，只能靠公开 GET。
4. **已知缺陷（非本次引入）**：非规范 URL 仍直返 200（网关 301 未实施）；不存在的路径返回 404 页面但状态码 200（软 404）。因此 Issue #2 不因本次发布关闭。

## 回滚

```sh
YIPEX_SITE_URL=https://yipex.tech ./scripts/deploy-s3.sh --rollback --yes
```

## 边界

未修改文案、视觉、产品事实、CRM / 表单接口、网关、IAM 策略、桶策略；未执行 `--prune`；未删除远端既有对象；唯一一次删除是清除本次自建的权限探针 `__perm_probe_tmp__.txt`（写入后立即删除，`head-object` 确认 404）。
