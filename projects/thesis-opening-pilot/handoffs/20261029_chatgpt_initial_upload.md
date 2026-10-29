# 2026-10-29｜论文开题预实验首次私有入库

- **状态**：VERIFIED（上传、私有权限、核心文件读取一致）；真实 Hillstrom 微观数据研究为 BLOCKED。
- **Context revision pinned**：`c09db8aba556be026b60a8f739f4ed8dc29f1ce7`（入库前读取到的 `my-ai-context/main` HEAD；本次没有可用的本地 checkout，因此未执行 `git pull --ff-only`）。
- **写入范围**：只新增 `projects/thesis-opening-pilot/` 内文件，未触碰已有其他项目代码或历史。
- **源代码版本**：`pilot/hillstrom_pilot.py` 首次上传提交 `4c312b3fde3310f0bb7c1a07970d765bd6534cf5`，GitHub 内容 blob SHA `2428d0bad64fd6bb0615dc5b0453eaa8c0b3c82a`。
- **文件核验**：从 GitHub 重新读回并与交接文件进行内容逐字比较：`pilot/hillstrom_pilot.py`、`pilot/README_预实验方案.md`、`pilot/feasibility_audit.json` 均一致。GitHub `get_repo` 返回 `visibility: private`。
- **代码测试源**：本次执行的本地源文件 SHA-256 为 `32e1ec5f46f887903eb7a40e37039ea315f44f1495cdcb5eee4afd789aaa49f7`。它是首次上传脚本的原始内容；对 GitHub 远端内容已完成逐字核验。
- **真实测试命令**：
  - `python -m py_compile /mnt/data/thesis_pilot/hillstrom_pilot.py`：成功。
  - `python /mnt/data/thesis_pilot/hillstrom_pilot.py --help`：退出正常，显示 `--csv`、`--download`、`--out` 参数。
  - `python /tmp/test_thesis_pilot.py`：用固定种子模拟生成 64,000 条具有相同字段结构的**合成数据**，调用完整预实验脚本，`exit_code 0`，输出 `average_effects.csv`、`paired_policy_contrasts.csv`、`policy_values.csv`、`randomization_balance.csv`、`subgroup_effects.csv`、`summary.json`；训练/测试 32,000/32,000。合成数据/测试生成器仅用于本次会话的临时执行环境，未提交到 GitHub。
- **审查**：按 ROUTINE 资料同步处理，未做独立代码审查；无 CI，真实数据端到端运行标注 NOT VERIFIED。
- **风险**：真实 Hillstrom CSV 未完整获得；购买样本量低，样本外策略比较可能功效不足；研究创新性仍需系统综述；已算置信区间仅来自交接汇总数字。
- **下一步**：获得真实 CSV，审计随机化及字段，输出 ATE、异质性、离线策略配对差值置信区间，再做论文开题可行性判断。
- **回滚方式**：用普通反向提交（`git revert <commit>`）逐个撤回本次新增提交，不使用 `git push --force`、不改写共享历史。
