# YiPex 工作台｜按负责人要求恢复本聊天交付版

2026-11-06。**ROLLBACK_VERIFIED / NOT_DEPLOYED**，仅指源码和本机运行版本恢复，不代表编辑质量获批。

## 授权、版本与范围

- 负责人在原聊天明确：“先回退到这个版本，之前大概我们在这轮对话之后又修改了几轮”。目标对应本聊天最后交付的`ede8395d11449f46418e1485680ee1b3a1301268`，不是撤销该目标自身的四个实现提交。
- Context revision pinned：`0b15da6c6a7ac51fc0fc6ec38744d9879a2d720d`；已fetch/pull --ff-only并读当前规则、决策、最新Issue #22交接与SYNC_PROTOCOL。
- 仓库`xuejh9-png/yipex-growth`，分支`feat/editorial-v072`。回退前`8f15226757baa74c62615a52c5446e1930b15f25`，工作区干净、远端一致；目标之后有8个连续提交。
- 新的普通撤销提交：**`f87441bbf52f1f76f7711b0d62e75971b98cf074`**。原8提交仍为祖先，未reset/强推/抹历史；本地另有恢复引用`backup/before-rollback-20261106-113116`。
- 回退提交与目标的完整Git tree均为`a1a2a032a1ba6e60262097fb3daab9713e820787`，`git diff ede8395d11449f46418e1485680ee1b3a1301268 HEAD`为空。即受跟踪文件逐项相同，而非只改版本号或几个提示词。
- 回退触及25个路径：Planner/Reviewer提示词、topic_planner/web/web_ui、README/CHANGELOG/SYSTEM_MAP，以及目标之后新增的测试、报告和截图。新增文件从当前树撤销是本次版本恢复的一部分，完整内容仍在Git历史、恢复引用和本地源码归档。752而非801项测试是恢复目标测试集的结果，没有修改目标断言制造通过。

## 本机与数据验证

- 产品仍为0.7.2，内容策略回到1.8。原路径`YiPex 工作台.app`直接打开并实际核对首页、内容页、生成入口及10篇历史文章；固定签名`codesign --verify --deep --strict`成功。外壳源码未在这8提交中变化，不需要重新打包或改权限。
- 正式jobs/agent_runs/events为10/94/454行，10篇均FINAL。App打开及页面验证后逐行hash与回退前完全相同；506个文章任务文件、22个研究/选择文件、当前配置/凭据hash均不变，官网工作区状态不变。
- 只恢复源码，不倒退数据库、研究、文章或配置。较新批次的策略身份1.9与目标1.8不兼容，目标自身API返回`plan:null, needs_refresh:true`；真实界面提示“内容策略已更新，旧候选已作废，请重新生成”。历史原文件未删除或改写，没有恢复已否决标题，也没有替用户点付费生成。
- 本轮真实模型调用0次，不批准正文、不发布文章或官网、不合并main、不新增依赖/Agent/数据库迁移。
- 本机备份：源码仓库`.factory/backups/rollback-20261106-113116/`，包含源码tar、SQLite一致性备份、研究tar、仅本机的私有配置备份、逐项manifest及前后日志；目录700，私有备份600，不上传Git。数据库备份quick_check和归档内容已核对。恢复本轮前状态通常只需撤销本轮Git提交，不应顺手恢复旧数据库。

## 测试与风险

同一命令：`/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v`。

- 回退前8f15226：801项/105.190秒，1 failure+1 error。
- 回退后f87441b（源码树与ede8395完全一致）：752项/118.537秒，1 failure+1 error；失败ID集合精确相同。
- `test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused`：KeyError registered。
- `test_article_reliability.IsolatedArticleBuildTests.test_eleventh_and_twelfth_bilingual_articles_pass_existing_browser_qa_and_scope_preview`：zh分类publication_consistency缺公开列表证据。
- Git diff检查、目标树相等、正式数据/文件hash、API/原生UI和签名均实测。CI、独立工程审查、重新付费生成的标题质量未验证；本次不以回退修复既有红基线或宣称编辑质量提升。
- 原目标版本第三题标题未解决、同供应商语义审稿等限制仍然存在。后续自动修订/保留/备选复审/新批次恢复修复已按负责人指令撤销，后续交接仅为历史，不能据其继续施工或称已启用。

## 同步与反向恢复

源码普通推送至原分支，沿用Open PR #21，不合并。此文件与当前状态同步到Context；原历史交接不覆盖。

需要恢复到本次回退前的8f15226时，先确认干净工作区和后续修改，再执行：

```sh
git revert --no-edit f87441bbf52f1f76f7711b0d62e75971b98cf074
/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v
```

随后正常重启App。无需恢复数据库、删除研究历史或强推。官网/文章本轮`NOT_DEPLOYED`，未知线上SHA不改写。
