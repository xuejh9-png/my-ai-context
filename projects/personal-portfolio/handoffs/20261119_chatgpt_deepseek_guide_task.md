# PORT-003｜第二步改为先检阅现成鲸鱼娘

日期：2026-11-19（北京时间）
任务：[工程 #1](https://github.com/xuejh9-png/portfolio-island/issues/1) · [总任务 #19](https://github.com/xuejh9-png/my-ai-context/issues/19)
风险：ROUTINE；独立文档复核：REVIEWED。本次只改任务、入口和上下文，没有实现模型或修改运行时代码。

## Context revision pinned

`08b1a9d869c6be8cad114e2f1d3ba55b3032bd44`（`xuejh9-png/my-ai-context/main`）。

本轮经 GitHub 连接器直接读取固定远端提交和文件，已读根 `AGENTS.md`、`SYNC_PROTOCOL.md` 及本项目 context/decisions/status。没有本地仓库 checkout，未执行 `git pull`、`git status` 或声称检查过其他执行者的工作机。每次移动分支前核对远端并用 `expected_sha`、`force:false` 更新，未改写历史。

## 负责人的决定与当前门槛

选择 `tegnike/deepseek-chan-vrm`。负责人接受长裙形象，无需本人肖像还原；**先只给他看真实 3D 模型，明确确认后再做其他事情**。

G2-A 交独立网页模型查看版，可旋转、缩放、看全身/正侧背/近脸；附来源、版本、实机截图和已知问题。此时不做带路、讲解、海水、第一段集成、扩岛或新三角色。模型查看版交付后才进入 `READY_FOR_REVIEW / WAITING_FOR_OWNER`，收到明确确认才能启动 G2-B。当前任务已发布不等于模型已经提交评审。

后续目标仍是鲸鱼娘作为 AI 导游，以第三人称介绍负责人和人机协作；海水与四站小岛目标保留在后续阶段。旧本人定妆、强制短腿、三人齐备和生成多视图门槛被 D-PORT-011 覆盖，历史证据保留。

## 仓库与实际提交

| 仓库 / 分支 | 修改前 | 已推送提交 | 范围 |
| --- | --- | --- | --- |
| portfolio-island / rebuild/asset-first-v3 | `4b612e299181c8634cb753306a39639558692e89` | [`a7eec5fef255e356e536fac4854645d191196229`](https://github.com/xuejh9-png/portfolio-island/commit/a7eec5fef255e356e536fac4854645d191196229) | 7 个文档：当前规范、主规范、续作入口、历史 CXP 标识、README |
| portfolio-island / main | `27b48d9b393937c690bc51e3aaf2fc04a8136393` | [`dcbc32b2a3aadca92a83dbb7f281f75eb440410c`](https://github.com/xuejh9-png/portfolio-island/commit/dcbc32b2a3aadca92a83dbb7f281f75eb440410c) | 2 个默认入口文档，指向当前 V3 任务 |
| my-ai-context / main | `08b1a9d869c6be8cad114e2f1d3ba55b3032bd44` | 本交接文件所在提交 | 本项目背景、D-PORT-011、状态、Brief 和本独立交接 |

现有模型、源码、旧截图与别人的证据日志没有修改。工程 #1 与总任务 #19 已更新标题/正文，保持 open，未改标签、指派或新建副本。

## 真实验证与证据

这是文档任务，未运行模型、浏览器、构建或 CI；这些均为 **NOT VERIFIED（本轮）**，不能据文档完成推断导游完成。

实际执行的检查：

1. `github.fetch` 读取三个分支、现有 Issue、开放 PR 和目录树；提交前远端 SHA 与读取基线一致，工程开放 PR 结果为空。当前 G1 文件已存在；没有复跑 G1。
2. `github.fetch_file` 在上面两个已推送源码提交上逐份回读，精确比较拟发布正文：**9/9 match=true**。当前规范明确只做 G2-A，人物确认前不做其他模块。
3. `github.fetch` 读取两个提交的变更文件集合：**V3 7 个 / main 2 个，全部等于预定文档清单**，无运行时代码或二进制资产变更。
4. `github.fetch` 回读工程 #1 与总任务 #19：**2/2 标题及正文与发布文本完全一致**，状态均为 open。GitHub 更新时间分别为 `2026-11-19T11:09:19Z`、`2026-11-19T11:09:20Z`。
5. 本地一次性文档 diff/关键词核对：只涉及任务说明和入口。独立复核指出并已修正旧相机轨迹措辞、历史水效核查归属，以及主规范中残留的“当前必须检查移动/汇报水效”两项。当前仅模型检阅，其他工作均在人工确认之后。

本上下文提交随后由发布方回读确认；不把模型、导览或设备表现标为通过。

## 资产依据与未完成事项

上游已核对版本 `3aceb037df7a8b8126efea89d3a75664d1af868d` 的 README、LICENSE、文件元数据与预览；VRM 和 Blender 文件实际存在，许可 CC BY-NC-SA 4.0。仅核实来源，没有下载大模型或在本项目实测。实际长裙造型已被负责人接受，模型网页效果仍待看。

- **未验证：** 真实资产获取/浏览器加载、材质表现、模型预览；后续动作、导览、海水和性能也未实施。
- **待确认：** 执行者交模型查看版后，负责人判断人物外观；具体公开用途届时核对模型许可。
- **已知问题：** 本轮未检查新模型二进制，不能声称无缺陷；旧角色失败资料继续保留为历史。旧“第一段没有正式文件”和“三角色/水效并行”状态已纠正。
- **发布：** `NOT_DEPLOYED`；线上 SHA `UNKNOWN`。上传任务不代表另一个执行会话已自动启动。

## 下一位执行者

从 [CODEX_V3_START.md](https://github.com/xuejh9-png/portfolio-island/blob/rebuild/asset-first-v3/docs/CODEX_V3_START.md) 接手，先核对工作机与远端。当前只完成模型查看版并交负责人确认；不要依据旧文档生成本人、做三人或并行开发海水。既有授权工具直接复用，真实缺口如实说明。

## 回滚

代码仓库任务文档可在对应分支分别执行普通反向提交并推送：

- V3：`git revert a7eec5fef255e356e536fac4854645d191196229`，然后 `git push origin rebuild/asset-first-v3`。
- main：`git revert dcbc32b2a3aadca92a83dbb7f281f75eb440410c`，然后 `git push origin main`。

以上会恢复旧任务文字，执行前须核对负责人是否确实改变决定；不重置、不强推。上下文若需改变批准决定，追加新决策 ID，不抹去 D-PORT-011；Issue 标题/正文同步调整并保留编辑历史。没有线上部署需要回滚。
