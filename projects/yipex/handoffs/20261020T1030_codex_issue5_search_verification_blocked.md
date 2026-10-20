# Issue #5 搜索平台续验（Codex / 2026-10-20）

## 结论与范围

- **VERIFIED**：本轮 7 项公开 HTTP GET 与本地产物一致；真实发布前快照哈希、123 个站点文件和回滚只读预览通过。
- **BLOCKED**：浏览器连接持续超时，未取得 Bing / Google 后台抓取、索引及 Live URL 结果。不能宣称新版已重新收录。
- 负责人要求「继续干」，并在本轮确认 Search Console「已打开」；该状态下再次尝试窗口读取仍超时。
- 仅补充任务记录、只读证据和本交接，不改工程代码、部署、权限、客户数据或决策。按 D-065 / SYNC_PROTOCOL 发布例行交接；未使用子 Agent，无新增技能/工具/依赖。
- Issue 回写：https://github.com/xuejh9-png/yipex-website/issues/5#issuecomment-6288863309 。

## 版本与证据边界

- Context revision pinned：`fb4975792edd5aeb3c174e88abe58f6605be92b4`；本机 `git pull --ff-only` 实际输出 `Already up to date.`。已读发布版 DECISIONS、AGENTS、CURRENT_STATUS、相关 handoff。
- 官网仓库 `main@cbde750c78268cd8b48ba62cd9f72e19306c6ff7`，本轮前后工作树干净、无源码提交。
- **REPORTED_UNVERIFIED**：此前生产发布源 SHA `351b1590c85f1c9ed0037bff2a082b0d6965f35a`、发布时刻 2026-10-20 09:32 UTC，来自 Issue #5 前一条发布记录；本轮独立确认的是当前公开内容与磁盘 dist 相符，不把 GitHub 最新 HEAD 当线上代码 SHA。
- 本轮未改源码，未重跑 build / 单元测试 / 全站浏览器 QA；不重复宣称上一轮 52 页验收为本轮执行。

## 本轮实测

时间：2026-10-20 10:24–10:27 UTC（北京时间 18:24–18:27）。

通过 Python 标准库并发执行只读 GET，7 项全部 200、MIME 正确、SHA-256 与本地 dist 相同：

| 路径 | SHA-256 前 12 位 | 结果 |
| --- | --- | --- |
| / | 78638e860365 | 新版英文首页，index.html 内链 0 |
| /zh/ | 50c560708f70 | 新版中文首页，index.html 内链 0 |
| /?from=AppAgg.com | 78638e860365 | 与英文首页正文相同，canonical 指向 / |
| /resources/guides/stablecoin-payin-risk-review-background-audit-materials/ | d95aeac5b625 | 代表英文文章，index.html 内链 0 |
| 上述文章 /zh/ 对应页 | d51a087854b8 | 代表中文文章，index.html 内链 0 |
| /sitemap.xml | 83fc4cc17336 | 有效 XML，52 URL |
| /robots.txt | 5aa34714e67b | text/plain，与构建产物一致 |

所有 5 个 HTML 页面规范地址正确，旧站标题匹配 0。
原始本机证据：官网 `review/issue5/public-search-recheck-20261020T102411Z.json`。独立复现可用 `curl -fsS https://yipex.tech/sitemap.xml`，页面正文可与相应 `dist` 文件计算 SHA-256 比较。这些公开 GET **不是**搜索引擎后台 Live URL 检查。

快照：`.deploy-snapshots/dist-20261020-173133.tar.gz`。实算 SHA-256：
`d1218cbc9a3e54b294c33c91ced36f4f086768398211ce5d93c71bd1aed2ac6e`，与 manifest 及此前记录一致。123 个站点文件全部可读，另含 macOS 元数据，`versions.tsv` 123 行；不是把元数据算作生产对象。

实际执行以下既有命令（**无 --yes**）：

```sh
cd /Users/c0437/Desktop/yipex网页设计/yipex-v7.3
YIPEX_SITE_URL=https://yipex.tech AWS_MAX_ATTEMPTS=1 AWS_PAGER='' ./scripts/deploy-s3.sh --rollback
```

exit 0；实际输出：

```text
预览：s3://pro-aws-hk-yipex-s3/website/assets/site/，覆盖 123 个快照对象，保留 0 个快照外对象；不执行删除。
```

报告：`status=PLANNED`、`archiveIntegrity=SHA256_VERIFIED`、`restoredFiles=123`、`snapshotSitemapURLs=52`、`outsideSnapshot=[]`、`deletedObjects=[]`、`publicVerification=NOT_RUN`。
本机证据：`review/issue5/rollback-preview-20261020.log`、`review/issue5/snapshot-readonly-recheck-20261020.json` 和快照同目录 `dist-20261020-173133.rollback-report.json`。未执行生产回滚。

## 后台阻塞与遗留问题

- **未验证 / BLOCKED**：浏览器清单发现 Search Console「网址检查」及 Bing Webmaster「Home」，但标签内容读取、原生窗口读取/切换及扩展会话操作持续 20–30 秒超时；负责人打开页面后仍失败。不能由标题推断已登录、抓取成功或索引状态。
- **未验证**：Bing 对 /、/zh/、上述中英文代表文章和 /?from=AppAgg.com 的 Index + Live URL；Google sitemap 与代表网址；搜索引擎是否已抓取 09:32 UTC 发布版；生产回滚实操。
- **未执行**：重新收录请求、重复 IndexNow、生产发布/回滚、权限变更、真实表单提交。无需撤销生产状态。
- **待业务确认**：无新增。
- **已知缺陷**：非规范入口归并按官网 #2 继续追踪；本轮未重测全部别名和错误页，不升级旧记录为新证据。
- 本机 CURRENT_TASK.md 已追加本轮事实与阻塞，保留其他任务。Context Hub 中另一个实施者未跟踪的 Issue #8 handoff 原样保留，未纳入本次变更。
- #5 / #2 保持开放。浏览器控制恢复后，从平台读取并记录抓取时间、索引结果、错误，再对旧版或未收录 URL 按需请求刷新；通知成功不等于已收录。

## 回滚方式

本轮无产品代码或生产变更，无需生产回滚。本交接为追加式文档，如需勘误追加新交接，不覆盖旧记录。将来真正回滚生产，仍须现场确认权限并使用既有受保护脚本；本轮只验证快照与无 --yes 预览，不把它标为生产回滚演练通过。
