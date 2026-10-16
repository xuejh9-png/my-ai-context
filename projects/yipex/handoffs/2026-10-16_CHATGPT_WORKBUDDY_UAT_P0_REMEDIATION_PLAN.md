# Handoff — 基于 WorkBuddy 09:31 Mac 施工报告的修复方案（2026-10-16）

## 来源与任务

- **当前负责人问题**：「对方给你的施工完成的报告你阅读了吗？你有解决这些问题的策略吗？」
- **已阅读全文**：`projects/yipex/handoffs/20261016T093127000000000Z_workbuddy_564afde368.md`（WorkBuddy 第二轮 Mac 验收，79 行；本文件**不替代**原始报告）。
- **证据归属**：Mac 真实测试结论（62/62 模块测试、431 项全量 4 个已知失败、Swift 编译成功等）属于 WorkBuddy 报告；ChatGPT 本次只回读 GitHub 报告与最新源码，没有重跑 Mac 测试。
- **代码检查依据**：`xuejh9-png/yipex-growth` main @ `a3f534b9f89c802ecb474249b08e0befc884d868`（2026-10-16 当前回读），其中 `service._register` 依然在检查状态合法性**之前**直接 `store.save(jobs)`，随后在已有记录上调用 `set_dist_state(...QA_DONE)`，可重现 WorkBuddy 指出的部分覆盖/非法迁移模式。请执行时以最新 SHA 重新核对，不覆盖其它 AI 在此后追加的改动。
- **约束**：D-040（无真实 Post ID 不登记已发布）、D-053（不伪造通过、按失败集合比对）、D-055（小步可回滚）、D-061（提交＋证据＋新 handoff）、D-065（GitHub-first）与 D-066（X 免费，最终人工发布）。未经允许不碰 X 官方 API、CRM 正式数据或官网生产部署。

## P0 — 重生成数据一致性（必须先于继续使用「重新生成」）

**已确认根因**：`service.py::_register` 对现存的 `READY_TO_PUBLISH` 记录先合并写入新文案，再强制 `QA_DONE`。状态机 `states.ALLOWED` 不允许 READY→QA_DONE，出现 `InvalidTransition`，但文案已覆盖、状态未变，实际破坏原有审批链。

**明确的修复目标**：

1. **先隔离候选，后提交**：对原有文章分发记录（不论 READY/SCHEDULED/NEEDS_APPROVAL/QA_FAILED）重新生成时，先在独立修订候选区形成完整结果与 QA，不修改原 jobs、历史、links 或已批准稿；处理三条变体时不可边生成边覆盖一部分。若任何候选生成、解析、QA 或磁盘写入失败，原 records 的内容 hash / 状态 / history / external_id / post_url 均保持不变。
2. **发布后不可覆写**：凡状态已 PUBLISHED、采集/评估状态或存在 `external_id/post_url` 的分发记录，禁止直接覆盖；如需新的文案，创建新的 revision/dist_id，不得抹掉原帖子关联（不重新发布旧帖）。
3. **重新审批不继承许可**：未发布旧候选可明确选择采纳新修订，但必须重新运行 QA，并经过新的人工确认；旧 READY/SCHEDULED 的批准不自动转移给新文案。沿用原状态机或新增最少明确的修订迁移，禁止跳过 `QA_DONE`/审批，也不能直接在 READY 上强行调用不合法的转换。
4. **最小安全补丁可以先做**：在重生成入口及 `_register` 保存前加前置状态/冲突检查，发现已进入发布队列/已发布立即拒绝、**零落盘**（用户得到可理解错误）；但这只是 P0 的**止损**，不是完整的「已批准候选可重新生成」体验。不要声称只捕获 InvalidTransition 就修好。
5. **测试矩阵**：已有 READY/SCHEDULED/PUBLISHED/NEEDS_APPROVAL/QA_FAILED；三候选里第二条出错；LLM 失败；QA 失败；存盘失败；并发再次点击；用户手动编辑与重新生成冲突。重点通过前后快照断言 jobs.json、links.json、approved 原文、post URL 与 history 无脏写。人工采纳时新内容必须处于待确认而不是已发布。

## P1 — 英文绝对化断言仍穿透 QA

