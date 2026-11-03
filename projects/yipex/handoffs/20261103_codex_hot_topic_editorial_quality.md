# YiPex 热点编辑质量修正交接 · 2026-11-03

状态：READY_FOR_REVIEW / VERIFIED（实现和下列实际验证） / NOT_DEPLOYED。内容出版效果与业务增长未验证。

## 任务与真实版本

- 执行入口：[负责人需求](20261102_chatgpt_hot_topic_editorial_quality_requirements.md)；最后反馈认可当前方向与主标题，候选偏少及备选标题死板列P3，不代表批准具体选题或正文。
- Context revision pinned：`d0e562edb7009877d7d81d232f8a7eea1aff4ab6`，开工及同步前 `git pull --ff-only` 成功；未改 DECISIONS / PROJECT_CONTEXT 长期业务规则。
- 源码仓库：`xuejh9-png/yipex-growth`；本机 `/Users/c0437/Desktop/yipex网页设计/yipex-content-factory`；分支 `feat/hot-topic-editorial-quality`。
- 修改前 HEAD：`00b7655f6dfb45ad722aa9534488e49a50cadbf9`，原分支 `fix/article-publishing-reliability`；远端 main 当时及同步前均为 `1306fffafde97dc82ea2e70612523226f1212b35`。先核对未提交/未跟踪改动、远端及PR #18/#4/#2，没有 reset、清理或覆盖。
- 上一轮未提交0.7成果先保存 patch/未跟踪归档，再独立 checkpoint：`7dbb8191d3aac14bf8444a170b93c7b245d1e458`。本轮编辑实现：`56a60523fabb7285eaece73698e4ff482127d8cc`、`3a14a9e2635930a867b3b436c215ea74fb90c43d`、`f78165ed07d80edf4c28be4788e7ba03f1cfb407`。
- **最终源码提交/已推送远端 HEAD**：`b29b989b6dab9f2b4affca06e1ee57e033a6ddb9`；`git ls-remote --heads github feat/hot-topic-editorial-quality` 已核对相同 SHA，工作树干净。
- **最终实现被测 SHA**：`f78165ed07d80edf4c28be4788e7ba03f1cfb407`。它到最终HEAD仅7个报告/样本/图片文件，无代码差异。
- [草稿 PR #19](https://github.com/xuejh9-png/yipex-growth/pull/19)，基于现有 `fix/article-publishing-reliability`（PR #18）保留上一轮成果，不合并旧PR、不改历史、不部署。产品版本仍0.7.0，提示词版本单独追溯。

## 实际改动与下游

- `prompts/topic_planner.md`、`yipex_factory/topic_planner.py`：先判断主读者、具体收益、客户需求证据与职责边界，以及ARTICLE/NEWS_BRIEF/RESEARCH/DROP；取消“企业/财资”词和问题字面重合加分、取消组件分数排序；按编辑顺序及真实标题备选选择，替换题时同步推荐理由。保留数字/承诺辅助约束，来源编号只是溯源、不充当语义证明。
- 同一候选全部字段受事实/因果边界约束，新增模型 `support_check` 复核记录；缺失/负面或有未获支持主张时不能直接进入长文。未讨论的范围外缺失信息保留为限制，不一律阻塞。模型复核不是自动事实核查。
- `pipeline_v2.py`、`prompts/writer.md`：选题故事、开头、读者收益、服务商职责、客户动作、产品关联与来源限制冻结到 metadata → topic_alignment → 简报 → Writer；缺投影则停止且无效结果不污染重试缓存。保持独立行业分析，不强塞客户管理清单或YiPex产品段落。
- `research.py`：复用现有读取能力，允许HKMA、Elliptic及限定的Circle官方合约路径作为来源；无新增搜索/依赖/服务。
- `web.py`、`web_ui.py`：补充读者收益/推荐理由、简讯研究分组与原生成日期/缓存过期提示；没有领导、来源人或选择原因表单。后台静默记录/原始选择备份保留，不训练模型。
- 新增18项确定性测试及报告/证据文件；未改CRM、官网布局、已有批准正文、生产任务库、数据库结构、云权限、模型配置或发布目标。原有去重、预算、人工批准及批准后的发布链路保留。

## 前后真实样本与截图

[完整报告（前后标题+理由+角度+去留）](https://github.com/xuejh9-png/yipex-growth/blob/b29b989b6dab9f2b4affca06e1ee57e033a6ddb9/docs/20261102_HOT_TOPIC_EDITORIAL_QUALITY.md)

- A：从“企业资金管理如何看待冻结能力”改为事件与部分资产处置的机制入口；仍须编辑收窄冻结/扣押及追回措辞，不能推导YiPex能力。
- B：从“企业财资重排”改为 Ensemble 银行间试行改变什么，限制参与者、层次和可用性，不推断企业全天候到账。
- C：不预设整合制造危险依赖；明确平台型读者，现有材料降为简讯。
- D：不再用Circle利润推断客户费率；缺原始财报与成本明细，降为待研究。
- 迁移：BIS仅目录资料→待研究；BTCPay披露浅且窄受众→简讯。最终为2长文/2简讯/2研究，没有凑数。负责人指出候选偏少及备选标题仍死板，P3保留，后续扩大有效素材覆盖并用新批次验证；不放宽事实门槛。
- [实际调用结构化证据](https://github.com/xuejh9-png/yipex-growth/blob/b29b989b6dab9f2b4affca06e1ee57e033a6ddb9/docs/editorial-quality-20261103/evidence.json)、[未经润色的香港隔离样稿](https://github.com/xuejh9-png/yipex-growth/blob/b29b989b6dab9f2b4affca06e1ee57e033a6ddb9/docs/editorial-quality-20261103/sample-draft.md)。47.95秒/费用估算¥0.10074783，实际状态WRITER_DONE；开头仍讲同一银行间试行，无YiPex产品段落、无客户结尾任务单。一般机制段需补来源，不能称已通过事实审核或出版验收。
- 三张真实工作台截图在报告中：本机 `YiPex 工作台.app → 内容 → AI自动推荐选题与标题 → 结合近期热点`。正式工作台读取本轮保存的真实模型输出用于展示，没有点击“用这个”或创建正式任务。备选题与非长文方向已展开，宽度1440/1024/768/390无横向溢出，pageerror=0，图片已实际查看。截图无密钥或客户资料。

## 真实测试

[验证记录（命令、输出、失败经过）](https://github.com/xuejh9-png/yipex-growth/blob/b29b989b6dab9f2b4affca06e1ee57e033a6ddb9/docs/editorial-quality-20261103/validation.md)。命令在工作台根目录执行：

```sh
/Users/c0437/.local/bin/python3 -m unittest tests.test_hot_topic_editorial tests.test_v16_topics tests.test_v07_research_topics tests.test_v2_pipeline -v
# Ran 89 tests in 18.927s / OK
/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v
# Ran 659 tests in 189.895s / FAILED (errors=1)
git diff --check
# 无输出，成功
```

唯一错误仍为 `test_uat_hardening.P0RegenerationSafetyTests.test_fresh_generation_still_works_then_second_call_refused`，`KeyError: 'registered'`。改前641项基线只有同一错误；本轮最终658成功/1错误，失败集合没有增加，不能写全绿。

初次656项全量另发生 `test_article_reliability.IsolatedArticleBuildTests.test_eleventh_and_twelfth_bilingual_articles_pass_existing_browser_qa_and_scope_preview` 点击 `[data-cap-tab="2"]` 超时。原失败日志保留；单独复验成功（73.294秒）及之后多次全量均成功，最终11篇52页/12篇54页、浏览器错误0。未修改官网、未放宽断言或跳过测试。重启App一次竞态导致截图首次连接拒绝，重新打开后实测通过，未冒充首次成功。

## 模型与成本边界

- 现有配置/API回报模型ID deepseek-flash。三次实际选题分别118.68秒/估算¥0.18801702、99.83秒/¥0.15984184、130.63秒/¥0.20855053；后轮未输入前轮答案。最终输入11994、输出22718、缓存0 token，API耗时130.573秒。
- 第二轮Circle角度仍有因果外推，经人工复核拒绝作为最终结果；第三轮收窄后降研究。程序对第三轮真实响应重放修复范围外缺口门禁，保留原答案、时间及usage，无新增模型调用，不是手改候选。
- 香港最后Planner+Writer上述费用与耗时为真实日志记录；前期冻结初稿出现绝对结论/链外记账错误，未批准，原失败保留，补查Circle官方版本固定合约作技术背景（非新消息）。前一次香港Writer网络超时未生成正文，未记为通过。
- 费用按本机费率估算，非供应商账单；超时/IncompleteRead若无usage则费用未知，不能记0，不能把成功调用合计当全部费用。
- OSL第24/25期与PhotonPay24/7历史原文可读；PhotonPay旺季链接只返回新闻壳，原文未验证。定向六新闻快照，不代表全网覆盖或每日自动研究获客效果已验证。

## 遗留与验收界限

- **已知缺陷**：既有registered测试错误；当前模型候选仍会漏语义事实错误，A冻/扣押与追回表述须收窄、B一般机制段须补来源；选题只是候选，不是批准事实。数量与备选标题自然度为负责人P3反馈。
- **未验证**：CI（NOT VERIFIED）、独立工程审查、真实手机、PhotonPay旺季原文；未对新样稿执行独立内容审核、双语/SEO/视觉/内容包批准到生产发布全链路。保留旧发布能力及相关回归通过，不等于本篇已获发布批准。
- **待确认**：负责人对正文与整体出版效果的验收；业务信任/获客/返工减少未达成验证。正面标题反馈不转成生产批准或长期业务决策。
- 风险MEDIUM / REVIEW_OPTIONAL；本轮实施者复核+确定性回归+真实样本，没有独立工程审查。不新增Agent或训练，不隐瞒失败。
- 本机工作区 `CURRENT_TASK.md` 已记录范围、完成、失败、P3及遗留；它不是代码仓库追踪文件，共享依据为本交接与已推送证据。
- 部署：NOT_DEPLOYED；线上SHA UNKNOWN。未修改正式域名/生产服务，未新增正式文章/分发。

## 回滚

如需撤销本轮编辑修改并保留上一轮0.7，普通反向提交按最新到最旧执行：

```sh
git revert b29b989b6dab9f2b4affca06e1ee57e033a6ddb9 f78165ed07d80edf4c28be4788e7ba03f1cfb407 3a14a9e2635930a867b3b436c215ea74fb90c43d 56a60523fabb7285eaece73698e4ff482127d8cc
/Users/c0437/.local/bin/python3 -m unittest discover -s tests -v
```

保留checkpoint7dbb819及其此前成果，不reset/强推。若后续有新提交需先核对冲突；代码回滚不等于生产回滚，本轮没有生产可回滚部署。截图读取的新计划保留在原有计划归档，原历史/选择数据未删除；不以回滚名义清理真实任务数据。
