# YiPex 0.7.2 新闻启发式选题 · 云端修改与 Codex 同源回归交接
**2026-11-06 · 负责人本轮明确授权 GitHub 云端修改；业务回归待 Codex 本地执行。**

- Context revision pinned（开工参考）：`6ffde8ac93757963ed8e7ea601fef1185e1843e5`（`my-ai-context/main`，读取时）。
- 代码仓库：`xuejh9-png/yipex-growth`；**基线分支：`feat/editorial-v072`，不是 main**。
- 原始基线代码/报告：`18379c5458f908a8b64fd4b6f89429566c84e999`；原始 `plan_5cb65e4d68db4bf2ac616f1f8b83f756`。报告内原始计划 SHA-256 `044d487996a95f4db891dba2e1f2136809004988b5a36d25fe5e949bcc19108f`。
- 本轮最新云端代码 SHA：`0b94caea1f5e9bc811be40a82c39aa6994d60a3b`。
- **唯一完整执行说明**：[增长仓库云端交接](https://github.com/xuejh9-png/yipex-growth/blob/0b94caea1f5e9bc811be40a82c39aa6994d60a3b/docs/20261106_V072_NEWS_LED_EDITORIAL_UPDATE.md)。
- 改动：`prompts/topic_planner.md` v1.2.0、`prompts/topic_reviewer.md` v1.2.0、`yipex_factory/topic_planner.py`（事件别名合并导致的单事件误分类纠正；不让旧初审原因污染最终核实失败提示）、`tests/test_industry_stories.py`（新增正反例测试）、一份同源回归交接文档。
- 业务目标：允许从真实新闻生发行业疑问/弱相关但明确的商业分析、疑问标题与合理推论；避免过度保守和常识性废话。**不降低伪造事实、错误因果、误用数字、试点商用混淆等核验底线。**
- 无外部服务、依赖、版本升级、App 安装、CRM/官网/生产数据或发布修改。
- **实测状态**：GitHub 重新读取分支 HEAD 与 6 个文件，存在性和关键文本检查通过；**未在 Mac 执行单测/真实模型/浏览器/生产回归**。不得写成通过。
- **Codex 下一步**：先检查本机未提交改动，fetch `origin/feat/editorial-v072`；从固定的 `.factory/topics/plans/plan_5cb65e4d68db4bf2ac616f1f8b83f756.json` 及备份校验 SHA；先确定性重放同一批的门禁和审稿结果，再有条件使用完全相同新闻 extract 快照以新 Planner/Reviewer 进行有成本记录的模型编辑对照；不重新抓取、不冒充确定性模型对照；运行 `python3 -m unittest tests.test_industry_stories tests.test_stablecoin_events tests.test_hot_topic_editorial tests.test_story_editorial -v` 并与原失败ID集合比较。
- **必须人工编辑验收**：Circle 的疑问标题、三星新闻引出稳定币主流化、币安真实事件误杀复原；保留正常淘汰。推荐数增加不是成功指标，最终由负责人选。
- **未验证**：本地文件指纹、原始 source 快照的完整可复原性、Python 测试/真实模型用量、UI、新版标题质量。**待确认**：哪些编辑方向获负责人认可。**已知问题**：历史唯一推荐的编辑质量不足；Quote mismatch 是否能由新Reviewer纠正未实测。
- **回滚**：审阅提交链后常规 `git revert` 本轮相关提交，保留历史，不 reset/force push，不动原始快照；不涉及生产部署回滚。
