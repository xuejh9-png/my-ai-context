# YiPex 品牌视觉资产：官网提取版（2026-11-03）

> **当前入口：现有官网视觉的整理与复用，不是新品牌设计，也不是官网改版。**
> 状态：**DOCUMENTED / CODE-SOURCED**。规则已由官网生产源码提取；跨渠道应用、浏览器视觉 QA 与正式品牌手册 PDF 尚未验收。

## 立即使用

1. [品牌视觉使用规范 V1.0](YIPEX_BRAND_GUIDELINES_V1.0.md)：整理官网已有配色、字形、版式、视觉母题及应用边界。
2. [视觉资产索引 V1.0](YIPEX_VISUAL_ASSET_INDEX_V1.0.md)：资产位置、来源、使用范围和复用方式；真实文件仍保存在官网仓库。
3. [AI 视觉复用规则 V1.0](YIPEX_AI_VISUAL_REUSE_V1.0.md)：其他 AI / 设计师如何直接复用原始资产，避免重新发明品牌视觉。
4. [机器可读官网资产清单 V1.0](YIPEX_WEBSITE_ASSETS_V1.0.json)：合并 2026-10-23 官网审计清单与版本化路径，61 条去重资产记录，含官方仓库原路径与历史指纹；不是素材副本或最新部署快照。

## 唯一正向视觉源

- 正式线上英文站：https://yipex.tech/
- 正式线上中文站：https://yipex.tech/zh/
- 官网源码：https://github.com/xuejh9-png/yipex-website （main）
- 本次审计使用的官网源码参考 SHA：**d9876867befee5ebe91fe75eca2c8960749fb023**。之后用前应核对最新 main；线上部署版本不凭 Git HEAD 推定。
- 官网主入口：src/components/home-v73.mjs；基础样式：src/styles/site.css、src/styles/home-v65.css、src/styles/capability-explorer.css、src/styles/v73.css；Logo：public/assets/logo.svg。

**明确排除**：YiPex Deck、内容工作台外观、外部竞品设计、AI 生成的替代 Logo/抽象资产；不得将历史配色展示图当成现有官网事实。

## 本次与旧文件的关系

- 以前的 **YIPEX_VI_DIRECTION_V0.3_20261103.md** 属于另起方案式的工作文件，已按负责人当前指令撤销并删除；Git 历史仍可追踪。
- D-075 为历史决策证据，现按新决策 D-076 作废其独立方向/默认字体/后续 v0.4 重新设计路线；保留原文，不再作为当前设计规范。
- 未发现已发布的 VI v0.4 独立文件。不要将 v0.3 的「先设计视觉方向板」作为下一步。

## 本轮不做

不重绘 Logo、不重新定色板、不制造新 3D 设计、不复制二进制素材到 Context Hub、不改官网代码、不部署、不创建新的自动化 Skill、不在文档中重述未经确认的支付/合规事实。

**验收口径**：本次可验收“资料已整理、链接可回读、来源可追踪”；不能声称已经通过所有浏览器、印刷、无障碍、跨平台的生产设计验收。