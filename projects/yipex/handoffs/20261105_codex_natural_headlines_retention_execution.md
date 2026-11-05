# YiPex 工作台0.7.2｜自然标题与研究保留施工交接

2026-11-05 · **READY_FOR_REVIEW / GENERATIVE_EDITORIAL_NOT_ACCEPTED / THIRD_TOPIC_RETAINED / NOT_DEPLOYED**。

- 任务：[Issue #23](https://github.com/xuejh9-png/yipex-growth/issues/23)，续原[PR #21](https://github.com/xuejh9-png/yipex-growth/pull/21)，保持Open、不合并。负责人本轮要求读交接后施工；最新自然标题任务书是本次验收依据，不把任务书内“ChatGPT只做交接”当作禁止Codex实施。
- Context revision pinned：开工与收尾均实际pull --ff-only并读取 `fef628e4643241b649537f95b5948258bfdd44e5`；决策、同步协议、原恢复/宽池/最新自然标题交接与上轮实施回执均已读。
- 源码仓库 `xuejh9-png/yipex-growth`，分支 `feat/editorial-v072`。改前 `ede8395d11449f46418e1485680ee1b3a1301268`，本地/远端一致且干净；main `cce772569bd0ed6a36a2c482ec71f097b2718ea2`。
- 实现与完整被测源码 **`257a13cd076df81a75123627ff59e9827e11ce1f`**；首次交付文档HEAD `713d08ea01883818d9a5f59562b6ecb295a09f53`，已推送且ls-remote一致。最后证据对账SHA见本文件末尾；相对被测提交无源码变化。

## 完成与边界

1. 复用review/rejected JSON，把标题待修、研究待补、审核待完成与真正DROP/重复/简讯分开；旧候选读取时同样可见。保留不是生产批准。
2. 现有retry-review接口支持candidate_id/title，显式复审一题，不重生成、不改其他题；记录改前/提议/最终标题、原因、门禁与费用。人工改题须复审，数字/阶段/公开币种/正式及同批去重不绕过。
3. 初始仍两次调用；每批0.50元不变，复审扣除此前全部已知费用，失败usage计入，预算不足/费用未知不发起请求。只改两份选题提示词、topic_planner/web/web_ui与17项新测试；无Agent/依赖/迁移/版本升级。
4. 新研究数量/最终动态配额既有实现保留，没有重复施工。正式三表10/94/454行哈希前后相同；官网工作树仍干净，无正式文章、批准、CRM、权限或生产发布。

## 真实编辑结果：不要包装成成功

- 冻结10源逐字一致（sources SHA `8756e8ea14d65e8dbd06fa520f87e006feaa7b8bb297c43d5b938274ca444506`），固定批8方向→0自动可生产，保留7。新联网16源/9方向→0；10项发现/读取错误含新闻室，不是总来源减数。
- B真实自动改写仍有“香港已进App、欧美还在组局”及很长的机构进度清单；最后固定批《银行做稳定币，路径比牌照更决定它们能碰到谁》仍缺比较证据/自然表达，未获编辑认可。不能写成模型已经学会好标题。
- **《稳定币这盘棋，银行们各有各的下法》来自负责人**，本轮作为人工提议经同一真实独立审稿/门禁通过；不是模型独立生成的成功正例。新固定批由0变1，仅证明安全提题复审可用。
- 原A《港元稳定币的第一站，是银行 App 里的一个钱包》本机原批未改；“第一站”的排他范围仍待出版级事实核查。
- 第三题保留研究，旧调查是2025-09美国第四联储区148家企业，不证明当前全球采用或与银行试点存在因果。两次本轮单题尝试被预算预检阻止，无新C调用/费用；未宣称修好了第三题。
- 真实隔离Planner→Writer到WRITER_DONE，最终标题和共同问题未漂移，但开篇仍用现在时概括旧筹备状态，正文“技术并非关键/治理结构天然更慢”等因果过强。未批准、未进入正式库、未发布；不能称出版级事实通过。

完整12失败案例逐项对照（含缺原文未验证）、实际标题、事实边界、成本、截图与回滚：[源码验收记录](https://github.com/xuejh9-png/yipex-growth/blob/feat/editorial-v072/docs/20261105_NATURAL_HEADLINES_AND_RETENTION.md)。紧凑JSON：`docs/codex-editorial-20261105/natural-headlines-evidence.json`；原始模型/来源/Writer回执在本机`tmp/natural-headlines-20261105/`。

## 实际验证与成本

- `/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v`，被测提交257a13c：**769项/70.966秒，1F+1E**；改前752项/78.826秒，同一失败ID集合：
  - `test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused`，KeyError registered。
  - `test_article_reliability.IsolatedArticleBuildTests.test_eleventh_and_twelfth_bilingual_articles_pass_existing_browser_qa_and_scope_preview`，zh分类publication_consistency。
- 直接相关100项/2.740秒通过，新17项；原0/3/9测试继续通过。JS语法、Python编译、diff --check通过，未改旧测试/放宽断言。
- Chrome真实渲染13项通过，1440/1024/390无溢出、无pageerror；交互用隔离合成夹具，真实模型结果只读展示。原生0.7.2签名校验、正常退出/重开、新PID/API/新保留区截图均已验证；外部源码加载，无需重打包。CUA两次超时，未冒称原生付费点击通过。
- 本轮9次有usage请求估算 **¥0.96340921**：B两次0.12664089，新联网两次0.27161005，最终冻结两次0.28177252，负责人提题复审0.05814145，隔离Planner/Writer0.22524430。跨多个验收批次，各选题批累计≤0.50；两次C预检未请求。旧批此前0.34002035不重复计为新费用。非供应商账单，无本轮新缺失usage回执。
- Mac原批只追加负责人反馈状态记录：1通过（原A）、2保留待修/待核实、3本轮不选；原始记录保留。原批与验收回放共享同一付费generation，核对context_hash后，把B两次复审计入共享累计预算0.46666124，防止复制记录重置余额。独立保留新固定批人工提题复审记录，不互相冒用核查。
- 无独立工程审查（MEDIUM/REVIEW_OPTIONAL）；CI、Safari/Firefox、真手机、原生实际付费点击未验证。

## 遗留与下一步

- **未验证**：原12案例中缺完整原文的卡业务、日本规则、收购等单例；上述浏览器/原生点击/CI/独立审查。
- **待确认**：负责人对实际标题及故事质量的终审；原A“第一站”事实范围。
- **已知缺陷/限制**：两个既有红基线；自动中文标题不稳定，第三题证据仍缺，Writer仍有过强概括。下一位从真实回执继续，不重复开发数量/事件聚合/单题复审，不把人工提供标题通过当自动编辑成功。
- 回滚：无后续冲突时普通 `git revert 257a13cd076df81a75123627ff59e9827e11ce1f`，重测并正常重启原App。基线快照在`tmp/natural-headlines-20261105/source-before.tar`。保留研究/正式库/批准稿，不reset/强推；无迁移，无生产发布，线上SHA UNKNOWN。

## 最终远端交付

- 源码最终HEAD：**`13c9262886a7d5e9f4105996863b5c76f4824243`**，普通push成功；相对被测257a13c仅文档/JSON/截图变化。PR保持Open，未合并。
- 本机App新服务PID75851之后再次正常重启用于核对共享预算；最终以`/api/ping`当前PID为准，不用旧PID冒充仍运行。原生0.7.2已观察到研究保留区，累计费用与usage回执一致。
