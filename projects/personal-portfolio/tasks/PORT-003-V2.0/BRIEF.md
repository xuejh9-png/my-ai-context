# PORT-003｜第二步：先看现成 DeepSeek 鲸鱼娘真实 3D

2026-11-19 · 批准决策：[D-PORT-011](../../DECISIONS.md)
沿用原任务编号与目录，V2.0 路径为历史沿用，当前执行 V3 G2-A。

**现在只给负责人交选定鲸鱼娘的真实 3D 查看版。负责人确认人物后，再做带路、讲解、海水和场景集成。**

## 当前交付

直接复用 [tegnike/deepseek-chan-vrm](https://github.com/tegnike/deepseek-chan-vrm) 的 VRM 和可编辑源，在独立网页中显示真实模型，支持旋转、拉近、正侧背/45°、全身与近脸检查。附可打开入口、实机截图、来源/许可、实际版本、运行方式与已知问题。

**长裙鲸鱼娘完全可以，负责人不要求按照本人形象。** 不重做本人角色或小龙娘，不强制短腿比例、三人齐备、多视图或生成服务。只修正展示必要的导入/材质问题；完整行走、讲解和复杂物理不作为当前门槛。

交付后标记 `READY_FOR_REVIEW / WAITING_FOR_OWNER`，**等待负责人明确确认**。提出人物问题时先修查看版再展示；没有反馈、模型加载成功或构建通过均不能替代确认。当前不转去并行做其他模块。

## 确认后才启动的后续任务

G2-B：让鲸鱼娘担任 AI 导游，以第三人称介绍负责人及人机协作，完成最小动作、带路、到站讲解、阅读返回，同时继续已定海水任务并集成已认可“码头 → 经历 01”。按“问题 → 人的判断 → AI 协助 → 验证与结果”组织真实内容，缺资料则占位；首版文案/字幕即可，不默认增加实时问答或语音。

G2-B 第一段体验再获确认后才进入 G3 扩岛、四站真实内容与山顶红邮筒。现有 G1 和历史资料保留，当前不重建海岸。

## 执行依据与边界

- 仓库：`xuejh9-png/portfolio-island`；分支：`rebuild/asset-first-v3`；目录：`asset-first-v3/`。
- **[完整执行规范](https://github.com/xuejh9-png/portfolio-island/blob/rebuild/asset-first-v3/docs/NEXT_STAGE_CHARACTERS_WATER.md)** · [续作指令](https://github.com/xuejh9-png/portfolio-island/blob/rebuild/asset-first-v3/docs/CODEX_V3_START.md)。
- [施工 #1](https://github.com/xuejh9-png/portfolio-island/issues/1)；[PORT-003 总任务 #19](https://github.com/xuejh9-png/my-ai-context/issues/19)。

上游 CC BY-NC-SA 4.0，保留署名、来源、许可和修改说明，按具体用途核对公开使用条件；粉丝形象不代表 DeepSeek 官方或已接 API。当前仅发布任务，模型待获取与检阅，其他会话未自动启动，网站未由本次公开部署。旧两张概念图、暂停、三人重建及角色水效并行顺序均已被 D-PORT-011 覆盖，历史从 Git 可追溯。
