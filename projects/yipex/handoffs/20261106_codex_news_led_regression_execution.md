# YiPex 0.7.2：新闻启发式选题同源回归实测

2026-11-06。**确定性回放VERIFIED；真实审稿INCOMPLETE；编辑效果待负责人验收；NOT_DEPLOYED。**

- Context revision pinned：`65dae4ce51e8c62ae0a493127687127fb3b7cf88`。已读最新cloud handoff与增长仓库完整执行说明，原工作树干净，按提交链ff至`feat/editorial-v072` / `0b94caea1f5e9bc811be40a82c39aa6994d60a3b`；该SHA为实际被测源码，双prompt1.2.0。本轮只执行回归，不改业务源码、prompt、测试或验收标准。
- 固定原始`plan_5cb65e4d68db4bf2ac616f1f8b83f756`，684892 bytes，SHA256 `044d487996a95f4db891dba2e1f2136809004988b5a36d25fe5e949bcc19108f`。16条来源的extract/日期/状态/顺序原样复用，发送前均验证sources SHA256 `53db1613b506b948c016d27598a96e32ddfe6f33dfc7cf057de94d9c80e24f2c`；无重新采集、替换失效地址或混入后续资料。只验证冻结资料，不宣称重新联网事实核实。
- 报告提交：`98d518a9ddba253511c0b3d322355985f601d250`，已普通push原分支。只新增[对照报告](https://github.com/xuejh9-png/yipex-growth/blob/98d518a9ddba253511c0b3d322355985f601d250/docs/20261106_V072_NEWS_LED_REGRESSION.md)与[结构化证据](https://github.com/xuejh9-png/yipex-growth/blob/98d518a9ddba253511c0b3d322355985f601d250/docs/20261106_V072_NEWS_LED_REGRESSION.json)，包含10原方向→13新候选逐项映射、实际标题、审稿原字段与弃用理由、证据问题、调用和测试指纹。没有合并main。

## A：原候选与原审稿的确定性门禁

执行`/Users/c0437/.local/bin/python3 tmp/v072-news-led-20261106/regression.py replay`：旧生成上下文指纹完全重建，旧10题最终状态与标题精确复现。旧推荐002；新推荐001/002。001合并别名后纠正为single_event并保留scope_correction；003仍NEEDS_EVIDENCE，`letting users buy`对原文`letting them buy`的错误未被改成通过，最终提示不再混入已修正初审字段问题；其余状态不变。零新增调用/费用，A不生成新标题。

## B：新版真实生成与审稿

同源各调用Planner/Reviewer一次，实际13候选、`REVIEW_INCOMPLETE`、正式推荐0。首个技术失败在Reviewer解析：开头说明文字导致JSON第1行失败；提取围栏后第329行第53列仍有字符串内未转义换行，finish_reason=stop，原响应完整留存。只为展示真实输出以`json.loads(strict=False)`取证读取拟题/拟判，未改字节、未重新执行最终门禁、未把它当成功审稿；不自动付费重试。

真实拟题例：“三星把 USDC 装进了存着信用卡和登机牌的那个钱包”；“USDC 承载七成多交易量，流通份额只剩 27%：发行商的钱从哪来？”均来自失败审稿，不是正式推荐或人工认可。三星生成端仍brief且保留“入口扩张但成本未消失”的常识结论。其余方向和原题对照详见报告。

证据复核：23条claim_checks中20条可在冻结extract定位，3条不匹配（三星2、Uber1）；可定位不等于语义正确。金额备注将2.7/2.85 billion误写为2.7/2.85亿，差10倍；审稿称10月23日相对11月6日仍在7天内，错误。兼容设备数/可用账户不能写成稳定币用户数；Circle分母不同不能强造因果；ACI/HKMA仍pilot；Chainalysis仍无可核正文。按云端要求失败先审计，本轮不继续乱改prompt。

两次DeepSeek实际返回model=`deepseek-flash`，thinking=false、max_output_tokens=32000、temperature未传/服务默认，无seed。输入61907/输出29529/缓存输入512（输入子集），Provider135.276秒。按既有费率估算新费用**¥0.36396137**（生成.19406703、审稿.16989434），在既有¥0.50单批上限内；非账单核销，原批¥0.31533255未重复计费。

## 测试、保护与未验证

- 实际运行`python3 -m unittest tests.test_industry_stories tests.test_stablecoin_events tests.test_hot_topic_editorial tests.test_story_editorial -v`：106项/4.288秒，OK。
- 实际运行`python3 -m unittest discover -s tests -v`：754项/131.630秒，1F+1E；与本聊天此前实际旧基线752项/118.537秒的失败ID集合完全相同。Error=`test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused`（registered）；Fail=`test_article_reliability.IsolatedArticleBuildTests.test_eleventh_and_twelfth_bilingual_articles_pass_existing_browser_qa_and_scope_preview`（zh publication_consistency）。新增2方法含多个正反场景通过。旧全量基线未在本轮重检出运行；A旧门禁本轮重跑。不能称全绿。
- 原计划、23个topics文件/评价与选择记录、506个文章文件、5个知识文件内容与路径集合不变；正式jobs10/agent_runs94/events454逐行hash不变；项目配置、双prompt、官网Git状态不变。私有完整证据留在本机忽略的`tmp/v072-news-led-20261106/153905/`，没有覆盖原始日志。
- 未验证：App/UI、CI、独立工程审查、运行中App是否加载新模块。没有安装/打包/重启App，没有创建正式文章任务，没有部署、发布或修改正式文章/官网/CRM/权限。待负责人决定标题值得打开与否；模型自评、原始拟保留数量不作为业务成功。
- 已知缺陷：真实Reviewer格式失败未修；两项原有测试失败仍未修。下一轮需先讨论解析失败及三星产业问题深度，不自动补调用。
- 回滚：本次报告可普通`git revert 98d518a9ddba253511c0b3d322355985f601d250`；云端完整7提交若另获撤销指令，在干净树用`git revert --no-commit 18379c5..0b94cae`再commit与回归。只revert末尾0b94会仅撤测试；不reset/force、不回写正式数据或批准稿。本轮未执行回滚。
