# YiPex 首页检查错误定位：索引查询已恢复，Live 失败仍待入口日志

- 完成记录UTC：2026-10-21T03:39:58.717130+00:00。
- Context revision pinned：9c05a731fb6c268f184c9063089790329229630b；本轮pull --ff-only：Already up to date。
- 官网main/source：cbde750c78268cd8b48ba62cd9f72e19306c6ff7；生产代码沿用已发布证据351b1590c85f1c9ed0037bff2a082b0d6965f35a，本轮未部署。
- 风险ROUTINE / REVIEW_OPTIONAL；只读平台与公开HTTP诊断，无源码修改、新Agent或依赖，不跑无关构建/测试；CI未验证。

## 实际推进

1. **新标签首页正式索引查询成功**：保持同一内置登录配置，全新检查页显示Indexed successfully / URL can appear on Bing。展开后发现日期13 Aug 2025，last crawl为19 Oct 2026 at 18:30，抓取成功、允许抓取/索引，Canonical字段仍为--。新标签创建工具曾50秒超时，清单和DOM确认已实际建立，未重复创建。
2. **正式索引HTML可读取**：HTTP200，Date为Mon, 19 Oct 2026 10:30:50 GMT，Last-Modified为Mon, 19 Oct 2026 09:38:39 GMT。已是企业级稳定币支付业务标题，但仍有41处index.html href，早于10月20日链接修复；不能据此说最新链接修复已正式重抓。
3. **原标签同网址对照也成功**：原来报错的标签单次Inspect根首页，2026-10-21T03:37:02.563Z读取亦为已索引。因此不能确认为固定旧标签前端状态Bug，也不能声称新开标签是唯一恢复原因。此前Index错误本轮已不再复现，根因仍UNKNOWN；恢复期间未重新登录、未改网站。
4. **新标签首页Live仍失败**：本轮首页Live执行1次，仍返回Error encountered while inspecting Live URL https://yipex.tech/，无具体失败状态码。新建检查页没有解决这项错误；未点Re-try。
5. **公开HTTP对照6请求/0重试，全部200**：根首页、旧参数入口、中文对照文章，各普通UA和模拟Bingbot-UA一次。全部与dist逐字一致、旧href=0、自指canonical；根首页与旧参数正文hash相同。节点ICN57-P1，耗时0.518–1.053秒。未复现UA差异、旧缓存、重定向循环或公开HTML失败。模拟UA不是实际Bingbot源IP证据，不能排除源IP/地区/边缘节点/协议差异。
6. 对照文章实际BingLive成功证据沿用本日上午11:10轮次：HTTP200、新版HTML，响应Date=2026-10-21T03:09:34Z、Last-Modified=2026-10-20T09:32:04Z。此证据不是第5项模拟UA。
7. **现有部署身份无法读日志配置**：默认CLI配置初次NoCredentials后，查部署脚本默认profile并改用已有yipex profile；STS确认身份为yipex-website-deploy。此身份读取cloudfront:ListDistributions与s3:GetBucketLogging均AccessDenied，原因是没有相应identity policy允许。未取得CloudFront/APISIX访问日志；不把默认profile缺凭据写成账号未登录。未申请或修改IAM，未绕过限制。

## 定位结论与遗留

- VERIFIED：登录有效；首页已有索引且在两个标签都可查询；正式索引保留旧链接版本；公开GET当前正常。
- VERIFIED：中文文章实际Live通过；首页干净页Live仍返回通用错误。
- **合理怀疑**：失败可能在Bing检查服务处理、网络链路或站点对特定请求的处理。没有入口日志和具体失败码，不能称已证明Bing服务故障，也不能称网站封禁了Bingbot。
- 原标签也恢复，不能归因于固定旧标签Bug；单纯读取旧卡片造成误读已控制。
- **未完成/未验证**：首页Live底层原因；首页10月20日版本正式重抓；旧参数摘要更新；两篇文章正式收录。
- **待业务确认**：无新增。收录提交0、IndexNow0、源码/生产/IAM/CRM/数据库变更0。原有只读跟进继续；Issue #5/#2不关闭。

## 下一步需要的最小证据

请使用公司现有日志读取者或现有只读入口，不要求扩大部署账号权限。以下是待执行诊断请求，本轮未发送给同事或必应客服：

- 根域名yipex.tech，UTC 2026-10-21 **03:23–03:33**（北京时间11:23–11:33），路径/和/robots.txt。用03:09–03:11中文文章成功抓取作对照。宽窗口覆盖平台处理和工具30秒观察延迟，不伪造精确发包时间。
- CloudFront字段：UTC、host、URI path、method、HTTP status、edge result/detailed result、耗时、响应字节数、UA、request ID。
- APISIX字段：UTC、route ID、URI path、HTTP status、upstream status、request/upstream耗时、request ID、UA。
- 不导出IP、Cookie、Authorization、表单、完整query或无关访客数据；不改WAF/网关/IAM，不新增日志服务或安装工具。
- 先确认日志覆盖、时间口径和完整性；无记录不能直接推断Bing未发请求。CDN403/429需查匹配规则；502/504需查上游/连接；入口均200需结合Bing侧错误继续确认传输/处理。不能仅凭状态放宽规则。

## 如需联系必应官方：审阅草稿，尚未发送

Subject: Homepage Index inspection recovered, but Live URL inspection still fails for yipex.tech

The verified property is https://yipex.tech/. Homepage Index inspection previously returned a generic error but now succeeds in both a clean tab and the original tab, reporting last crawl 19 Oct 2026 at 18:30. The indexed response Date is 19 Oct 2026 10:30:50 GMT.

A single homepage Live URL test in a clean signed-in tab still returned a generic inspection error around 21 Oct 2026 03:23–03:33 UTC, without a specific fetch error. The Chinese article /zh/resources/guides/stablecoin-payin-risk-review-background-audit-materials/ passed Live at 11:10 local UTC+8, HTTP200, response Date 03:09:34 GMT. Six public path/UA checks returned HTTP200 and current content; these do not reproduce Bingbot source IPs. No indexing submissions were made in this diagnosis. Please provide the underlying Live-test error or correlation details so we can determine whether it reached the site and what failed.

## 本机证据与回滚

- bing-root-cause-20261021-evidence.json: 58156 bytes; SHA256 2154acdf21cd82316a0326d845943929f81da203d84506e3402ce0a0ee0843ac。
- bing-root-cause-20261021-http.json: 6681 bytes; SHA256 8081a32354d286cef563a39c0e923318bc76d311997a2ccb0b90de71155862fc。
- bing-root-cause-20261021-fresh-root.png: 55692 bytes; SHA256 7f3072f4f6f6d095bc82c70c2196d71d51b0340d67171299159150298831a001。

原始HTML/截图留本机，仅此精简报告上传私有Context Hub与Issue记录。无业务或生产变更，无需生产回滚；历史证据留档，不删除或覆盖。
