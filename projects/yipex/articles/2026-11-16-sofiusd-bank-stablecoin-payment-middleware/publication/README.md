# YiPex｜银行发行稳定币后，为何仍需要支付中台？

**任务日期**：2026-11-16
**中文源稿**：V1.1 已经负责人当前聊天明确批准。
**内容阶段**：英文专业本地化 + 双语静态 QA + SEO/GEO + Visual Routing + 素材/版权记录 + Implementation Task 已完成。
**发布阶段**：`NOT_DEPLOYED / PRODUCTION_BUILD_NOT_RUN / BROWSER_QA_NOT_DONE`。**GitHub 远端文章和官网生产代码本轮没有改动。**

## 建议阅读顺序

- `01_Approved_Article_ZH.md`：用户批准的中文原文，保留原内部编辑语句供追溯。
- `02_Localized_Article_EN_REVIEWED.md`：完整英语专业本地化，非逐句翻译；与中文 Claim 一致。
- `10_Publication_Render_ZH_CANDIDATE.md`、`11_Publication_Render_EN_CANDIDATE.md`：公开页面可渲染的版本，**只执行记录在 `10A_Publication_Exclusion_Log.md` 的内部编辑备注剔除**。
- `03_SEO_GEO_ZH.md`、`04_SEO_GEO_EN.md`：两种语言独立 SEO/GEO；具体关键词量尚无数据。
- `05_Bilingual_Terminology_Glossary.md`：跨语言 Claim 与术语。
- `06_Visual_Asset_Manifest.md`、`07_Source_License_Manifest.md`、`08_Material_Placement_Map.md`、`09_Approved_Visual_Specs.md`：封面已改为**专门选取的、此前未在 YiPex 可检索仓库中找到使用记录**的 Pexels #36652829；原图下载及最终去重仍待工程完成；封面实际像素 QA 未完成。
- `12_Static_Bilingual_QA.json`：本地静态 QA 结果。
- `13_Codex_Implementation_Task.md`：Codex / WorkBuddy 可执行的增量实现规范，要求真实浏览器 QA 和发布授权边界。
- `14_Execution_Status_and_QA.md`：本次完成、风险、未完成状态。

## 明确的唯一主题

银行发行数字美元，并能在卡网络内完成机构间结算，不等于企业跨境供应商付款已经全链路完成。支付中台只有在可执行覆盖、完整成本、运营责任及业务流程适配上给出客户净价值，才能证明额外收费合理。

## 本次静态 QA

`python qa_static.py`：本轮运行通过。只说明候选文章的六章结构、九个来源、关键数字对照、禁用词清零、四个 SVG 解析与内部编辑语句排除通过，**不代表官网已上线**。

## 已识别的发布风险

1. 官网旧页面的公开索引中仍见限制展示币种，不清楚是网页抓取缓存还是目前实际生产内容；**需要最新源码、最终构建与线上交叉验证 D-074**，不能因本篇自身扫描通过就宣布全站合格。
2. 本次新选 Pexels #36652829 原图尚未下载；工程应从原摄影页面取得字节并验 SHA、重复使用、裁切及 OG。不得使用现有官网摄影或任何先前用过的素材。
3. ZH/EN × desktop/mobile 必须在真实浏览器宽度 360/375/390/414px 和桌面端检验，并检查 CTA/语言路由/来源字段；本次仅对选定 SVG 做静态预览。
4. D-071 自动生产发布仅在其批准的 YiPex Workbench 流程适用；本次是独立内容包，不能把中文源稿批准当作任意云部署授权。
## 最新素材要求（2026-11-16 负责人明确）
- 旧封面 RDNE Pexels #8783533、网站 import-export 图片、container-port.jpg 及所有历史已用图均不得复用，即使改变文件名、裁切或滤镜。
- 唯一当前新候选：Rafael Rodrigues，Pexels #36652829，https://www.pexels.com/photo/cargo-containers-at-busy-shipping-port-36652829/。
- 已检查可检索 GitHub 项目代码的图片编号/作者未见重复，但尚未取得原图字节或核对未同步/已部署素材；工程执行方必须做最终去重与实际视觉/授权 QA。
- 详情见 [15_NEW_COVER_SOURCE_AND_DEDUP.md](15_NEW_COVER_SOURCE_AND_DEDUP.md) 和 [13_Codex_Implementation_Task.md](13_Codex_Implementation_Task.md)。
- 本交接包只在私有 Context Hub 提交；不等于官网源码已实现，更不等于正式发布。
