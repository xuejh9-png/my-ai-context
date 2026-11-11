# 封面资产锁定记录｜Found Photo, No Generation

| Field | Value |
| --- | --- |
| Asset ID | `cover-ai-proxy-stablecoins-20261111` |
| Status | `SOURCE_VERIFIED / LICENSE_VERIFIED / DOWNLOAD_TO_REPO_PENDING` |
| Source platform | Pexels |
| Photographer | **Brett Sayles** |
| Source page | https://www.pexels.com/photo/server-racks-on-data-center-4508751/ |
| Photo ID | **4508751** |
| Source download (verified) | https://images.pexels.com/photos/4508751/pexels-photo-4508751.jpeg?cs=srgb&dl=pexels-brett-sayles-4508751.jpg&fm=jpg |
| Preview (verified) | https://images.pexels.com/photos/4508751/pexels-photo-4508751.jpeg?auto=compress&dpr=1&h=750&w=1260 |
| License | **Pexels License** (website/blog commercial use; attribution not legally required; attribution appreciated) |
| Official license page | https://www.pexels.com/license/ |
| Intended final path in website | `public/assets/ai-model-proxy-stablecoin-payments/server-racks-hero.jpg` |
| Intended output resolutions | Main hero >=1600 px wide (16:9-ish, web-optimized), card crop from same asset, OG 1200×630 via existing pipeline if supported |
| Dimensions on source page | 5568 × 3712 (3:2) |
| Attribution | 可在图注/来源清单保留“Photo: Brett Sayles / Pexels”；授权不强制 |
| Visual intent | 真实数据中心机柜，表达 AI 计算基础设施语境；**不代表 Chainalysis 所调查代理的真实设施** |
| Language | shared ZH/EN; no embedded text |
| Need | Article Hero + resource card + social preview |

## 不可省略的实施步骤

1. 由具备联网下载能力的执行 Agent 从上方经过核实的 Pexels 原图地址下载 JPEG；下载失败不得拿占位图伪装完成。
2. 校验图片 MIME、分辨率、文件大小；以保留主体为前提导出合适尺寸/压缩品质的本地文件，并记源与结果的 SHA-256。
3. 图片实物放入当前官网唯一源仓库的 `public/assets/ai-model-proxy-stablecoin-payments/server-racks-hero.jpg`，中文和英文共用，保留授权与来源信息。
4. 分别实测 Hero、列表卡、OG、360/375/390/414px 窄屏下的裁切、清晰度、字号对比、布局与加载。无图文件时不可通过最终 Visual QA。
5. 不制作新 AI 图片；不采购付费素材；不使用不确定版权的第三方报道截图。
6. 不能从这张素材推出与 Pexels 摄影师、数据中心或任何云厂商的合作背书。

## Alt / Caption

- ZH alt：`数据中心内一排服务器机柜及设备的实拍摄影，作为 AI 模型代理与稳定币支付文章封面`
- EN alt：`Photograph of server racks and equipment inside a data center, used to illustrate an article on AI proxy services and stablecoin payments`
- 选择性图注（非必要）：`资料配图：Brett Sayles / Pexels。画面为数据中心环境，不代表本文调查的具体代理服务。`
- Caption EN：`Illustrative photo: Brett Sayles / Pexels. The pictured data center is not identified as an AI proxy service covered by the report.`

## Rights QA

Pexels 官方许可允许免费商用、网站/博客使用，不要求注明作者；禁止暗示画面主体背书，不使用原照片作商标或二次贩售。官方授权核查日期：2026-11-11。照片页面明确给出摄影师、标识为“Free to use”。生产图下载与适配尚需执行 Agent 完成。