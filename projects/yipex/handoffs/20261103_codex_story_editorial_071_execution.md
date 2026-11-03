# 0.7.1真实热点与故事编辑：施工交接

状态：READY_FOR_REVIEW / NOT_DEPLOYED。工程与下列验证已完成，编辑质量尚未获负责人批准。

- Context revision pinned：e43b9f8c1d36d816fbad9c3a78ca086094d051bb；开工/收尾均pull --ff-only并核对远端。
- 任务：[已批准任务书](20261103_codex_workbench_071_editorial_story_quality_update.md)。负责人追加明确否决原有标题并要求删除；旧稿全部作废，不作为新推荐输入或正面风格样本。
- 仓库：xuejh9-png/yipex-growth；起点49fe46835b2467a6490bc85ad638be909c92ed0d。
- 已推源码分支fix/story-editorial-071，最终提交ff5c7e3028a019c7c19776a4bbbc1bbe5b40b08b；[草稿PR #20](https://github.com/xuejh9-png/yipex-growth/pull/20)，未合并，main仍49fe468。无强推或历史重写。
- 最终运行/全量被测SHA：fd8fdf7eea01dd3c07c21e3b5585794b20410433；其后ff5仅增加文档/JSON证据/截图，运行文件无差异。
- 本机现有App原地重建并正常重开，固定受信任签名严格校验、Info.plist/API/页面均0.7.1。未升0.7.2，正式任务仍11篇，未自动选题建单或批准/发布。
- [完整报告及必要证据](https://github.com/xuejh9-png/yipex-growth/blob/ff5c7e3028a019c7c19776a4bbbc1bbe5b40b08b/docs/20261103_STORY_EDITORIAL.md)。

## 本轮修改

研究抓取增加有限原始新闻室、日期与来源轮换，保留段落内链接/加粗上下文，拒绝待加载正文壳；提示词以真实公司行动和商业故事为入口，Deck只校核事实。数字标题需原文/单位/基期溯源，近似数量也不能漏检。保留8个内部方向、最多4推荐，不补假题。

旧策略不再由latest API回填；按追加授权删除11份原旧候选缓存，另撤1份不合格中间批次，不改正式任务、批准稿和实际选择事件。watch只表示相对次序，不再机械否决达标ARTICLE。

选题使用既有CONTENT_OUTPUT档位，同一模型/¥0.50上限；只改选题tier，Writer/Reviewer、发布账号与其他project设置未变。截断重试计入各次回执费用并检查剩余预算。无需客户动作的行业简报允许空动作但必须有字段；真实必需动作仍不允许丢失。无新依赖/Agent/付费搜索/常驻服务/数据库迁移/发布平台；官网、CRM、权限与长期业务决策未改。

本机保存的project.json有旧模型快照，故已单独更新topic_planner.tier；只拉源码不一定覆盖其他旧安装的该字段。修改前配置在忽略目录备份，反向还原该字段后的JSON深相等已断言。

## 实测

命令在工作台仓库根目录执行：

```sh
/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v
# Ran 689 tests in 181.275s
# FAILED (errors=1)
/Users/c0437/.local/bin/python3 -m unittest tests.test_story_editorial tests.test_content_strategy_v1 tests.test_hot_topic_editorial tests.test_v16_topics tests.test_v07_research_topics tests.test_v2_pipeline tests.test_budget_cost tests.test_shutdown tests.test_publish tests.test_workbuddy_unified -q
# Ran 167 tests in 50.088s / OK
```

唯一错误仍为test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused / KeyError registered，与666项改前相同失败ID。未删/跳过/放宽测试；隔离第11/12篇官网浏览器QA为52/54页、errors=0。JS语法/diff检查通过。

实际操作原生App内容页、热点开关和生成按钮；两批同日独立新抓取各12来源→8评估→初荐2。API回报deepseek-flash，57.157/59.815秒，¥0.12080668/¥0.11284152。现场独立事实QA改选模型已有的明确试验备选，另一题因无证最值/试点可用性暗示降修订；当前正式cache为1个待验收候选。这是本批人工QA，**不是新增自动二审**，raw模型输出未改。原生窗口已核对；真实数据1440/1024/768/390宽无溢出/pageerror。

隔离Planner首次被旧空动作门禁误拦，已花¥0.04059374；修复后逐字节复用已付费响应，只新调用真实Writer，到WRITER_DONE，重试39.386秒、累计¥0.10961455。开篇保留Uber/汇丰、部分持仓和试验；没有产品植入或客户作业，但后半仍有过强概括，不能当出版审核通过。

## 必须保留的限制

- **待负责人验收**：真实选题/标题与成稿效果。匿名评读不稳定：探索对照偏好新，严格同源快照偏好旧机制论证；不能称新版盲评胜出。模型票选不改变负责人对旧标题全部否决的决定。
- **未验证**：Allium原报告与Binance指定页可读正文，部分403/加载壳、跨日稳定性、真实手机、CI、独立工程审查、新稿完整独立内容二审/双语/SEO/素材/正式发布全链路。8个非G样本有真实采纳/降级理由，但不可读正文不假装成全文迁移验证。
- **已知缺陷**：既有registered错误；模型仍可能给出过强因果/比较/商用暗示。G1来源金额归属、G2试验、G3哥伦比亚试点、G4非USDC行业资产及公开限制均不可外推；G5不同基期门禁有确定性测试，实际Allium数字仍未核实。N1低次序不是Visa黑名单。
- 捕获19份回执已知估算合计¥3.10199871，含截断/对照/正文，非账单；另一次原生高推理截断无usage、费用未知，HTTP402无usage不能记0。余额不足时暂停真实调用，负责人选择充值后继续；未替换凭据/扩大预算。
- 新文章/社交发布为零；官网NOT_DEPLOYED，线上SHA UNKNOWN。业务获客效果未验证。

## 回滚与接手

核对后续改动后普通revert本分支实现提交并重测/原地打包，不reset或强推。退出App后只将本机topic_planner.tier恢复为备份STANDARD，不能整体覆盖后续project设置。上一包经校验压缩快照在.factory/backups/mac-app/20261103-163621-v0.7.1.CcubUQ/rollback-app.tar.gz；App壳不是Python源码快照。按负责人要求删除的废稿不恢复。

下一步是负责人对App中实际新标题的编辑验收；不要把本PR/截图/模型评读当成已批准稿，不自动合并或发布，不从历史材料恢复废稿或改变长期业务事实。
