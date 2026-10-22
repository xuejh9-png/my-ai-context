# YiPex Issue #5：2026-10-22 搜索验收跟进

状态：Bing根首页Live已实际通过；整体正式索引/旧参数摘要验收仍PENDING。
本轮UTC：2026-10-22T00:10:05.697Z 至 2026-10-22T00:50:45.395463+00:00。Context基线57a2b2874bd4e32d48efd5b7bd0fad5b1d3dab65；官网HEAD cbde750c78268cd8b48ba62cd9f72e19306c6ff7，工作区干净。ROUTINE / REVIEW_OPTIONAL。

## 实质变化：首页Live通过

此前持续报通用错误的根首页，本轮显示Tested on Today at08:24、URL can be indexed by Bing。打开View Tested page实际HTTP200，Date=2026-10-22T00:24:41Z，Last-Modified=2026-10-20T09:32:02Z，X-Cache=Miss from cloudfront。测试HTML21838字符，当前英文企业级稳定币支付标题、根canonical、目录链接，href中index.html=0，证明必应实际取到新版首页。渲染HTML不作与生产源码逐字hash相同断言。

仅一次Live，未点击Refresh/Re-try/收录申请。Meta Description长度诊断保留；Markup insights另外显示Failed to load insights，未重试，不将附属分析失败当作HTTP抓取失败。未改生产来修复，历史具体失败原因仍未知；不能用Live成功替代正式索引更新。

## 正式索引与实际搜索

| Bing目标 | 本轮正式状态 | 最近正式抓取（平台原样） |
|---|---|---|
| 根英文首页 | 已索引 | 19 Oct 2026 at 18:30 |
| 中文首页 | 已索引 | 15 Oct 2026 at 19:10 |
| 风控材料中/英文章 | 20 Oct发现，未抓取 | 无正式抓取证据 |
| 旧参数首页 ?from=AppAgg.com | 已索引 | 30 Sept 2026 at 06:31 |

旧参数页HTML选中后查看器仍为空，摘要/正文替换未验证。一次实际YiPex品牌搜索能找到新版官网英文标题、企业级稳定币摘要；中文结果仍出现 /zh/index.html，不把这个别名当成301已经完成，也不将根结果当成旧参数缓存替换。仅代表本次会话和地区。

Google四项发布后正式索引HTML沿用2026-10-21 UTC00:12轮证据日期；源码未变，本轮不重复四份HTML。Google sitemap本轮刷新后仍10月20日读取成功、52页。

## Bing sitemap差异

本轮列表与详情为Submitted记录Success、50 URL、最后处理10月20日；汇总Known sitemaps=2、Total URLs=102、错误0/警告0。上一轮可见Imported记录52页。完整对应关系未验证，不把102当规范页面数，也不把50直接认定为官网丢页。

仅因差异定向GET一次公开sitemap：HTTP200、XML、52个唯一规范URL、Last-Modified20 Oct09:32:03Z，SHA256=83fc4cc173368b86640ca370bbc88a22e29f9bd2fa29b9e3c1abb381382f9ea4。没有重复全站审计，没有重新提交地图，后续观察平台记录刷新。

## AI与边界

AI Performance经导航重新读取：Microsoft Copilots and Partners，2026-07-21至10-20，引用0、平均引用页0、查询无数据。数据截止不包含21/22日；不代表所有AI产品，不把零引用当站点故障，不保证排名或引用。

未完成：Bing新版正式索引/两篇文章收录、旧参数抓取/摘要替换、sitemap记录差异；网关301等仍属Issue #2/#5后续。Issue开放、跟进继续，至验收满足或2026-10-27按既定条件停用。无新增负责人操作要求，当前只上传实质变化记录，不发送例行通知。

仅独立内置浏览器；源码/正文/生产/网关/IAM/CRM/数据库变更0、索引请求0、IndexNow0、公开HTTP仅1次sitemap GET；无关构建未跑，未联系运维或必应客服。已markHandoff保留验收登录会话。

上传本报告与脱敏逐URL矩阵，原始DOM和截图保留本机review/issue5/，不声称二进制已上传。证据SHA256：

- heartbeat-20261022T0010-evidence.json：ad3f4f075378b1b3e763ca450597896f7d3ca4f53cb62f468f398c64d133d7b0
- heartbeat-20261022T0010-sitemap-audit.json：ee1bafd1312cda199bbb880c54e98f48253f6cb9e0b900554f4c6bda81f0356d
- heartbeat-20261022T0010-matrix.json：b52000a4f9f316b02267a4824c337eb0a10c0601630241187a4dbd8073a15171
- heartbeat-20261022T0010-root-live-pass.png：4fe8bdfb4ca9f7c3bce8efe01de1248a026813e24b6990ae0e99880e9bb1ae59
- heartbeat-20261022T0010-bing-brand.png：32fe82d1e8fbeb622bae7e1cf524c7363f193dbc1b350c2924c1f5ccacde1ce9
