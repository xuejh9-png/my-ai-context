# YiPex｜FSB Türkiye 稳定币监管洞察 · GitHub 发布交接入口

**最新日期：**2026-11-16  
**稿件状态：** `ZH_SOURCE_APPROVED / EN_LOCALIZED / BILINGUAL_QA_PASS / ZH_EN_SEO_GEO_PREPARED / COVER_SOURCE_SELECTED / IMAGE_BINARY_PENDING / WEBSITE_IMPLEMENTATION_PENDING / NOT_DEPLOYED`

> 本页是交给 Codex / 工程 Agent 的**唯一启动入口**，不是一个已部署网页的链接。全部已批准文字、审稿记录、SEO/GEO、来源版权、去重脚本与工程要求均已存入 GitHub。**封面原始 JPEG 及三个裁切版二进制文件尚未上传，网站页面尚未构建**，必须完成后才能称为可发布成品。

## 项目主事实与审批

- 中文文章：[04｜最终批准正文](./04_Article_ZH_V2_EDITORIAL.md)；内容blob `61d71c4f8e91a3718cbe28e7b511874e52397775`；[07｜批准证据](./07_ZH_Source_Approval_Record.md)。
- 英文文章：[08｜专业本地化正文](./08_Article_EN_V1_LOCALIZED.md)；内容blob `1a830e40bc4c47867cde8430d3ea829db4d9fbb3`；[09｜双语内容QA及术语表](./09_Bilingual_Content_QA_and_Glossary.md)。
- 中文SEO/GEO：[10](./10_SEO_GEO_ZH.md)；英文SEO/GEO：[11](./11_SEO_GEO_EN.md)；[12｜静态发布包QA](./12_Stage9_SEO_GEO_QA.md)。
- 原论文献：[02｜Evidence Pack](./02_Evidence_Pack.md)；审查意见：[03 二审](./03_Independent_Review_2nd.md)、[05 主笔裁决](./05_ChatGPT_Adjudication.md)、[06 补充自审](./06_ChatGPT_Self_Review.md)。

## 已选择且未发现既有使用记录的新封面

| 项目 | 事实 |
| --- | --- |
| 封面 | *Historical peninsula and modern skyline of Istanbul*（伊斯坦布尔历史半岛与现代天际线） |
| 原始权威文件 | https://commons.wikimedia.org/wiki/File:Historical_peninsula_and_modern_skyline_of_Istanbul.jpg |
| 作者与授权 | Hunanuk / **CC0 1.0**，允许商业使用与裁切 |
| 与已用素材比较 | 已检查多篇已发布文章封面引用，没有发现同源同名；**未经全量感知哈希比对** |
| 文字与语言 | 单张共享实拍，无图片内文字，中英文分别提供ALT |
| 使用位置 | 文章首屏 Hero、资源卡缩略图、OG image；正文不插额外图片 |
| 权利档案 | [13 视觉决策](./13_Visual_Routing_Decision.md) · [14 来源及License](./14_Source_License_Manifest.md) · [15 多语言位置映射](./15_Material_Placement_Map.md) |

### 工程 Agent 仅需按以下顺序执行

1. **下载并查重**：阅读 [16｜图片落盘说明](./16_Cover_Asset_Staging.md)；运行 [17｜可执行脚本](./17_stage_new_cover.py)，在 `yipex-website` checkout 下载新CC0原图、查重、生成3张图片和hash。
2. **实现双语页面**：严格执行 [18｜Codex 实施任务书](./18_Codex_Implementation_Prompt.md)，复用 `src/pages.mjs`、`src/content/resources.mjs`、`scripts/build.mjs`；不重新找图、不新增公司土耳其业务事实、不改写批准正文。
3. **QA及交接**：按 [19｜发布/工程QA清单](./19_Release_QA_Checklist.md) 跑实际构建、双语页面、元数据、已用素材回归和 360/375/390/414px 视口；未实际执行的一律保持NOT VERIFIED。
4. **提交工程 GitHub**：只在工具权限和当前任务授权允许范围内普通commit/push到 `xuejh9-png/yipex-website`；记录新图片原图和三版输出SHA、源码SHA、真实测试命令/结果、尚未验证与回滚。
5. **正式上线**：**不属于当前本轮完成事项**；需根据现有YiPex已批准的发布工作流、生产访问授权及实际预览QA再执行。GitHub资料就绪不等于S3已更新。

## 建议路由（预期，非现有页面）

- EN：`https://yipex.tech/resources/blog/fsb-turkiye-stablecoin-regulation-2026/`
- ZH：`https://yipex.tech/zh/resources/blog/fsb-turkiye-stablecoin-regulation-2026/`

只有在工程生成/上线后实际访问核验才可以称为“已存在”。不能把拟议URL当作工作完成的证据。

## 负责人只需验收的事项

- 封面实际显示是否新、能否商用、裁切是否自然。
- 两篇正文内容是否与批准版完全一致，以及无任何土耳其本地经营能力暗示。
- 中文与英文链接是否互相切换、搜索元数据和手机端布局是否正确。
- 最终公司官网**是否真正上线**，必须提供真实中文/英文页面URL与对应部署证据才可宣称。

**风险/阻断：**当前执行环境没有取得Commons JPEG二进制文件，故`VISUAL_QA_PASS`与`RELEASE_READY`都**不能**标记；已经提交到GitHub的是有执行力的完整源文件清单、资料、脚本和任务书。
