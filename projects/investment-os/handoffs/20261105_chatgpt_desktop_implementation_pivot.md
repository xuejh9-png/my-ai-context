# Investment OS｜2026-11-05 负责人纠偏：不要只做审计，直接改桌面软件

**新决策 D-012**：用户明确要求改造现有 `Investment OS.app`，而不是给出一次 G1 审计 NO-GO 结论便停工。G1 结果保留：历史回测/历史估值可信度 NO-GO；2016 年起单公司研究辅助部分可用。**只能禁止不可信历史收益/alpha 宣称，不可阻断单公司软件功能研发。**

## 当前唯一主任务

- 代码仓库：https://github.com/xuejh9-png/investment-os
- Issue：https://github.com/xuejh9-png/investment-os/issues/6
- 权威任务：`CURRENT_TASK.md` 的 **T-2026-11-05-02**，覆盖先前以 G1 全期 GO 为前提才进入 UI 的错误阻塞。
- 上次本机 G1 实施：`28291179f62b589f8871c15b18858fab3f114047` + `2b3ef3e51c3db3ecfef9070b602666120b23c0d8`；验证见 `docs/G1_GO_NO_GO.md`。前次施工历史称 Python `105 passed, 2 skipped`，不等于本轮前端新改动测试。
- 本轮仓库直接进行了源码修改（新增 `mispricing.ts`、`MispricingWorkbench.tsx`、`mispricing.test.ts`，接入 `Research.tsx`），后追加新任务/修订 Issue。下一位接手**先核对最新 main HEAD**；不要用上述历史 SHA 覆盖新代码。
- **测试/发布诚实状态**：GitHub 源码直接修改 VERIFIED；新前端 `npm run typecheck/test/build` NOT_RUN；Mac App 打包 NOT_RUN；Mac 本机安装与启动 NOT_VERIFIED；正式账本本轮未访问。
- **回滚**：前端分阶段提交从 `66803ea` 到 `a2d865a`，应通过逐提交 `git revert` 撤回有问题的改动，不允许强推或重置历史；安装时先保全旧 `.app` 的回滚备份。

## 已写入的可用第一块功能

1. `frontend/src/lib/mispricing.ts`：要求市场价格、三组正 EPS 和 PE、日期、来源、反方风险，计算三个情景的 EPS×PE 与折价。空值、负 EPS、非法日期、无来源/无反方、情景顺序错误时拒绝计算。**不会自动编数或断言已发现错价**。
2. `frontend/src/components/MispricingWorkbench.tsx`：手工证据界面、草稿本地保存（与正式账本隔离）、计算状态和限制警告。
3. `frontend/src/pages/Research.tsx`：有/无现有研究卡均可打开研究计算面板，索引新增六位代码入口，ETF 不套工业企业 PE。
4. `frontend/tests/mispricing.test.ts`：数学及边界测试，但尚待真正运行。

## 接下来**直接完成软件**，不是写报告

1. 由能访问 Mac 本地的 Codex/WorkBuddy：从**最新** GitHub 同步且保留原本未提交文件，先执行前端 typecheck/test/build 并修复回归，保留测试日志。
2. **下一项研发交付**：在研究详情内显示可核实的现有 PIT 财务字段及报价日期，必须有来源/口径；优先复用 `PitStore.tradable_facts_as_of()`；有更正历史风险或归母/现金流字段缺失时显示 UNKNOWN，不自动将合并利润当归母。
3. 在本地真实 `Investment OS.app` 内验证「输入代码 → 查看公司事实/数据缺口 → 手工调整三情景 → 安全边际变化 → 反方风险 → 保存草稿」，记录深浅色和小窗口截图、API错误态、备份与回滚。
4. 按 `AGENTS.md` 对 `investment_os/api/desktop.py` 的任何变更完成独立安全审查；正式账本只读哈希，现有持仓与 TWR 不变。新增依赖、数据库迁移、重装需满足既有授权。
5. 完成后必须回填 Issue #6：代码 SHA、测试命令/真实结果、实际 App 构建/启动与安装状态、已知剩余缺口。**不能再次以 `G1=NO-GO` 为理由交付一份 HTML 报告代替软件功能**。

## 负责人能够验收的结果

是能在自己的 Mac 桌面应用中实际操作「单公司错价研究」，而不是静态页面或只含审计结论的报告。历史回测待 G1 历史版本数据补齐后再放开，当前软件中的人工模型计算只表示“在这些假设下的估值”，不表示真实价值。

## 尚未决议

- 自动财务数据覆盖范围（现在仅使用本地已核实研究数据，不能假定所有 A 股完整接通）。
- 新旧研究卡数据持久化架构（第一块草稿只存在本机 UI localStorage，不等于正式审核版本）。
- 真实 Mac .app 更新是否需要按 `AGENTS.md` 的安装门额外批准：如需，先拿到已经打包并通过烟测的候选包，标记 BLOCKED_LOCAL_INSTALL 并明确申请，不停止其余研发工作。
