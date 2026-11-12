# Stage 11｜Source, Rights & Licensed Asset Manifest｜MEGA Cover

> 2026-11-12 · `SOURCE_ORIGINAL_VERIFIED / LICENSE_TERMS_REVIEWED / BINARY_STAGED / PHOTO_EDITORIAL_ONLY / BROWSER_QA_PENDING`

## 原始来源与版权依据

- **照片**：[Server Racks on Data Center #4508751](https://www.pexels.com/photo/server-racks-on-data-center-4508751/)，摄影师 **Brett Sayles**，Pexels 官方照片页显示 `Free download` / `Free to use`。
- **许可证官方条款**：https://www.pexels.com/legal-pages/license/ ，允许免费商业/非商业网站使用、修改及裁切；不要求署名，但建议致谢；禁止把照片用作商标、出售未经修改的图、暗示第三方认可或合作。
- **官方完整 Terms**：https://www.pexels.com/terms-of-service/ 。图中涉及商标、人物与受保护财产时可能有第三方权利；视觉检查未识别人物或明显可识别品牌，但不以此保证所有物权/场地许可已经单独取得。
- **图片来源性质**：真正的公开可追溯实拍摄影，不是新闻现场照、MEGA 官方发布图或 YiPex 自有基础设施。
- **本轮授权范围**：作为 YiPex AI 商业分析文章的 editorial illustrative cover；中文、英文、列表卡与分享图统一使用。不用于独立售卖图片、商标或第三方“合作伙伴/客户”证明。
- **复用说明**：选定摄影与既有 `yipex-website/public/assets/ai-model-proxy-stablecoin-payments/` 图片同源，属于站内主题重复使用，记录风险而非掩盖。

## 实际入库文件（GitHub 二进制，不是外链占位）

| 角色 | Context Hub 路径（相对本文章目录） | Git blob SHA | 大小 | 期望尺寸 |
| --- | --- | --- | ---: | --- |
| Hero、内容卡片 | `assets/shared/server-racks-hero.jpg` | `f0c57382cc8d6e5405dab4189f2add4c7ae31523` | 805727 bytes | 1800×1013 |
| OG/Twitter 分享图 | `assets/shared/og-1200x630.jpg` | `72fc4c15bb962ff592f782a7769e11dc546c4bc5` | 308204 bytes | 1200×630 |

二进制从官网 GitHub 的已入库素材经 Connector `fetch_file(encoding=base64)` 获取，写入目标仓库后新旧 blob SHA 完全一致、GitHub `contents` API 回读返回对应路径与文件大小。图片在模型可视环境下打开两份 GitHub base64 版本：照片内容及社媒裁切与所选摄影一致、清晰度可接受、无内嵌标题。**未验证最终网站的 object-fit 裁切、浏览器解码、OG 抓取或移动端视口。**

## 版权展示文案（双语，工程不需猜）

ZH：摄影：Brett Sayles / Pexels。示意性数据中心照片，不代表 MEGA 的实际设施或合作关系。

EN：Photo: Brett Sayles / Pexels. Editorial data-center image; it does not depict MEGA’s facilities or imply a partnership.

creditURL: `https://www.pexels.com/photo/server-racks-on-data-center-4508751/`

licenseURL: `https://www.pexels.com/legal-pages/license/`

licenseLabel: `Pexels License`

## 前期筛选但未入库的其他图片（不是正式资产）

考虑过 panumas nikhomkhai / Pexels #37730211 和 #37605913 的蓝色机架照片；原始页面可查，但当前工具无法把其原始新摄影二进制下载并提交，因此**未将它们选为正式工程封面**。工程不得自行在两者中改选，除非负责人批准替换方案。

## 禁止暗示

- 不添加 MEGA 官方 Logo、代币、合作徽章、客户名。
- 不把摄影中的设施描述为 MEGA 节点、特定模型供应商的机器或 YiPex 内部产品截图。
- 不把来源条款误写成“所有物权、品牌权均经商业担保”。
