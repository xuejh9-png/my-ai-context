# Handoff — Issue #2 Bing 品牌检索修复（Codex，2026-10-20）

- 授权：用户本轮明确要求读取官网 Issue #2，直接实施修复、测试、commit/push 并回写 GitHub；禁止擅自生产部署。
- Context revision pinned：开工 `79fdbf3c95d30a1ac1fe62c073dbf7fb0839b4a1`，已 `git pull --ff-only`。收尾再次 pull、当前上下文 `ad59516024d4aefc4221819e4d5f3618bfcdf535`；只新增本交接，不覆盖他人记录。
- 官网：V7.3；仓库 `xuejh9-png/yipex-website`；基线 `main@3b02976adb04ff2a74e7c5511a6c2e8e84fc52a1`。
- 被改源码及提交后测试 SHA：`ee764612e1d4a100c0456e0a786e37e55d5c6634`。
- 分支 `fix/bing-indexing-issue-2`；已 push，`git ls-remote` SHA 一致；[Draft PR #3](https://github.com/xuejh9-png/yipex-website/pull/3)，未合并；[Issue #2](https://github.com/xuejh9-png/yipex-website/issues/2) 保持 open。
- 证据：[SEARCH_INDEXING.md](https://github.com/xuejh9-png/yipex-website/blob/ee764612e1d4a100c0456e0a786e37e55d5c6634/SEARCH_INDEXING.md)。本地 CURRENT_TASK.md 已记录。

## VERIFIED

1. 真实线上 52 规范页全部 200；robots MIME 为 text/plain、sitemap 为 application/xml，52 URL；无 noindex 阻断，canonical/OG 正确；104 个两 UA 页面响应的 hreflang 与语言目标逐项验证。初审 138 请求，正式审计 140 请求，状态与 HTML hash 无 UA 差异。模拟 Bingbot UA **不是**后台 Live URL。
2. Bing 浏览器搜索中，首页第一条已显示新版企业级稳定币支付标题；`/?from=AppAgg.com` 的另一条仍显示旧 Web3.0/Somei 摘要。实时请求这两个地址均新版，HTML hash 相同。确认旧参数索引残留；未发现当前对爬虫返回旧站，Bing 内部合并/延迟原因仍需平台检查。
3. 原有 2276 条 index.html 内链与 canonical/sitemap 目录网址不一致。修复复用 URL 生成函数，保持来源参数传播与 file:// 预览。未修改业务正文/视觉/CTA含义/表单或CRM。
4. 新增只读审计、显式 IndexNow 通知、19 项通知前置/失败检查与全站无 JS 抓取回归。原有主验收目录链接校验仍落实到实际 index.html，未放宽路径、正文或业务断言。
5. 根路径真实响应不含历史 root-index 的 noindex/JS 中转；未修改该历史 HTML。旧长前缀、下线路径及未知地址真实404。
6. Bing sitemap 既有记录已读：2026/10/20 已导入，上次抓取 10/19，正在处理，50 URL，错误/警告均0。当前线上52；没有把这条既有记录冒充本轮新提交。
7. 本轮真实 IndexNow：`2026-10-20T08:07:55.210Z`，POST `https://api.indexnow.org/indexnow` → HTTP **200**，空响应体。提交前 key 文件 200/MIME/正文一致；仅通知首页、中文首页、旧 AppAgg 参数网址、最新风控材料文章中英文，共5条。**API接收≠已重新收录**，未把本轮未部署的内链改动当成已上线。

## 测试（本人实际运行）

预览使用 `python3 -m http.server 4172 --bind 127.0.0.1 --directory dist`，避开会启动 CRM 定时任务的 serve.mjs；未请求真实留资。

```text
node scripts/build.mjs
Built 52 complete HTML documents across 26 routes.

TEST_URL=http://127.0.0.1:4172 node scripts/verify-v73.mjs
{"passed":true,"pages":52,"localLinks":2484,"viewports":17,"interactions":50,"errors":0}

TEST_URL=http://127.0.0.1:4172 node scripts/verify-search.mjs
{"passed":true,"pagesWithoutJS":52,"canonicalLinks":2276,"attributionFlows":2,"offlinePreviews":2,"indexNowChecks":19,"errors":[]}

node scripts/audit-search.mjs --output review/search-20261020/live.json
{"canonicalPages":52,"requests":140,"failures":0,"aliasWarnings":20,...}

node scripts/audit-search.mjs --base http://127.0.0.1:4172 --site-url https://yipex.tech --output review/search-20261020/local-after.json
{"canonicalPages":52,"requests":140,"failures":0,"aliasWarnings":20,...}
```

- 主验收改前也实际通过；初次改后发现旧文件路径断言不能识别目录根链接，修为对实际 index.html 验证后完整复跑通过。未隐藏失败。
- 主验收和搜索专项均在提交后 SHA `ee764612e1d4a100c0456e0a786e37e55d5c6634` 复跑，exit 0。日志：`yipex-v7.3/review/search-20261020/committed-verify.log` 与 `committed-search.log`。
- `TEST_URL=http://127.0.0.1:4172 node scripts/audit-v73.mjs` 完成，4桌面宽度×中英文，页面无横向溢出；装饰图形几何越界清单仍保留。手机/平板由主验收覆盖，未做真机UAT。
- CI 未配置：NOT VERIFIED。ROUTINE / REVIEW_OPTIONAL，本任务未调用独立审查方。

## 未完成事项

- **未验证 / BLOCKED**：Bing Index + Live URL 与 Google 后台操作。读到既有登录会话后，浏览器控制持续超时/中断，未取得实际 Live URL HTML，不冒充已抓取。恢复浏览器控制后继续，无需业务方搬运文件。
- **未验证**：重新收录、品牌词长期稳定、AI实际引用新版；各平台缓存/第三方旧介绍不可由一次IndexNow通知保证消除。
- **未部署**：NOT_DEPLOYED，线上源码 SHA UNKNOWN。未调用AWS、未上传S3、未变ACL/云权限、未失效CDN。
- **待生产授权**：先按既有流程预览，再授权发布此修复；目标保持 `website/assets/site/`。网关对已存在的 index.html/无斜杠变体做301、已确认根路径 AppAgg 参数归并需现有 APISIX/CloudFront 配置权限；不可触碰 /api/*、资产或把未知地址跳首页。源码不冒充网关配置已生效。
- **已知缺陷**：10个审计到的非规范入口仍200（两UA共20警告），Bing参数结果旧摘要尚存。规范目录页已可访问，站内链接修复能在部署后减少继续发现重复入口。
- **待业务确认**：无。

## 回滚与阶段口径

- 代码：`git revert ee764612e1d4a100c0456e0a786e37e55d5c6634`，重新build/verify；保留共享历史。
- 本轮生产未改，不执行线上回滚。后续发布若需回滚，另经授权，按已有真实远端快照流程，禁止删除共用S3文件。
- 源码已修 / 本地测试 VERIFIED；生产 NOT_DEPLOYED；IndexNow接收 VERIFIED；搜索重新收录 NOT_VERIFIED。Issue保持开放。
