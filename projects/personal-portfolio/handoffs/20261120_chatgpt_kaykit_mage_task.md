# 2026-11-20｜PORT-003 Mage 模型选型与免费下载施工交接

## Context revision pinned
本会话实际读取的上下文仓库 `xuejh9-png/my-ai-context/main` 基线：`6fdc9cc3294d25f1212b8e3ba0e4b455e6bd4fcb`。通过已连接 GitHub 读取远端，没有在本地 checkout，未执行 `git pull --ff-only`、`git status`，不能声称检查过 Astra 本地工作树。工程 `portfolio-island/rebuild/asset-first-v3` 基线 `a7eec5fef255e356e536fac4854645d191196229`。

## 用户决策和实际变更
负责人从官方 FREE 五人图中选定最左侧**紫帽法师 Mage**；要求**官方地址与具体操作步骤直接上传 GitHub**。D-PORT-012 取代旧 D-PORT-011 的 DeepSeek-chan 选型，但保留“先看真实模型 → 人工确认 → 再做导览/海水/扩岛”的停止线。

- 工程仓库 / `rebuild/asset-first-v3`：新增 [完整导入/动画/网页指南](https://github.com/xuejh9-png/portfolio-island/blob/rebuild/asset-first-v3/docs/KAYKIT_MAGE_FREE2_MODEL_WORKFLOW.md)（首次提交 `23e740ce3f171fc37349409df8c1cd6acdd420d3`），并更新现行 G2/续作/主规范/V3 README/分支 README（提交 `e6d55ad8e36f34e3ffb5eaa0d246f16fd9a1407c`）。
- 上下文仓库 / `main`：本轮更新 DECISIONS、PROJECT_CONTEXT、CURRENT_STATUS、沿用 Brief，并新增本 handoff。**均为需求与操作文档**，未修改运行时代码、模型二进制或场景。
- 官方证据（公开页面）：https://kaylousberg.itch.io/kaykit-adventurers （Free 2.0 五人、CC0、FBX/glTF）；https://kaylousberg.itch.io/kaykit-character-animations （Free 1.1、Rig_Medium/Rig_Large、CC0）；https://kaylousberg.itch.io/kaykit-adventurers/purchase （零元下载入口）。
- 免费原生 .blend 未提供，官方 SOURCE 档付费，不购买。免费 glTF/FBX 可导入 Blender 并另存工作文件。模型内嵌动作、眼睛表情和 Free 2.0 文件名仍需实测确定。

## 本轮验证与边界
**VERIFIED：** GitHub 已确认两个私有仓库具备写权限、读取了历史上下文和当前规范；官方页面清楚列出免费的五角色、下载档、格式、授权及免费动画包；工程文档更新 GitHub API 返回提交/更新成功。
**NOT VERIFIED：** 本轮没有下载 ZIP、在 Blender 导入、运行 Three.js 查看器、实播 Idle/Walk/眨眼、测试网页/手机或进行审美确认。没有 CI/模型运行测试结果，不能写 PASS。
**REVIEW_OPTIONAL：** 仅文档/任务改动，低风险，无强制独立审查。
**NOT_DEPLOYED：** 没有发布网站；线上 SHA UNKNOWN。

## 下一位执行者与回滚
Astra/Codex 先从 [CODEX_V3_START](https://github.com/xuejh9-png/portfolio-island/blob/rebuild/asset-first-v3/docs/CODEX_V3_START.md) 和 [详细指南](https://github.com/xuejh9-png/portfolio-island/blob/rebuild/asset-first-v3/docs/KAYKIT_MAGE_FREE2_MODEL_WORKFLOW.md) 读取任务，检查工作机和最新远端后按步骤执行；完成 Mage 真模型预览并等待负责人人工确认。上传任务不会自动唤起另一个执行会话。
回滚工程文档：先核对分支/未提交更改，执行 `git revert e6d55ad8e36f34e3ffb5eaa0d246f16fd9a1407c` 与 `git revert 23e740ce3f171fc37349409df8c1cd6acdd420d3` 并正常推送；上下文通过本提交的常规反向提交保留历史，不强推。Issue 改动另按 GitHub 历史恢复，不会自动随 git revert 回滚。
