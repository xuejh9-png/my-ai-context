# YiPex 0.7.2 编辑质量验收：执行交接

2026-11-06。**执行完成，待负责人编辑验收；未部署。**

- 依据：`my-ai-context` `0a658df`（v0.7.2 选题编辑质量最终需求与验收基线）。源码分支 `feat/editorial-v072`，被测工作树在本提交之上做最小增量。
- 详细报告：`yipex-growth` 仓库 `docs/20261106_V072_EDITORIAL_QUALITY_ACCEPTANCE.md`（同次提交）。本文件只留结论与接手要点。

## 一句话结论

上一轮卡在 Reviewer 解析失败的断点已修好：五批真实运行全部 `review_status=COMPLETE`。同源 A/B 旧版 1 推荐、新版 2 推荐，状态口径从 5 个内部枚举换成 6 个人读标签。**新发现一个 Writer 层缺陷：文章会用自身宏观知识补事实并附上假引用。**

## 做了什么

1. 两处提示词升到 1.3.0：Planner 把缺核心证据的方向明确留作 RESEARCH 并写 `evidence_gaps`；Reviewer 增加 `semantic_checks`/`research_gaps`/`development_basis`，并要求单 JSON 对象。
2. `deepseek.py` 的 JSON 模式从只覆盖 planner 扩到 reviewer（上一轮解析失败的传输层根因）。
3. `topic_planner.py` 增加结构校验（`_validate_review_response`）与六类展示投影（`editorial_status`）；审稿或程序复核失败时整批降级，不留残留推荐。
4. `web_ui.py` 按六类分组展示，旧枚举兼容映射保留。
5. 新增 `tests/test_editorial_acceptance.py`（12 项）与 JSON 模式覆盖用例。

## 验证

- 全量：改动前 754 项 1F+1E；改动后 764 项同两组 ID 失败，新增失败 0。
- 选题子集 119 项全过。
- 五批真实运行：`same-old` ¥0.2614 / `same-new` ¥0.3507 / `live-inspiration` ¥0.2648 / `live-hotspot` ¥0.3063 / `transfer` ¥0.2246。
- Writer 隔离演练：4150 字，¥0.1659，只跑到 `WRITER_DONE`。
- 正式库未写：`jobs` 10 条、`agent_runs` 94 条未变。

## 必须让下一手知道的三件事

1. **Writer 假引用**：文章写「美联储 2026 年 9 月上调 25 个基点至 3.75%–4%（Cointelegraph）」，证据包零命中。修复点在 Writer 提示词与出稿校验，不涉及选题系统。
2. **同源不等于同结果**：模型无 seed，A/B 各只跑一次；推荐数 1→2 不能当作新版更好的统计结论。
3. **标题仍有歧义**：新版 rank 1 标题「USDC 用得更多了，Circle 从它身上赚的准备金利息却少了 8%」含两个 8%（流通量 +8% / 利息 −8%），正文已消歧，标题没有。

## 未验证

Mac App 真实界面、CI、独立工程审查均未做。隔离 Web 实例（4186）只用于确认六类分组渲染，截图在 `tmp/editorial-baseline-20261106/ui-shot-20261106.png`。

## 回滚

`git revert <本轮提交>`；数据层删除 `tmp/editorial-baseline-20261106/` 即恢复，正式库与批准稿未动。
