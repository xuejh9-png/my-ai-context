# Issue #22：标题选择、保留门槛与批次恢复

**READY_FOR_USER_MANUAL_TOPIC_TEST / NOT_DEPLOYED。** 负责人已开始自己点击测试；不要重启App、重写研究数据或代跑付费生成。本轮不代表编辑质量验收通过。

- 入口：[Issue #22 最新指令](https://github.com/xuejh9-png/yipex-growth/issues/22#issuecomment-6656454809)，续[PR #21](https://github.com/xuejh9-png/yipex-growth/pull/21)，保持Open，不合并main、不打包、不发布。
- Context revision pinned：`6523615b748a445a07b796cbbf90fda2cad59e17`，开工/收尾均pull --ff-only，已读决策、最新handoff与SYNC_PROTOCOL。
- 源码仓库 `xuejh9-png/yipex-growth` / `feat/editorial-v072`，起点 `3c1b2736bc5c7e894180e05bcd0348cec0bc3568`。业务源码/完整Python被测SHA：`8ef6600d834b11e3cc6391810c79276b8c0126b0`。最终已推交付SHA：**`8f15226757baa74c62615a52c5446e1930b15f25`**，其后者只改浏览器验收脚本等待响应顺序与文档/fixture证据；业务实现/Python测试相同。
- 范围：topic_planner/web/web_ui、两份topic提示词、保留测试fixture、选题质量/生成恢复新测试和Chrome验收脚本、README及现有自动修订说明。无依赖/Agent/模型/数据库/费用上限/产品版本变化；无官网/CRM/批准稿/发布链路变更。

已实现：合格卡的标题/故事/来源/「用这个」/「其它标题」/选中状态及下游一致；备选标题确认先单题复审，不把另一张卡备选写进旧候选ID；待研究区默认折叠，空推荐可重生成。保留必须有来源支持的具体事实、独立信息增量，RESEARCH额外列明待补主张/来源；无完整故事不可留、不自动花钱修标题。最多一次修订、恢复不重复收费、证据和审批门禁保留。

状态修复：按生成时间而非mtime恢复首页；只重试审稿保留原生成时间（原先会刷新时间）。新生成时间用微秒避免同秒顺序随机；缺有效时间不猜mtime，保留旧档并提示重生成。前端请求序号阻止启动恢复/旧复审晚返回覆盖新批次。两种后端隐患均隔离复现，但本机当时最高mtime恰为最新生成，**不能声称已证明它们是截图唯一原因**。编辑策略身份1.9使旧策略不自动占主页面；App仍0.7.2。

验证（实施者实跑，不冒充独立审查）：

- `/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v`：改前785项/98.912s，最终801项/97.093s，均1F+1E，失败ID集合精确相同：`test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused`（registered KeyError）、`test_article_reliability.IsolatedArticleBuildTests.test_eleventh_and_twelfth_bilingual_articles_pass_existing_browser_qa_and_scope_preview`（zh分类publication_consistency）。无删/跳过失败断言。
- `/Users/c0437/.local/bin/python3 -m unittest tests.test_topic_selection tests.test_topic_retention tests.test_auto_topic_revision tests.test_stablecoin_events tests.test_industry_stories tests.test_content_strategy_v1 tests.test_hot_topic_editorial tests.test_v07_research_topics tests.test_v16_topics -q`：196项/4.335s/OK；新增16项。原保留正例补具体缺口，另加无缺口反例，不以无条件RESEARCH当合格保留。
- `node tests/node/topic-selection-ui.cjs`：25项/errors=[]，1440/1024/390无溢出、按钮可触达，选择/单题复审/空态/重生成/晚恢复不覆盖均通过，截图已视觉复核。全为隔离合成fixture，禁止真实抓取/付费API。脚本初次等待极速create响应超时，改为点击前注册监听后复跑通过。
- Python编译、实际页面JS `node --check`、`git diff --check`通过。原生App正常打开并加载源代码，签名strict验证成功；实际UI/API显示策略更新及生成入口。未代点生成、未重打包。
- 用户开始手工测试前：正式三表10/94/454行且逐行hash相等，App打开前后研究/选择文件hash相等；之后用户自行生成的合法变化不归因本轮代码。官网工作区干净。**本轮真实模型调用0次、付费0元。**

[完整验收/截图/回滚](https://github.com/xuejh9-png/yipex-growth/blob/8f15226757baa74c62615a52c5446e1930b15f25/docs/20261105_AUTO_REVISION_LOOP.md)；[机器结果](https://github.com/xuejh9-png/yipex-growth/blob/8f15226757baa74c62615a52c5446e1930b15f25/docs/codex-editorial-20261105/topic-selection-verification.json)。完整日志与基线快照在源码忽略目录 `tmp/topic-selection-20261105/`。

遗留：待确认＝负责人正在做的真实编辑质量验收；未验证＝CI、独立工程审查（MEDIUM / REVIEW_OPTIONAL，本轮未安排）、Safari/Firefox、真手机、新批次完整Writer/批准到发布；已知缺陷＝上述2项红基线。工程fixture不证明模型中文标题已达到负责人要求。无生产部署，线上SHA UNKNOWN。

回滚：确认工作区无后续冲突后普通 `git revert 8f15226757baa74c62615a52c5446e1930b15f25 8ef6600d834b11e3cc6391810c79276b8c0126b0`，回归并正常重启App；不reset/强推，不删研究/正式数据。负责人测试运行中不得擅自执行回滚。
