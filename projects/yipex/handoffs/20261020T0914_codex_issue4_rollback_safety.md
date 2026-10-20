# Handoff — Issue #4：PR #3 回滚安全补强与干净检出复测

- 授权：用户「阅读然后继续」，读取 Issue #4 与 PR #3 独立审查交接后实施；不授权生产部署、合并、IAM修改、网关301或IndexNow通知。
- Context revision pinned：`1e631651ee7ee1ee78bb646580ae588d005b4f48`，开工与收尾均 pull --ff-only；仅新增本交接。
- 官网基线：`ee764612e1d4a100c0456e0a786e37e55d5c6634`。
- 修复代码 / 被测 SHA：`705f942ffb0b0984767419af032ee982a4ab6c45`。
- 证据文档提交 / PR head：`f517108d4f4f69ca04cd701174fe3eca02627c34`，仅补文档，`git diff 705f942 HEAD -- scripts src public package.json` 为空。
- 原分支 `fix/bing-indexing-issue-2` 已推送；[PR #3](https://github.com/xuejh9-png/yipex-website/pull/3) 继续 Draft；[Issue #4](https://github.com/xuejh9-png/yipex-website/issues/4) 和 [Issue #2](https://github.com/xuejh9-png/yipex-website/issues/2) 保持Open。
- 完整证据：[DEPLOY_SAFETY_ISSUE4.md](https://github.com/xuejh9-png/yipex-website/blob/f517108d4f4f69ca04cd701174fe3eca02627c34/DEPLOY_SAFETY_ISSUE4.md)。本地CURRENT_TASK已同步。

## VERIFIED：代码与本地行为

1. 回滚改用强制覆盖，解决较旧等长文件被sync跳过；与正常发布一致传public-read并修复对象ACL。none模式不带ACL参数/调用。
2. 校验归档摘要、来源桶/前缀、归档路径/文件类型、文件数量、关键文件与Sitemap引用；恢复后回读全部快照对象hash，并对HTML/XML/TXT/CSS/JS公开GET验证状态、MIME和正文。配置CDN时等待失效再验收。
3. 回滚语义明确为只恢复快照对象；快照外对象保留，报告OWNERSHIP_UNKNOWN_NOT_IN_SNAPSHOT，不默认删除。A/B/恢复A测试保留B新增页/JS，恢复A的Sitemap与关键资源。
4. `--prune`在AWS调用前拒绝，移除远程--delete路径；生产桶只允许website/assets/site。正常发布/回滚预览目标和不写远端已用状态型mock验证。
5. `audit-search.mjs`补MIME、直达规范页、异常/跨源/循环重定向、Bing特定/大小写robots、REP规则与截断Sitemap检测。仍明确模拟Bingbot UA不等于后台Live URL；XML结构检查不是通用XML验证器。
6. `aws-deploy-policy.json`未改；当前模板动作覆盖脚本所需，但website/*、DeleteObject与CloudFront资源过宽。最小权限建议只写报告，未应用。

## 修复前真实失败

通过 `git show ee764612e1d4a100c0456e0a786e37e55d5c6634:scripts/deploy-s3.sh` 提取原脚本，在同一组本地状态型AWS/HTTP夹具中运行：

```text
python3 scripts/deploy-s3-selftest.py --script /tmp/yipex-issue4-deploy-before.sh
Ran 23 tests in 23.965s
FAILED (failures=18, errors=3)
```

- `test_acl_on_uploaded_objects_makes_get_readable` 明确输出 `403 != 200 : Rollback uploaded the object but its public GET is 403`。
- `test_rollback_public_read_and_older_same_size_content` 明确复现B等长正文未恢复成A。
- 403/旧正文/MIME/跳转/上传与ACL失败等场景旧脚本虚报成功。3个errors是旧分支缺少新报告/摘要字段，不是宣称存在3个生产事故。
- 原HTTP审计10场景漏检7项注入故障；原始输出在 `review/issue4/audit-before.log`，无降级/跳过断言。

## 提交后干净检出实测（本人运行）

从GitHub独立克隆ee76461；基线四项官网检查已全跑。随后从GitHub fetch，detached checkout精确到705，清除该临时克隆内dist/review，确认git status为空，重新构建/运行。环境：同一台Mac的独立源码检出，macOS26.5.1 arm64，Node v24.19.0，Python3.9.6，现有Chrome/Playwright；不是容器，不冒充独立审查人员。

```text
node scripts/build.mjs                                        exit 0
Built 52 complete HTML documents across 26 routes.

TEST_URL=http://127.0.0.1:4173 node scripts/verify-v73.mjs      exit 0
{"passed":true,"pages":52,"localLinks":2484,"viewports":17,"interactions":50,"errors":0}

TEST_URL=http://127.0.0.1:4173 node scripts/verify-search.mjs   exit 0
{"passed":true,"pagesWithoutJS":52,"canonicalLinks":2276,"attributionFlows":2,"offlinePreviews":2,"indexNowChecks":19,"errors":[]}

TEST_URL=http://127.0.0.1:4173 node scripts/audit-v73.mjs      exit 0
中英×4桌面宽度8组，无整体横向溢出；保留装饰元素几何越界清单。

python3 scripts/deploy-s3-selftest.py                         exit 0
Ran 24 tests in 28.355s
OK

node scripts/audit-search-selftest.mjs                        exit 0
12场景全部符合预期：3允许控制组、9故障组（故障应被拒绝并非返回成功）

bash -n scripts/deploy-s3.sh                                 exit 0
node --check scripts/rollback-s3.mjs                         exit 0
```

- 新增第24项保护Sitemap不能指向快照外页面。修复后测试未删/放宽原验收。
- 纯静态Python预览，不启动CRM定时任务、不写真实留资；IndexNow19项为离线模拟，本轮没有通知搜索引擎。
- AWS故障测试仅操作临时目录和本地HTTP，真实云命令被专用mock接管，删除命令即使误调用也被拒绝。
- 8项复跑后源码diff仍为空，命令/环境/耗时/退出码JSON与各日志已回存正式工作区 `yipex-v7.3/review/issue4/clean-after-*`（gitignored）。临时检出不是正式副本，完成后清理。
- 两SHA的GitHub API均返回workflow_runs=[]、statuses=[]；CI NOT_VERIFIED，未搭新CI。

## 真实只读权限探测（与mock分开）

用现有yipex profile，仅执行只读请求；输出已脱敏，没有保存身份ARN、凭据或完整策略。

| 项 | 结果 |
| --- | --- |
| 首页对象HeadObject | READ_OK，text/html，39973 bytes |
| ObjectOwnership / BlockPublicAccess / BucketPolicyStatus | AccessDenied |
| 首页GetObjectAcl | AccessDenied |
| IAM SimulatePrincipalPolicy | AccessDenied |

因此无法确认现行桶/有效IAM组合；生产回滚继续NOT_VERIFIED_ON_PRODUCTION。未申请扩大权限，未改IAM/ACL，未上传/删除S3，未操作真实CDN。

## 未完成 / 风险 / 状态

- **审查**：HIGH / REVIEW_BLOCKED（修复后独立审查尚未完成，禁止合并/发布）。当前只有实现者复跑证据；等待原独立审查方按新SHA复核。
- **未验证**：生产恢复、实际ACL/none模式与有效IAM、CDN传播、真机手机；搜索平台后台和重收录不在本轮执行范围。
- **已知限制**：快照外对象仍可访问/可被旧索引发现；清单不证明归属，清理或下线需另行审批。恢复后不还原全部历史缓存元数据或原S3 VersionId；source_sha不是远端部署SHA。
- **待业务确认**：无。只有独立复审、Owner后续合并/发布审批和生产权限验证尚未完成。
- 生产NOT_DEPLOYED，线上源码SHA UNKNOWN；未改批准文案、视觉、业务事实、CRM/表单、数据库、网关301；本轮未发IndexNow。

## 回滚本次源码

按顺序 `git revert f517108d4f4f69ca04cd701174fe3eca02627c34`、`git revert 705f942ffb0b0984767419af032ee982a4ab6c45` 后复跑；保留共享历史。本轮没有生产变更，不执行真实线上回滚。mock中的--yes不构成生产授权。
