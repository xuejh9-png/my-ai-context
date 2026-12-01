# 个人 3D 交互作品集

这个项目用一座可自由漫游的海岛展示负责人的工作经历及作品。访客控制紫帽小法师 Miti 从栈桥出发，走到各处地标阅读经历。

继续工作时，先打开 [GitHub 最新正式发布](https://github.com/xuejh9-png/portfolio-island/releases/latest) 核对当前标签和可下载文件，再读 [当前状态](CURRENT_STATUS.md) 与 [负责人决策](DECISIONS.md)。源码和构建说明在 [工程仓库](https://github.com/xuejh9-png/portfolio-island)，按已核实的发布标签检出。

2026-12-01 固定潮汐观测岛 v3.0。面试官可漫游或从右上角直达校园、志愿、英国创业、公司项目 与联系五站，最后可翻阅双页简历。[在线访问](https://xuejh-tide-island.kevin-haooo.chatgpt.site) · [v3.0 正式发布](https://github.com/xuejh9-png/portfolio-island/releases/tag/v3.0) · [源码说明](https://github.com/xuejh9-png/portfolio-island/blob/v3.0/tide-observatory/work/tide_model/STAGE.md)

## 历史实施方向

<details>
<summary>查看 2026-11-20 的实施说明与约束</summary>

> **最新实际项目任务（2026-11-20，D-PORT-015 / PORT-004）：** 已纠正 Resume v1.5 的原 Gate A 局部精修方案，**先制作整岛裸山和完整路网供负责人验收，再独立挑选/微调树/石/台阶/站点，先统一画风后拼装到同一座岛**。概念图仅作风格与空间关系参考，不逐像素复制；原视觉缺陷与 Mage 漫游过慢仍为 P0。最新完整文档 [R1](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.5-asset-first-visual-mobility/docs/RESUME_V1_5_TERRAIN_FIRST_R1.md)、[Codex 启动](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.5-asset-first-visual-mobility/docs/CODEX_RESUME_V1_5_START.md)、[PORT-004 Issue #2](https://github.com/xuejh9-png/portfolio-island/issues/2)。v1.4 以下说明为历史基线，执行优先级以 D-PORT-015 和 R1 为准。**仅任务文档已上传，工程未开工、未验收、未上线。**

---

# 个人 3D 交互作品集｜项目背景与最新实施方向

**当前版本计划：Resume v1.4（PORT-003 / D-PORT-014），极简自主探索的完整 3D 小岛。** v1.3 已发布，已被负责人认可为美术基线；独立新增 v1.4 工作分支，不覆盖 v1.3。

## 当前唯一施工入口

[**v1.4 完整要求**](https://github.com/xuejh9-png/portfolio-island/blob/work/resume-v1.4-full-island-controls/docs/RESUME_V1_4_EXECUTION_BRIEF.md) · [**工程 Issue #1**](https://github.com/xuejh9-png/portfolio-island/issues/1) · [总任务 #19](https://github.com/xuejh9-png/my-ai-context/issues/19) · [当前状态](CURRENT_STATUS.md) · [D-PORT-014](DECISIONS.md)

- 仓库：`xuejh9-png/portfolio-island`。**冻结基线：`release/resume-v1.3` @ `fd03c402cb81d4bf5dd6ade3ecd979dc2ceda7a1`；v1.4 施工分支：`work/resume-v1.4-full-island-controls`。**
- 旧 `rebuild/asset-first-v3`、旧 `PORT-003-V2.0/BRIEF.md`、Mage 下载检阅指南均为历史阶段，不可取代本文件指向的最新 v1.4 施工规范。

## 产品目标及最新产品设计

这是面向增长策略 / AI 产品等岗位的互动作品集网站，访问者直接在浏览器内控制紫帽小法师（KayKit Mage）漫游山海小岛，从码头逐步看到真实工作经历与作品；未来可用第三人称讲述负责人对 AI 协作、判断与验证的思考，**但当前不做强制 AI 导游或自动讲解。**

**零按钮体验**：打开网页后小法师在码头待机，用户无需先点击任何 UI 就可以持续按 W/A/S/D 自由移动。镜头跟随角色，鼠标拖拽环视、滚轮缩放；首次仅短暂浮现按键说明、随后淡出；手机提供尽量不遮画面的简洁摇杆。完全取消「登岛漫游」自动导览、进度条、底部 6 个摄影位按钮、可见「署名」入口、多余常驻复位和大标题。经过经历节点时，信息靠近自动显现、离开收起，核心信息无需点击。

**整岛空间**：保留 v1.3 已确认的高质量海岸、木栈桥、经历 01、海浪、KayKit Mage 及基本美术语言，扩成「木栈桥 → 经历 01 → 经历 02 → 经历 03 → 经历 04 临海平台 → 山顶红邮筒『欢迎联系我』」的连续可走完整小岛。保留山体高差、路线逻辑、滨海景观，避免塑料感或电影写实；不得只是整体 scale 放大。缺少的实习/岗位/成果/邮箱等内容只显示待确认占位，不编造。

**两个工程阶段**：P0 先真正修好连续 WASD、人物朝向及 Idle/Walk、斜坡和石阶脚底接触、碰撞和跟随镜头，同时清理冗余 UI；验证移动端。P1 再扩全岛骨架和可行走路线、节点/海水材质；P2 做性能与离线/网页交付。不能先删掉 v1.3 的可用按钮，却仍没有可运行的自由移动。

## 证据与权利约束

- v1.3 源码中 W/S 只调 `scrub(progress ± .035)`，A/D 无实现；`mage-guide.js` 使用固定 `CatmullRomCurve3` 路线，不是自由玩家控制。保留现有 Mage 的真实 Idle/Walk 动画和已校验视觉素材。
- KayKit Adventurers Free 2.0 的紫帽法师为 CC0，免费 glTF/FBX 可在 Blender 导入并保存工作 `.blend`；原始来源/版本/哈希和已有资产清单继续追溯。Poly Haven 原始素材来源继续记录。
- **「删署名」仅指移除页面上可见的 `<details id=credits>`**。用于海浪的 Humpalumps/Ultra-Water 使用 MIT 许可，须在实际分发源码或包内保留其版权和许可文本，不能以 UI 简化为理由删除。
- D-PORT-012 的「先看 Mage 模型、禁止其他工作」暂停门槛被 v1.3 实际发布及 D-PORT-013/014 所取代；历史记录保留在 [DECISIONS](DECISIONS.md)。不要回到 DeepSeek-chan 鲸鱼娘、自己重建三人或旧的模仿手工建模方案。
- **当前 GitHub 已发布 v1.3，v1.4 仅完成规范、分支和 Issue，尚未有新代码或实测成果**；执行人需提交浏览器实机视频/测试及负责人验收，不可自行称完成或公开上线。

</details>
