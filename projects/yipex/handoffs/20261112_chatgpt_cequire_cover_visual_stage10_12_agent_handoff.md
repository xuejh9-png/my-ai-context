# 2026-11-12｜Cequire 文章 Stage10–12 摄影封面选定与官网Agent交接

## 任务与范围
负责人要求：“继续完成这个任务，然后记得上网选一个封面把后面的任务都完成我去找agent去执行官网。然后你选完上github。”
本轮**只准备官网可执行输入并同步到GitHub**；不擅自更改已批准中文/英文章节、不修改网站源码、不构建、不执行生产发布。

## 版本基线（真实读取）
- 共享Context Hub `xuejh9-png/my-ai-context`：开工查询的主分支HEAD `24c650550727d92009cdb1fa585fbe18302717e9`；因同仓同时有其他提交导致GitHub Contents API报409，本轮采取隔离分支 `cequire-visual-handoff-20261112`，创建时精确父提交 `abbb6624abcb78fc2bdb1f91452c058fe6a4ab99`。最终GitHub合并后以merge SHA为准。
- 网站源码只读 `xuejh9-png/yipex-website`，查询HEAD `01258f43b829566383879d2cdf0cdaebd5eb6efd`（**不是线上SHA，也不是本轮被修改/测试的SHA**）。
- 已批准中文源稿：`08_Approved_Article_ZH.md`，blob `5b27f0b3b8feb4515b744932c55a56db0e13b2b8`；英文 `09_Article_EN_V1_LOCALIZED.md`，blob `0f1a31ed410c9ebf516c7e716f10efb27f906323`。
- 上轮Stage9 18/18静态QA来自已存在的 `14_Stage9_SEO_GEO_QA.md`，**不是本轮重新跑的现场测试**。

## 本轮实际成果
文章目录：`projects/yipex/articles/2026-11-12-cequire-capital-stablecoin-ai-rwa/`。

| 文件 | 内容 | 分支提交 |
| --- | --- | --- |
| `15_Stage10_Cover_Visual_Decision.md` | 封面Yes，正文额外图No；Kate Trysh原始图页、真实摄影与视觉规格 | `be6116f0f0e4a6979992c4cbf04276747d738835` |
| `16_Cover_Source_License_Manifest.md` | 原始作者、Unsplash商用许可、生产图路径与SHA待回填项 | `1c76ab08b3fd69261fc02e1ea0fdf1d349a80f58` |
| `17_Bilingual_Asset_Placement_Map.md` | shared Hero、ZH/EN alt、列表卡片、1200×630 OG、移动端方案 | `d3c4b51deceb24cab8fd9bdf018656b7e55e0927` |
| `18_Engineering_Agent_Handoff.md` | 完整网站Agent执行任务：读源、下载正版、实现双语、SEO、QA与回滚 | `8d1fd1952dfea50bb79615c4d2079d81abc5a72c` |
| `19_Stage10_12_QA_Gates.md` | 静态检查与缺失的图片、页面、构建、浏览器Gate | `5053febb774b753a4bf03156b0e1c61e0380c7dc` |
| 本篇 `README.md` | 新文件索引与状态说明 | `78082d0a86e64cbae9aefde4abed3e78a0efa8f8` |
| `projects/yipex/articles/README.md` | 总文章索引 Cequire 单行状态变更 | `3c2bddafde9625498fd9b1aad7ab963e6ea1f565` |

## 唯一选中封面（实际网上核对）
- **Kate Trysh, *A view of a city from across the water***。真实迪拜金融区天际线摄影，作为行业研究内容的环境视觉。
- 原始来源：https://unsplash.com/photos/a-view-of-a-city-from-across-the-water-3Si_buQHhYs
- 官方商用授权：https://unsplash.com/license
- 官方第三方权利提醒：https://help.unsplash.com/en/articles/2646379-what-if-there-s-a-brand-or-identifiable-person-depicted-in-an-image-that-i-download
- 网页确实标注“Free to use under the Unsplash License”。图片不能被描述为Cequire或YiPex办公地点/投资标的。
- **关键遗留**：远端二进制下载在当前环境失败，所以图片文件没有上传网站repo；原始SHA、尺寸、真实视觉构图尚未实测。不能写 `APPROVED_PRODUCTION_ASSET`。下一Agent必须先下载并完整验收。

## 测试/风险/下一位Agent
1. GitHub文档写入结果：以上7个文件在隔离分支写入成功，并取得实际提交SHA；之后应对5个新增文档、README及总索引回读验证并合入主分支。
2. 未运行网站命令（`npm run build`、`npm run verify`）：`NOT_RUN`，网站源变更SHA `NONE`，线上SHA `UNKNOWN`，正式生产状态 `NOT_DEPLOYED`。
3. 原创内容/来源未做再审批或改写；一切金额/产品/合规公开边界继续沿用已批准正文和 Stage9。
4. Agent优先从 `18_Engineering_Agent_Handoff.md` 接手，先下载并验证原图、制作正式封面/OG，再准确实现已批准文章。必须执行中英1440及360/375/390/414px截图、表单/CTA、meta、FAQ禁用、来源与内链校验；没有真实证据不报PASS。
5. 与其他Agent并行工作时，先核对新HEAD、git status/diff、远端分支和未合并PR；不能误覆盖其他项目工作。
6. 本轮只操作私有共享Context Hub Markdown，未引入依赖、密钥、私人用户数据、产品功能或新合规承诺；对外官网上线另走现有审批链路。
7. 回滚：对本轮合并提交以**普通git revert**回退（或单文件正常更正提交），禁止强推、重建历史。无生产回滚需求。

结论：`VISUAL_SOURCE_SELECTED / LICENSE_SOURCE_VERIFIED / IMPLEMENTATION_PACKAGE_READY / ASSET_FILE_PENDING / VISUAL_QA_PENDING / WEBSITE_IMPLEMENTATION_PENDING / NOT_DEPLOYED`。