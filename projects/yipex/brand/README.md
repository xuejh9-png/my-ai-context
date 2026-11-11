# YiPex 品牌视觉资产库

**资产共享包版本：V1.1（2026-11-03）；新增 2026-11-10《YiPex VI Brand Guidelines V1.0》52 页规范增补**  
**适用对象：** YiPex 设计、运营、内容、商务及相关协作人员。

这是一套以 [YiPex 官方网站](https://yipex.tech/zh/) 为基础整理的视觉规范与素材目录，帮助团队在不同渠道保持统一的品牌表达。

## 资料目录

| 文件 | 用途 |
| --- | --- |
| [品牌视觉规范](YIPEX_BRAND_GUIDELINES_V1.0.md) | 官方标志、色彩、字体、排版、视觉元素和应用原则 |
| [2026-11-10 官网工程版 VI](https://github.com/xuejh9-png/yipex-website/blob/main/docs/brand/YiPex_VI_Brand_Guidelines_V1.0.md) | 最新 52 页手册的标志、色彩、字体与视觉应用要点 |
| [官网视觉资产索引](YIPEX_VISUAL_ASSET_INDEX_V1.0.md) | 标志、截图、摄影、图示与网页组件的来源路径 |
| [素材制作与复用指引](YIPEX_AI_VISUAL_REUSE_V1.0.md) | 内容、设计及 AI 协作时的选材、适配和验收 |
| [机器可读资产目录](YIPEX_WEBSITE_ASSETS_V1.0.json) | 61 条去重的官网资产路径，便于检索或程序读取 |

**面向同事的分享版：**《YiPex 品牌视觉资产手册 V1.1》（PDF）、《YiPex 品牌视觉资产使用规范 V1.1》（Word）、《YiPex 品牌视觉资产共享包 V1.1》（ZIP）。正式视觉手册与素材包通过团队共享文件渠道分发，GitHub 此目录保留可持续维护的文本规范与资产索引。

## 品牌视觉来源

- 中文官网：https://yipex.tech/zh/
- 英文官网：https://yipex.tech/
- 官网源码：[xuejh9-png/yipex-website](https://github.com/xuejh9-png/yipex-website)
- 本轮引用的官网源码 SHA：`d9876867befee5ebe91fe75eca2c8960749fb023`（2026-11-03 提取时的参考版本）。
- 官方字标原件：`public/assets/logo.svg`；白色版本：`public/assets/logo-white.svg`；Y 图标：`public/assets/favicon.svg`。

字体、配色、版式和图形语法均以官网已实现的样式为准。对外新增素材使用前，应检查当期业务内容、素材许可及数据隐私。

## 版本说明

V1.1 修订聚焦**对同事可读的专业表述**与**字体一致性**：目录、PDF 和 Word 以正常品牌规范语言呈现；字体记录依据网站实际 CSS 字体回退顺序。中文官网在 Mac 上通常使用 PingFang SC 显示，本次分享手册采用真实中文官网截图展示字体效果。PDF 生成环境的中文说明文字可能采用替代字体；字体截图代表原网页渲染。

此前独立方案式 VI v0.3 已按负责人要求从主分支删除，决策关系见 [D-076](../DECISIONS.md)。当前文档记录现有网站资产；未修改或发布官网。跨平台字体、印刷和新渠道最终素材需要在各自使用环境中验收。


## 2026-11-10 来源更新

负责人提供新的《YiPex VI Brand Guidelines V1.0》（2026.11，52 页）。本目录的[品牌视觉规范](YIPEX_BRAND_GUIDELINES_V1.0.md#09-视觉识别系统-v10-52-页补充--2026-11-10)已补充新手册的 Logo 安全空间、最小尺寸、色彩与视觉应用规则；[官网仓库工程版](https://github.com/xuejh9-png/yipex-website/blob/main/docs/brand/YiPex_VI_Brand_Guidelines_V1.0.md)也已同步。**本次 GitHub 上传的是规范 Markdown，原版 52 页 PDF 尚未上传**，留作后续二进制归档。此处不将 2026-11-03 的共享包 V1.1 与 2026-11-10 的视觉识别手册 V1.0 合并成同一版本。


## 2026-11-11 · X 深色头像与背景图（负责人批准）

本次负责人提供并明确认可两个 X 渠道资产，作为已有 VI 的**深色应用示例**，不修改主 Logo 母版和现有 52 页 VI 版本：

- **X 深色背景 / Banner**：`YiPex_X_Banner_Dark_2048x682.png`（2048×682），深色流线+光点+右侧英文定位；SHA-256 `60213da6e41e1df5b42512e5bed39d15b30ad969099770ff18a63aff60a3e7c2`。
- **X 深色头像 / Avatar**：`YiPex_X_Avatar_Dark_1254x1254.png`（1254×1254），荧绿 Y + 暗绿背景；SHA-256 `237fb324ebd9912056a0edb1c923191dc4dc051a2b06c6d3f9f571477a80d779`。

[官网仓库的 VI 应用登记与使用规则](https://github.com/xuejh9-png/yipex-website/blob/main/docs/brand/YiPex_X_Dark_Social_Assets_20261111.md) 已更新。

**同步状态**：文档已同步至 GitHub；原始 PNG 由本次会话生成的无损原样素材 ZIP 交付，**尚未实际提交至 GitHub**，禁止把文档登记误认为二进制已入库。待可访问素材 ZIP 的执行者将原始 PNG 写入 `yipex-website/docs/brand/assets/social/x/` 后，必须核验 SHA-256 并回填二进制入库状态。
