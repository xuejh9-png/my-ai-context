# YiPex｜FSB Türkiye双语洞察 Visual Source + GitHub发布交接（2026-11-16）

## 范围与负责人指令

- 当前用户要求：**「下一步，不要选已经用过的素材，然后上把全部都上github方便我发布」**。
- 解释为：继续 Stage10–12 的新封面搜索/版权记录/发布包准备，**将现阶段可生成的文字、来源记录、可执行图像处理脚本、实施Prompt及工程Issue全部上传GitHub**；**没有授予直接S3/CloudFront正式生产发布权**。
- 内容仓库：`xuejh9-png/my-ai-context`；工程仓库：`xuejh9-png/yipex-website`。
- 源文锁定：ZH blob `61d71c4f8e91a3718cbe28e7b511874e52397775`；EN blob `1a830e40bc4c47867cde8430d3ea829db4d9fbb3`。两份原文**未修改**。
- 对应上一交接：`projects/yipex/handoffs/20261116_chatgpt_fsb_turkiye_stage9_seo_geo.md`。未独立获取开工HEAD，不能把此前提交号误记为本轮HEAD。

## 图片选择、去重与版权证据

- **选中：**`Historical peninsula and modern skyline of Istanbul.jpg`，Wikimedia Commons 3301×1595实拍，摄影者Hunanuk，`CC0 1.0`。原始授权：https://commons.wikimedia.org/wiki/File:Historical_peninsula_and_modern_skyline_of_Istanbul.jpg ；许可：https://creativecommons.org/publicdomain/zero/1.0/。
- **阅读用途：**土耳其地理/城市语境的Hero封面、资源卡、OG；不指向FSB办公室或监管许可证明，不新增“YiPex在土耳其展业”商业事实；无文字，中英文共用。
- **排重范围：**已阅读官网主要已发布文章模块的hero资源引用，确认它们用数据中心、德银大楼、迪拜金融区、集装箱船、泛城市天际线、法兰克福、多伦多等不同资产；未发现该Commons标题/作者。**不能因此宣称全站100%无重复。**
- **下一道程序门槛：**17号脚本（Python/Pillow）下载准确原图，校验3301×1595、扫描既有官网public图片SHA256/dHash，若发现高相似则阻断，生成三份不同尺寸新图、输出来源hash。**脚本尚未在有外网的工程环境运行；本轮没有图片实际二进制文件。**

## 本轮GitHub文件（真实写入）

文章包目录：https://github.com/xuejh9-png/my-ai-context/tree/main/projects/yipex/articles/2026-11-16-fsb-turkiye-stablecoin-regulation/

| 内容 | 文件 | 写入commit |
| --- | --- | --- |
| 选图与视觉必要性/去重排查记录 | `13_Visual_Routing_Decision.md` | `a624e150380cf77c300450c97d750a81e3578b86` |
| 来源、摄影者和CC0授权证据 | `14_Source_License_Manifest.md` | `551f1104ff1623dde789e1a12b64a030de1883b8` |
| 中文/英文/OG/卡片定位图 | `15_Material_Placement_Map.md` | `0eb8ee1507169f795458db3e2e2837636da44c62` |
| 下载与处理操作指南 | `16_Cover_Asset_Staging.md` | `8d935fa5ddf3246f23c4b9c8ccc98d7aada63b6a` |
| 可执行素材处理脚本（首次提交） | `17_stage_new_cover.py` | `b1ce0188002aa966e5c6105ad1b9c48fb130f41f` |
| 脚本修正：原始高清图存docs非public | `17_stage_new_cover.py` | `db6822a5b558cb63aef9d8f5c8e8101068ae649a` |
| 完整Codex工程实施指令 | `18_Codex_Implementation_Prompt.md` | `5ae54b627257b05782bcca673868705277874064` |
| 真实工程/视觉/Browser/Mobile验收清单 | `19_Release_QA_Checklist.md` | `cd1e11ae577cd981097ee2b2a99a1a9bafadb1c9` |
| 一页式GitHub发布入口 | `20_Publishing_Entry.md` | `8b1fb1ba5256b9b3a2320dd7632618c21ea0f9a0` |
| 文章内README、全局文章索引 | `README.md` + `projects/yipex/articles/README.md` | `e82c202a8e285a3a33f7449337c4d26f2d1e1b7c` + `f25f3c737a4f97b6956585b04eb58ca5fead5d98` |

- 官网Issue（实际创建）：https://github.com/xuejh9-png/yipex-website/issues/22。Issue中已链接交接入口、双语文稿、版权、下载脚本、测试要求。
- 除上述文档与Issue外，**未修改**官网源代码、没有上传照片二进制、没有运行网站构建与浏览器，也没有更新S3。

## 验证实际运行与限制

- **GitHub提交后回读**：11个相关源文/视觉/脚本/任务/README文件均存在，源文blob保持不变；源许可、映射、目标尺寸、重复检查、手机视口与网站Issue已核对。
- **静态结构检查：16/16 PASS**（通过GitHub回读文本和字符串/状态检查）。
- **NOT RUN**：Python脚本 `py_compile`、真实照片下载、Pillow图片处理、SHA256/dHash对全部网站照片检查、封面人工视觉QA。
- **NOT RUN**：`node scripts/build.mjs`、官网回归、ZO/EN浏览器测试、360/375/390/414视口、OG预览、网站生产发布。
- **资料来源权利**：Wikimedia Commons原始来源声明CC0已独立查看；但下载后第三方权利/品牌/实际像素仍需要实际视觉QA。
- **关键风险**：发布包文字全部在GitHub≠三份封面二进制已在GitHub≠网站页面已实现≠线上已发布。尤其不应写`ASSET_APPROVED`或`LIVE_VERIFIED`。

## 下一步可直接执行

1. 打开 [发布入口](https://github.com/xuejh9-png/my-ai-context/blob/main/projects/yipex/articles/2026-11-16-fsb-turkiye-stablecoin-regulation/20_Publishing_Entry.md) 和 [网站Issue #22](https://github.com/xuejh9-png/yipex-website/issues/22)。
2. 将 Issue 交给有外网、能写入`yipex-website`的 Codex/工程Agent；它先执行照片下载/排重/处理并上传实际二进制，再实现双语网页并跑实际工程测试。
3. 按`19_Release_QA_Checklist.md`确认二进制确已存在、两版网页H1/Meta/Article/FAQ/互指/移动端均满足要求；如果不是，不能宣称Release Ready。
4. 再按YiPex现有审批门槛申请生产上线权限，绝不拿GitHub任务交接当作生产发布授权。

## 回滚

本次只有文档和Issue创建，按GitHub提交逆序普通`git revert`并校验全局文章索引；若取消Issue，将其关闭并保留历史，不强推。没有生产环境可回滚。
