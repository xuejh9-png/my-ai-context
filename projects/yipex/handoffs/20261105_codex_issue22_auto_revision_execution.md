# Issue #22 自动修订闭环与最终原标题卡片

2026-11-05 · READY_FOR_REVIEW (ENGINEERING) / EDITORIAL_NOT_ACCEPTED / NOT_DEPLOYED。

## 最新负责人纠正：必须先读

**对话里用来解释的前后对比图，不是前端设计要求。保留原来的标题选择卡片和「用这个」，过程放折叠详情。** 本轮一度误将说明图做成默认对照框，已在19b337c撤销。不要根据此前Issue文字/旧截图再改回。企业方向保留《机构明明在加速给稳定币铺路，为什么企业却不着急上路？》，不要换成另一篇“结算与付款区别”的机制解释；问题前提仍须证据核验。

## 版本与实际范围

- 原[Issue #22](https://github.com/xuejh9-png/yipex-growth/issues/22)，续[PR #21](https://github.com/xuejh9-png/yipex-growth/pull/21)，保持Open，不合并、不重新打包、不发布。
- Context revision pinned：开工与收尾实际pull/读取`472567dd4821f0fab56d088042670bb4582e113f`；最新原任务为Issue #22评论6655224329，本轮对话即时纠正优先。
- 源码`yipex-growth/feat/editorial-v072`，起点`13c9262886a7d5e9f4105996863b5c76f4824243`，干净且与远端一致。
- 自动闭环实现`fe9f5ce7fe3b15ec6d55043ba7bf5d2cdfc3b8e3`；最终UI恢复与完整被测源码`19b337c960e724738bcca9b9d78d95a708de7547`。
- 最终已推HEAD **`3c1b2736bc5c7e894180e05bcd0348cec0bc3568`**；相对被测19b337c仅README/CHANGELOG/SYSTEM_MAP、说明与JSON/截图。
- 只改topic_planner/web/web_ui、topic_reviewer提示词及必要测试；研究层、白名单、模型档位、单批0.50元、版本0.7.2、依赖/Agent/数据库结构/官网/CRM/批准稿/发布权限未改。

## 完成行为

生成→独立二审后，对本批可修项在剩余预算内最多一次批量请求，逐项重跑原门禁。仅修标题、可收窄论点、必须新增证据分流；不让用户先填题，不因“试过”自动PASS。自动阶段无网络/截断扩容重试。

请求前意图落盘，响应与费用先落盘再核验。有响应的恢复不重发；无响应的中断标结果/费用未知，不重复付费。页面重载只做本地响应恢复。失败/不足/坏JSON标AUTO_REVISION_INCOMPLETE；人工介入是折叠的次级动作。

最终界面恢复普通标题卡片；合格题原「用这个」选择保持，未核实方向显示简洁标题，原稿/AI新稿/原因仅折叠查看。两个负责人标题目标是条目数据，不写成全局生成答案，不当事实批准。

## 真实结果与限制

- 固定10源正文完全相同（sources SHA `8756e8ea14d65e8dbd06fa520f87e006feaa7b8bb297c43d5b938274ca444506`），新隔离验收批真实生成/二审/自动一次。实际自动新稿《同样由银行发稳定币，为何长成三种不同样子》《机构间结算跑通了，不等于企业付款就跟上》均被门禁拦住，负责人也明确否决其表达；未声称编辑成功。
- 负责人随后明确标题/故事目标，原批余款内两次指定标题复审（不是自动生成成果）。银行目标为《香港、美国和欧洲的银行都在布局稳定币，但它们做的不是同一件事》；企业为上述“铺路／上路”问题。模型仍另写过强/抽象稿，当前主视图保留负责人目标并标待核验，不冒称PASS。企业缺同市场近期采用/意愿与机构推进的可比证据。
- 4个未见一手URL迁移（与此前63 URL集合无交集）：Circle Arc、Circle Foundation支付项目、Circle Q2业绩、HSBC 4月代币化存款；均用原白名单，失败/不允许的来源不使用。该批二审1合格，自动一次另1题过工程门禁，2题留研究；通过不等于编辑认可，仍有财报摘要倾向。
- 自动修订题《USDC 转得更多，Circle 的收入仍由储备利息撑起》在隔离真实Planner/Writer到WRITER_DONE，最终标题/季度范围一致；未批准正文、未写正式任务、未发布。
- 完整实际标题、输入/输出、费用、风险及最终截图：[验收记录](https://github.com/xuejh9-png/yipex-growth/blob/3c1b2736bc5c7e894180e05bcd0348cec0bc3568/docs/20261105_AUTO_REVISION_LOOP.md)。本机原始回执`tmp/auto-revision-20261105/`，紧凑证据`docs/codex-editorial-20261105/auto-revision-evidence.json`。

## 验证、成本与回滚

- 被测19b337c：`/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v`，785项/67.800秒，1F+1E；改前769项/74.193秒，同一失败ID：`test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused`（registered KeyError）；`test_article_reliability.IsolatedArticleBuildTests.test_eleventh_and_twelfth_bilingual_articles_pass_existing_browser_qa_and_scope_preview`（zh分类publication_consistency）。新16项，相关116项/3.491秒通过；旧手动复审测试改为严格核对“保留已有自动历史+新增一次”。未放宽事实断言。
- 最终原卡片Chrome 16项通过，1440/1024/390无溢出、无pageerror，选择/标题传递正常、无默认对照版式、详情折叠。Python编译/JS语法/diff检查通过。
- 本机原0.7.2正常重启加载源码、签名严格验证及原生截图已核对，未重新打包；正式三表10/94/454行哈希前后相同，官网工作树干净，原记录未删除。没有正式App生产/付费点击。
- 新10次有usage请求估算共 **¥0.81885948**：固定3次0.31242664；迁移3次0.20109943；负责人新目标复审2次0.08859608；隔离Planner/Writer2次0.21673733。各选题批≤0.50；指定目标批最终0.40102272。非供应商账单；无本轮新缺失usage。旧批0.46666124未重置，原始记录保留。
- 未验证：独立审查（MEDIUM/REVIEW_OPTIONAL）、CI、Safari/Firefox、真手机、原生实际付费点击。待确认：负责人编辑终审、企业方向的新证据。已知限制：两项红基线；模型仍可能抽象/摘要化或引入缺证解释。工程闭环通过不代表编辑质量达标。
- 回滚：无后续冲突时普通逆序`git revert 19b337c960e724738bcca9b9d78d95a708de7547 fe9f5ce7fe3b15ec6d55043ba7bf5d2cdfc3b8e3`，回归并正常重启App；源码基线`tmp/auto-revision-20261105/source-before.tar`，不reset/强推、不删研究/正式库。无迁移/生产发布，无本轮线上回滚。
