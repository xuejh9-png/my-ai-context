# YiPex 工作台 v0.7.2｜Codex 实施与真实编辑验证交接

2026-11-05。**READY_FOR_REVIEW / EDITORIAL_NOT_ACCEPTED / THIRD_TITLE_UNRESOLVED / NOT_DEPLOYED**。

## 版本与范围

- 原任务：[Issue #23](https://github.com/xuejh9-png/yipex-growth/issues/23)，沿用[PR #21](https://github.com/xuejh9-png/yipex-growth/pull/21)，Open，未合并main。
- Context revision pinned：开工实际拉取并读`7415622ecb30d7d46b5e1d5339748477dacb09a3`；同步时发现并拉取负责人追加要求`ff663f6e733826a7a0554f106805258968a434fa`，同时核对Issue评论；追加要求覆盖旧最终4–6配额，未覆盖其他门禁。两份任务书均已读取。
- 源码：`yipex-growth` / `feat/editorial-v072`，接手前`6a2da20070a00110c11a17a971bcba7295b39ee7`（工作区干净），main基准`cce772569bd0ed6a36a2c482ec71f097b2718ea2`。
- 最终已推源码/证据HEAD：**`ede8395d11449f46418e1485680ee1b3a1301268`**，`git ls-remote`已核对。实现与最终全量被测源码：**`4d8db05fd75bd74804babb6c72222ed17fa9705f`**；HEAD相对此提交只增改README、CHANGELOG、SYSTEM_MAP、验收报告及JSON证据。
- 本轮四个提交按先后为`9d0624fb126144445def02f9ed6a13c2f68c1a2d`、`6f24457a16bd3dd9d6ee77e14edb24904363071c`、`4d8db05fd75bd74804babb6c72222ed17fa9705f`、`ede8395d11449f46418e1485680ee1b3a1301268`。
- 修改：`research.py`、`topic_planner.py`、`pipeline_v2.py`、`web_ui.py`；Planner/Reviewer/Writer三份prompt；三份测试；README/CHANGELOG/SYSTEM_MAP和三份紧凑证据/报告。完整文件清单可用`git diff --name-only 6a2da20070a00110c11a17a971bcba7295b39ee7..ede8395d11449f46418e1485680ee1b3a1301268`复核。工作区根CURRENT_TASK另已更新。
- 未动：官网、CRM、批准正文、发布脚本、生产任务三表、凭据和权限；无依赖/Agent/付费搜索/数据库迁移，不合并或发布。风险MEDIUM / REVIEW_OPTIONAL，单执行者；没有声称独立工程审查通过。

## 实际改造

独立调查发现：主事件键与去重限制跨事件故事；新闻室标题/原文窗口漏研究；机械标题形式奖励公司摘要；审稿撤回/收窄不能覆盖旧断言；审稿排序、灵感空台账及最终简报投影存在损失。

复用现有JSON支持多事件产业/区域故事，逐件来源/别名/事实集去重；跨期一手背景保留日期；先形成文章中心判断再写标题。独立审稿按claim_id保留/收窄/撤回，最终论点/开篇/路线/事实统一传到Brief/Writer，失败旧稿只作审计。未照搬四个程序检查，也未加入12个失败标题黑名单或固化参考标题。

追加后策略1.8：同批探索目标12–20（自动默认16、半自动12），没有最终推荐上下限；0/3/9正常返回，保留全部合格项和淘汰明细。覆盖不足是中性说明，真实原文/台账/独立审稿故障仍报错。同次审稿可REVISE_TITLE，无自动第三次调用；预算/去重/来源/公开USDC口径/批准与发布护栏保持。

## 真实编辑结果（不能用模型分数宣布成功）

- 固定15源快照两侧同hash：`0c1660ac52e84d8a59ff3bbd191989a11ebcae24bf3916bcb00f722afb0468f4`。v0.7.1推荐4，新版1《USDC 交易量占 79%、市场份额却降到 27%：发行商的两套成绩单》。匿名独立API评读偏好旧版，且其自身计数有错；**未证明新版胜出**，不恢复负责人否决的旧稿。
- 去标签的新10份真实一手迁移素材形成3题。负责人认可前两个标题风格，仍不等于发表批准：**《港元稳定币的第一站，是银行 App 里的一个钱包》；《银行发稳定币，香港、美元区与欧元区组了三种局》**。
- 第三题《稳定币在铺结算轨道，企业侧还在观望》方向认可、标题未认可。两次真实REVISE_TITLE为《银行把稳定币接进结算后台，可 148 家美国企业里只有 8 家打算用》《稳定币先进入银行结算后台，企业付款端还没有跟上》。前者程序曾放行但执行者退回（旧区域样本泛化、试点强度）；后者被程序拦下，仍暗示不可比时点的当前供需差。**第三题未进入Brief/Writer，没有手写新题冒充API生成。** 前两个逐字保留，正式App当前显示这两题。
- 普通OSL/Banking Circle合作、Circle/Volante集成单独题被DROP/降研究；以太坊测试网延期不成稳定币故事；单公司流通量不证明支付采用。汇总银行联盟、发牌和上线可形成产业组织比较，逐件保留不同日期/阶段。
- 第一阶段联网热点1/研究0保留历史。追加后的两批全新真实研究+审稿：热点16可读/12错误、9事件、10方向→0；灵感16/9错误、9事件、9方向→2。后两题退回Circle公司财报摘要和“还在起名”的过时状态，执行者不认可其为质量成果；未回填正式App。
- 新发现根因：官方新产品名上线标题不含通用stablecoin而漏读。最小修复为官方新币名增加有限发现线索，不当资产类型证据，不固化素材URL。最新实际采集已同时读取9月命名与10月23日RedCoin上线。复用原候选只做一次新真实审稿，最终0：原文/主张不全、旧状态不成立、重复或仅公告等继续拦截；该诊断不是额外“新生成批次”。
- 两批宽池实际仍仅10/9方向，未达到12研究目标；说明有限原文覆盖、单供应商语义审稿和公司摘要倾向仍是约束，不能把扩大prompt数字当成质量改善。
- 银行跨地区题实际Planner→Writer至WRITER_DONE；最终Writer复用已付费Planner，真实生成开篇兑现同一产业命题。样稿仍有由公告推断当前主体未成立等缺证说法，没有整篇内容批准/翻译/发布；第三题真实Writer未完成。

## 验证证据

- 命令：`/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v`。
- 改前728项/69.362秒，1 failure+1 error；最终源码4d8db05：**752项/75.517秒，同一1F+1E，失败ID集合精确相等**。没有按总数判断回归。
- 两项：`test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused`（KeyError registered）；`test_article_reliability.IsolatedArticleBuildTests.test_eleventh_and_twelfth_bilingual_articles_pass_existing_browser_qa_and_scope_preview`（zh分类缺公开资源中心/列表证据）。未改官网或测试使其假通过。
- 跨事件/主张修订/最终投影/排序/动态数量/5方向不足/无来源异常/品牌发现等新增24项。相关93项与最后覆盖提示相关63项通过。12→3的三个替代选择分别通过Mock Brief→Writer，9项全部保留和可选，0项返回完整淘汰原因；这是合成契约测试，不是实际好题证明。
- 浏览器实测隔离0/3/9（第3、第9项可选择、最终标题正确、未点生产），原路径Mac App重建0.7.2固定签名核对，正常重启后实际显示两个真实标题、无数量红警，正式API策略1.8/min0/maxnull。正式jobs10、agent_runs94、events454逐行序列hash前后相等；官网Git状态不变。
- 已留回执估算费用**¥4.22526074**（前阶段¥3.40153778，本次新增¥0.82372296）；另一次早期标题审稿因实验断言失败未保存回执，费用**未核实**，单请求预算上限¥0.14。已修实验脚本先保存后断言；不是零费用，也不是供应商账单。新研究批单次总费¥0.29924164/¥0.28948231，后者诊断审稿累积¥0.42616548，仍低于既有¥0.5。没有提高生产预算。
- [最终验收报告](https://github.com/xuejh9-png/yipex-growth/blob/ede8395d11449f46418e1485680ee1b3a1301268/docs/20261105_CODEX_EDITORIAL_RECOVERY.md)、同目录`codex-editorial-20261105/evidence.json`与`flexible-evidence.json`含真实标题、原因、来源hash、模型回报名和费用。Mac完整原文/原API/中间失败/测试日志保留在忽略目录`yipex-content-factory/tmp/codex-v072-20261105/`，非产品副本，未清理唯一证据。

## 遗留与发布状态

- 待确认：负责人是否愿意打开两个保留标题、行业解释是否产生新认识；第三题仍未改好，不能标EDITORIAL_APPROVED。
- 已知缺陷/风险：上述两项既有测试；模型仍可能把旧状态推为当前、将不同群体时点构造成反差；“第一/只有”等排他断言仍需人工核查；最新研究池未达12；两次调用同供应商，盲评不胜旧版。
- 未验证：CI、独立工程审查、真实手机多视口、整篇事实审查与批准到发布链路；第三题真实Brief/Writer。不能把Mock与WRITER_DONE当发表批准。
- 本机App0.7.2验证属本地更新；**官网/文章未部署或发布**，线上SHA **UNKNOWN**。Issue保持Open，由负责人最终验收。

## 回滚

先确认工作区干净、没有后续冲突；在源码仓库逆序执行：

```sh
git revert --no-edit ede8395d11449f46418e1485680ee1b3a1301268 4d8db05fd75bd74804babb6c72222ed17fa9705f 6f24457a16bd3dd9d6ee77e14edb24904363071c 9d0624fb126144445def02f9ed6a13c2f68c1a2d
/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v
```

正常退出/重开App，回到接手前6a2da20源码行为，不reset/强推、不删任务/历史。App备份：`.factory/backups/mac-app/20261105-152402-v0.7.2.GYqlfb/rollback-app.tar.gz`；外壳使用外部Python源码，**只恢复App壳不能回退逻辑**。无数据库迁移、无本轮生产回滚。本handoff自身可用普通revert其提交撤销，不覆盖历史文档。
