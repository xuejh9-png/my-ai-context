# YiPex VI 共享资料 V1.1 · 文案与字体修订交接

**日期**：2026-11-03  
**任务**：根据负责人对 V1.0 PDF 三张截图的反馈，保留已经认可的绿色视觉及版式，修改对同事不自然的提示词式文案，并使字体说明与当前官网真实实现一致；同步更新 GitHub 资料库、PDF 手册、Word 使用规范及 ZIP 共享包。

## 已确认问题与修订

1. **说明性文案过于提示词化**：原 PDF 如“这是一份给同事使用的资料，不是设计提案”“排版·不是统一几个字号……”。V1.1 改为专业手册目录“品牌视觉使用指南”“品牌标志与使用版本”“品牌色彩体系”“字体与版式层级”“品牌图形语言”“官网视觉资产分类”“跨渠道应用流程”。
2. **字体与官网不一致**：官网 `src/styles/site.css` 实际字体栈为 `Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif`。旧分享文件使用 Noto Sans CJK SC 做中文示例，与 Mac 官网实际 PingFang SC 观感不同。现已在 PDF 的字体页嵌入负责人提供的中文官网首屏截图作为**真实网站字形参考**；网页浏览页 CSS 调整为与官网相同的回退优先级；Word 文件设置中文优先 `PingFang SC`（其他设备仍可能由系统回退，且 PDF 其余说明文字的字形会依生成环境变化）。
3. **保留项目现状**：现有 Logo 原件、14 个主要官网色值、资金连接图形语言、61 条素材路径不变；只修改分享资料的编辑与字体呈现。未新造品牌主视觉、未修改官网生产网站、未部署。

## GitHub 更新范围

- `projects/yipex/brand/README.md` — V1.1 资料入口。
- `projects/yipex/brand/YIPEX_BRAND_GUIDELINES_V1.0.md` — 正式品牌规范式表述，字体记录修正；**路径保持稳定供旧链接使用，文内版本 V1.1**。
- `projects/yipex/brand/YIPEX_VISUAL_ASSET_INDEX_V1.0.md` — 中性目录标题与字体补充。
- `projects/yipex/brand/YIPEX_AI_VISUAL_REUSE_V1.0.md` — 由提示词式口吻整理成团队素材制作与复用指引。
- `YIPEX_WEBSITE_ASSETS_V1.0.json` — 61 条官网文件索引保持原样；本次不变动素材事实。

## 交付文件（当前对话附件）

- `YiPex_品牌视觉资产手册_V1.1.pdf` — 9 页；含真实官网字体截图。
- `YiPex_品牌视觉资产使用规范_V1.1.docx` — 4 页，中文指定 PingFang SC，并提供准确字体栈说明。
- `YiPex_品牌视觉资产共享包_V1.1.zip` — PDF、Word、HTML 浏览目录、索引 CSV/JSON、3 份官网 SVG 与其 PNG 导出、官网字体截图示例。

## 验证

- PDF 渲染为 9 页，已生成 9 张 PNG 做布局检查；无明显裁切、重叠或不可读大块内容。
- Word 重新渲染为 4 页，逐页检查；中间一次为 5 页且表格断页过大，已撤回新增 Word 截图并恢复 4 页。真实官网截图保留在 PDF 和 HTML。
- ZIP 结构核验通过：13 个文件条目，`testzip() = None`，JSON `count=61`。
- GitHub 上述 4 个文档已成功保存，最终逐文件回读尚待执行本次交接后的校验。
- `yipex-website` 生产源码和部署本次不变；本轮没有浏览器跨设备真实 PingFang 字体实验。跨平台是否完全同形仍取决于终端安装字体。

## 已知边界

- PDF 由 Linux 环境生成，无法把 Mac 的 PingFang SC 字体嵌进交付包（不分发系统字体）；**官网字体一致性应以真实网页截图及字体规则核对**，不是声称全份 PDF 每一段中文都是原生 PingFang SC。
- PDF/Word 与 ZIP 在当前会话容器交付，不通过 GitHub 文本连接器上传二进制。GitHub 保留可持续维护的权威规范和源路径。
- 外部摄影、产品截图使用前仍需版权、脱敏及现行公开口径审核。