- WorkBuddy 本机副本新生成三条仍出现 `no tool downstream can fix it`，说明 `prompt_version=0.4.1`、`temperature=0.45` **未解决问题**，原 QA 黄色状态也不代表内容可外发。
- 在 `yipex_factory/distribution/qa.py::qa_x` 增加窄而精确的硬性规则（至少包含已复现句式及明确等价表达）。尽量按非引用/非否定语境处理，避免粗暴拦掉所有 `cannot` 等正常表达；触发后报告给作者明确 excerpt 与修改建议，并使该候选 **QA 不通过**。
- 为这条真实触发句及恰当限定表达加入正反单测，至少验证 `no tool downstream can fix it` **FAIL**、合规的有限条件表述不会因含有 `tool` 被误杀。第二轮重生成时要让 QA 失败反馈进入自动修订，而不是冒出红灯仍写入待发布。
- 除确定性的硬规则，还需逐篇抽样 3 条人工审核语义忠实度、英文地道程度与独立可读性；机械规则不能替代对批准英文文章的逐段事实映射。

## P1 — 已发布 X 内容缺少真实回执

- WorkBuddy 报告显示负责人已发帖，但 `problem-01` 记录尚无 `external_id/post_url`。**不能重发、不能从截图编造 Post ID**。
- 由负责人复制真实 `https://x.com/<handle>/status/<numeric-id>`，在工作台已有 `登记已发布` 入口回填；核对实际内容与那条变体吻合，注意现场记录可能在重生成事故后被覆盖，必须先做内容版本对照与保全，再决定是否能归属于该 dist_id。
- 若无法对应同一内容版本，应保留独立 `manual_external_post` 证据，不要把被覆盖后的新草稿误认成已经发布的旧文案，也不要删除或复用旧 id。

## P2 — Mac App 子进程与 X 网页 App

- WorkBuddy 报告：强杀 App 后服务进程在 4180 端口成为孤儿；**强杀 SIGKILL 不能可靠触发清理钩子**。先验证正常 Cmd+Q 是否结束子进程；用父/子进程归属、退出等待与“孤儿/端口占用”复测降低风险，不要承诺强杀可在进程内自行清理。必要时启用明确的进程组/外部 watchdog，但不提前加复杂服务。
- Safari 网页 App：Swift 桥已编译，外链系统路由已模拟，负责人 Mac 需在原生窗口点击一次确认是否命中 Dock 的 X App。系统回退默认浏览器且预填正确，也算功能通过，不必为追求特定图标引入专有高维护跳转机制。

## 与官网及 CRM 验收的关系

- 官网在线、当前文章可访问、X 已发布帖、渠道归因与 CRM 真实落库是不同证据等级。先关闭重生成数据损坏 P0，再从三入口做受控渠道测试，不能把 `utm_source` 的代码模拟当成线上 E2E。
- 此前 ChatGPT handoff `2026-10-16_CHATGPT_WEBSITE_LIVE_AND_CHANNEL_ATTRIBUTION_AUDIT.md` 已识别：正式 CRM 有「官网留咨/X/微信公众号」选项，查询当时官网 3、X 0、公众号 0；未分配兜底只筛官网留咨。需要生产测试计划，不得直接把模拟 Lead 注入正式线索池。
- 归因到变体级（`utm_content` 是否落库）原 D-201 尚未批准，不作为本轮 P0/P1 的隐性范围扩展。

## 验收 Gate 和下一次交接

- **必须修**：P0 数据一致性通过状态/失败注入/磁盘快照的真实测试，之前不要在正式库点「重新生成」。
- **必须审核**：P1 QA 对真实绝对化句式应判阻断；英文草稿人工复核后才可外发。
- **待负责人动作**：贴真正已发帖子链接并确认是否对应已保存的旧文案版本；目视 X 网页 App 路由。
- **未做**：本文件只完成阅读、分析、任务界定与 GitHub 交接，**未声称已修改 P0/P1 代码，未运行任何 Mac 测试或生产发帖**。
- 负责落地的 WorkBuddy/Codex 应使用当前 GitHub 最新 HEAD，按风险选独立审查；执行结束添加新的 append-only handoff，记录实际源码 SHA、失败集合变化、UI 真机截图、数据无污染证据。
