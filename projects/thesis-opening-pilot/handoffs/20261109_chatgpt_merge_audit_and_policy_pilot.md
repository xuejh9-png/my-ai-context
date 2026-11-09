# 2026-11-09｜X5 数据审计与预实验合并主线交接

## 请求与范围
- 负责人明确指令：“把这些都并入主线”。
- 私有仓库 `xuejh9-png/my-ai-context`，目标 `main`；仅合并 `projects/thesis-opening-pilot/` 范围的既有 PR。
- 开工时以 GitHub PR #12 的 base SHA `39ff70f8204c6d0c3075b306cbe7fd9aef539736` 作为审计起点参照；未通过本地 clone 执行 `git pull` / `git status`。所有操作均通过 GitHub 远程 API 完成。

## 实际合并（VERIFIED）
1. 核验 PR #12、#13 head SHA，检查文件清单全部位于论文目录，两个 PR `mergeable=true`；两个提交的 GitHub combined status 列表均为空，不能称 CI 通过。
2. 将 PR #12 从 Draft 标记为 Ready，按预期 head `fe1e21283681dcf66dadbeded589a6610f7623be` 使用普通 merge commit 合入 `main`。GitHub 返回 `merged=true`，合并提交 `a38963d3b1188a4ac8ac494a9583a65824eb900f`。
3. 将 PR #13 的 base 从 `codex/x5-data-audit` 调整为 `main`，重新检查得到 `mergeable=true` / API `mergeable_state=clean`、差异仍限论文目录；从 Draft 标记为 Ready。按预期 head `41b5a448ef396858a1ebcd76811b16fb8590c176` 使用普通 merge commit 合入 `main`。GitHub 返回 `merged=true`，合并提交 `4394e35dacb1756a0df91b784609d9f3e2159ffc`。
4. 合并后重查两 PR：均为 `closed`、`merged=true`；GitHub `refs/heads/main` 为 `4394e35dacb1756a0df91b784609d9f3e2159ffc`（写入状态更新前）。
5. 从 `main` 实际读回：`RESEARCH_SCOPE_LOCK.md`、`x5/预实验结果报告.md`、`x5/scripts/run_policy_pilot.py`、`x5/DATA_AUDIT.md`、`CURRENT_STATUS.md`、`README.md`。
6. 发现 `CURRENT_STATUS.md` 仍写着 PR #12 未合并；已最小更新以反映合并完成，更新提交 `97d29a9a3d3d523c64962f0ba12174505a9a1f0a`。不修改研究决策或实验结果。

## 测试、证据和边界
- 此次**只执行 GitHub 变更范围、合并状态、文件存在性与内容读取核验**，没有在本轮重新运行真实数据模型、单元测试、CI，也没有下载原始数据；这些标为 `NOT VERIFIED IN THIS MERGE SESSION`。
- 历史实测与验证证据保留在 `x5/pilot_results_20261029/`，其报告记录被测源码 `c03dd0fa8646c5376b7c42ceee4050ea59640681`；不把历史报告冒充本次重新执行。
- 原始随机化实施协议、短信时点/结果窗口仍未完全核实，因果解释继续使用明示工作假设。导师审核与正式开题未完成。
- 未修改 YiPex、Investment OS 或其他项目；不上传原始个体记录。

## 回滚与后续
- 若需撤销，先审查合并后新增的状态更新与本 handoff，按时间逆序用普通 `git revert` 撤销文档提交；再依次用 `git revert -m 1 <PR13-merge-SHA>` 和 `git revert -m 1 <PR12-merge-SHA>` 撤销对应合并，处理和验证冲突，**不可强推/改写历史**。
- 下一阶段推进文献综述、识别假设论证和正式开题报告；此合并不代表导师批准或真实营销收益。
