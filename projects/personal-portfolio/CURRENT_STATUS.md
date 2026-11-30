# 个人履历小岛 · 当前状态

2026-11-30，负责人固定**潮汐观测岛 v2.8**。[D-PORT-020](DECISIONS.md)

- **发布** GitHub Latest 为 `v2.8`。离线网页、Blender 工程和校验清单可在同一处下载。[GitHub 最新发布](https://github.com/xuejh9-png/portfolio-island/releases/latest) · [v2.8 固定发布页](https://github.com/xuejh9-png/portfolio-island/releases/tag/v2.8)
- **接手** v2.8 标签与发布时的 `main` 均指向 `9d76f7205b04ccf1ccac53d6b94e5597f9391ddc`。源码中归档了三个独立项目页和打包输入。[构建与读点说明](https://github.com/xuejh9-png/portfolio-island/blob/v2.8/tide-observatory/work/tide_model/STAGE.md)
- **本版体验** 石书打开校园经历，航图石台打开高考志愿智能体，青铜鲸像打开英国站电商创业手记，望远镜展示 公司项目。第三站可放大具名领星截图，展开英国站商品对照和五个经营环节。
- **离线验证** 桌面 Chrome 和模拟触屏从栈桥走到鲸像，核对单品销售额和结算毛利润，操作截图、商品对照，再返回原地。重新进入保留已展开的内容。网页 SHA-256 为 `20b66153bedb42543f778338b04904650a0ef8617b802a0eb7890c30d9384147`。[定版交接](handoffs/20261130_codex_tide_island_v2_8.md)

## 历史状态记录

v2.7 于 2026-11-30 定版，收录校园经历和高考志愿智能体的交互页。[v2.7 历史发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v2.7)

v2.5 精修版于 2026-11-27 定版，包含 Miti 的分步操作指引和场景漫游。[v2.5 精修版历史发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v2.5-refined)

<details>
<summary>查看 2026-11-19 至 11-20 的阶段状态</summary>

> **2026-11-20 最新：D-PORT-017 / PORT-005 / Resume V1.6**：经 GitHub Release 核对，**Resume V1.5 已实际正式发布**（`resume-v1.5`，`bac24862becb70f38a7ac22c4ddf3d38b8b7d0ff`），包含 Blender 可编辑工程、离线网页、视频与验证数据。负责人看到 V1.5 实机后，明确批准下一版 **V1.6 环境美术精修**：山体有棱角/断层/岩石体积，路面陶土红/赭红＋少量砂砾边缘，山顶局部低矮弧形石栏，并改进植被、首屏构图。已在工程仓库分支 `work/resume-v1.6-environment-art` 上传 [完整规范](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.6-environment-art/docs/RESUME_V1_6_ENVIRONMENT_ART_BRIEF.md)、[Codex 指令](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.6-environment-art/docs/CODEX_RESUME_V1_6_START.md)、[Issue #3](https://github.com/xuejh9-png/portfolio-island/issues/3)。**仅 V1.6 任务已上传，代码尚未实施、视觉尚未验收、未发布 V1.6。** 下方 V1.5 R1/R2 的“未施工”表述是此前时间点的历史状态，不代表已发布 V1.5 当前状态。以本段为准。

---

> **2026-11-20 最新 R2 / D-PORT-016：** 负责人查看了单独资产预览，只认可「岩石 A／风蚀原岩」的材质与轮廓；松树 A/B、奶油式石阶、玩具站台退回。作品集是自然海岸岛，**不使用松树/针叶林**，改为风吹阔叶海岸树、低矮灌木、草、风化岩石，不能因为岛屿自动变椰岛。可立即开始独立免费素材审计与 Blender 同光照资产评审，**不可跳过 Gate A 地形及 Gate B 风格的双重人工批准就整岛拼装**。最新 [R2 资产清单与 Codex 执行标准](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.5-asset-first-visual-mobility/docs/RESUME_V1_5_COASTAL_ASSETS_R2.md)、[已更新工程 Issue #2](https://github.com/xuejh9-png/portfolio-island/issues/2)。只更新任务/规范，尚未在本会话实际下载或完成模型改造。下方 R1 / v1.4 内容仅作无冲突的历史参考。

> **2026-11-20 最新 PORT-004 / D-PORT-015：Resume v1.5 任务方案已改为整座裸山+道路先行→独立素材风格统一→同一全岛布景。** 已更新 [工程 Issue #2](https://github.com/xuejh9-png/portfolio-island/issues/2)、[唯一 Codex 启动指令](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.5-asset-first-visual-mobility/docs/CODEX_RESUME_V1_5_START.md) 和 [R1 完整规范](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.5-asset-first-visual-mobility/docs/RESUME_V1_5_TERRAIN_FIRST_R1.md)。**当前仅文档/Issue 已修改，Gate A 裸岛尚未执行，未进行 Blender/浏览器实机新验收，更未发布 v1.5。** 本文件以下 v1.4 内容保留作为旧阶段历史，并非当前施工入口。

---

# 个人履历小岛 · 当前状态

**2026-11-20 · PORT-003 · 最新 D-PORT-014：基于已发布 Resume v1.3，建零按钮、可自由探索的 v1.4 完整小岛。**

| 模块 | 当前状态（证据与待办分开） |
|---|---|
| 已发布产品 | **GITHUB VERIFIED**：`resume-v1.3` 及工程 `release/resume-v1.3` 分支存在；SHA `fd03c402cb81d4bf5dd6ade3ecd979dc2ceda7a1`。发布包含离线网页、Blender、视频/预览、资产说明。 |
| 用户美术反馈 | **APPROVED_DIRECTION**：现有岸线小岛效果可以，紫帽法师站着效果可以；允许扩建整岛，但自由行走效果尚未验收。 |
| 控制缺陷 | **SOURCE VERIFIED**：v1.3 中 W/S 只是 `scrub(progress±.035)`，A/D 未实现；角色位置由导览曲线覆盖。需要真正的可持续按键位移 + 转向 + Walk/Idle + 地形碰撞 + 镜头跟随。 |
| 简化 UI | **LATEST DECISION**：取消自动「登岛漫游」、底部切换摄影机的六按钮栏、可见「署名」入口及多余复位/标题控件。打开页面就可走，首次短暂提示，移动端低存在感摇杆。近站内容自动浮现、无需点击。 |
| 全岛开发 | **SPEC_READY / NOT_IMPLEMENTED**：完整可走路径为栈桥 → 经历 01 → 02 → 03 → 04 临海平台 → 山顶红邮筒；先 P0 可控角色，后 P1 场景骨架/美术，最后 P2 性能及交付。 |
| 权利与合规 | 可见署名 UI 可删除；KayKit/Poly Haven 来源仍须留在仓库；Ultra-Water MIT notice 仍随实际分发的代码/交付物保留。 |
| v1.4 状态 | **NOT IMPLEMENTED / NOT TESTED / NOT RELEASED**：本次只提交任务、分支、上下文决策；无已测试的新版自由漫游作品。**v1.3 不覆盖。** |

## 工程入口

- [v1.4 最新施工指令](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.4-full-island-controls/docs/RESUME_V1_4_EXECUTION_BRIEF.md) · [工程施工 Issue #1](https://github.com/xuejh9-png/portfolio-island/issues/1)
- [PORT-003 总任务 #19](https://github.com/xuejh9-png/my-ai-context/issues/19) · [当前决策 D-PORT-014](DECISIONS.md)
- 已发布 [Resume 1.3](https://github.com/xuejh9-png/portfolio-island/releases/tag/resume-v1.3) · 源码工作基线 `release/resume-v1.3` · v1.4 工作分支 `work/resume-v1.4-full-island-controls`

> 历史 G2-A / G2-B「先人物、后海水、再导览」任务已经被 1.3 发布和 D-PORT-013/014 替代，不再作为最新工作指导。

</details>
