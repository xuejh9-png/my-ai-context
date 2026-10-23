# 2026-10-23 · 文章发布可靠性最小升级（Codex）

状态：CODE_VERIFIED / LOCAL_TESTED / READY_FOR_REVIEW / NOT_DEPLOYED / PRODUCTION_NOT_VERIFIED。

Context revision pinned：`14b2b288fe2eaa8a7c0ac0b043515f4831b85327`（开工与收尾 ff-only 拉取成功）；遵守 D-071 / D-073 / D-074 与 SYNC_PROTOCOL。

- 负责人本轮指令「阅读然后开工」，执行 [Issue #1 的已批准新增范围](https://github.com/xuejh9-png/yipex-growth/issues/1#issuecomment-6359074491)，未扩展原 Issue 其它UI/模型/渠道待办。
- 工作台基线1306fffafde97dc82ea2e70612523226f1212b35；实现/测试源码71f7e5bc70ae4bff0c786662cab929e229324e38；最终分支HEAD `00b7655f6dfb45ad722aa9534488e49a50cadbf9`（后续仅补证据）；[PR #18](https://github.com/xuejh9-png/yipex-growth/pull/18)。
- 官网基线d9876867befee5ebe91fe75eca2c8960749fb023；实现62edd4c06d774bdd88f69de28c51c5c08b6c7910，最终源码6f6e21e6ba03a99605c999c72e20ea198fb99641；[PR #10](https://github.com/xuejh9-png/yipex-website/pull/10)。两仓分支fix/article-publishing-reliability，普通推送；没有合并或关闭Issue。

## 行为与证据

保留原十篇/25路由独立基线与正文指纹，解除固定10卡片/50页上限；批准双语页、精确canonical/XML loc、资源中心/真实公开分类静态入口成为部署前硬门禁。冻结本次批准包、素材和构建哈希；既有部署脚本用本次真实S3快照验证实际差异对象，拒绝夹带无关首页/旧文章/共享文件；每组上传前复查构建。宿主要求本次范围通过回执，退出0/旧回执不能单独放行。线上最多4轮/120秒查双语哈希/全部FAQ/canonical/Sitemap/列表，逐轮保存HTTP/哈希/错误，持续不一致不进FINAL。

完整准确文件/行号、负例矩阵、命令、边界和回滚：[代码仓库交接](https://github.com/xuejh9-png/yipex-growth/blob/fix/article-publishing-reliability/docs/20261023_ARTICLE_RELIABILITY_HANDOFF.md)。

真实命令与输出：
- 官网node scripts/build.mjs + node scripts/verify-v73.mjs：普通50页passed=true，localLinks2180/viewports17/interactions52/errors0。
- node scripts/test-article-release.mjs：passed18/failed0/awsWrites0，含真实Bash配假AWS、--yes夹带首页改动在上传前被拦截；不是生产部署。
- 工作台 /Users/c0437/.local/bin/python3 -m unittest discover -s tests -v：最终621项/166.727s/FAILED(errors=1)。改前610项与改后failure集合均[]，error均只含test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused，KeyError: registered。未跳过/放宽/删除断言，无新增失败ID。
- 隔离第11/12篇：52/54页，localLinks2268/2356，viewports17/interactions52/errors0，全部既有浏览器QA通过，原十篇20个文章HTML指纹不变；范围部署仅预演。A/B/C/D/E故障分别阻断/有限重试；持久旧Sitemap/列表、超时、错误canonical、HTTP404都保持WEBSITE_QA/failed。
- 官网最后的分类内顺序断言修正后，另跑工作台test_article_reliability：9项/91.899s/OK，含上述两次完整浏览器QA与故障注入；普通50页verify再次通过。
- 公开构建143文件/violations=[]；Python/JS/Bash语法、diff和已知密钥模式扫描通过。没有CI配置/运行或独立审查的PASS声明（REVIEW_OPTIONAL）。

本机日志/tmp/yipex-reliability-growth-{before,final}.log、/tmp/yipex-reliability-isolation-final.log、/tmp/yipex-reliability-scope-final.log；可按代码交接复现。隔离测试树测试结束即清理，不是正式第二份项目。

## 本机与未完成事项

原生版本保持0.6.9，无需重打包；GET本机dashboard确认running=None/pending=[]后正常退出/重开现有App，服务PID17452→35868，ping版本0.6.9；已加载Python修改，未触发真实任务/模型/AWS发布。

- 未验证：真实WorkBuddy CLI/AWS/CDN生产全链路本轮未重跑；故障为明确隔离夹具。Google/Bing收录不在范围；无付费新稿、无新依赖/Agent。未改生产、批准正文、CRM/表单/支付/数据库、云权限、DNS或CloudFront。
- 待确认：两配套PR待验收，未自动合并/关闭Issue，不将GitHub HEAD冒充生产SHA。下一接手者从两个PR/本报告复核，无需另建任务。
- 已知缺陷：仅同一既有registered错误保留。旧包缺构建路由证据或共享变更无批准来源时会安全阻断，不能删门禁放行；新素材仍遵守D-074。

回滚（须按原授权执行）：工作台普通git revert 71f7e5bc70ae4bff0c786662cab929e229324e38；官网按新到旧普通git revert 6f6e21e6ba03a99605c999c72e20ea198fb99641 62edd4c06d774bdd88f69de28c51c5c08b6c7910，复测并正常重启App。仅证据提交可独立revert。没有本轮生产变更要回滚；保留既有线上快照/回滚，不强推、不清库、不发布测试稿。
