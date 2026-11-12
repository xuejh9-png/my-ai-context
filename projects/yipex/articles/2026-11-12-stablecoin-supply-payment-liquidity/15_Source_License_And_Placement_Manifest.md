# 双语视觉映射与授权清单 V2（2026-11-12）

| 对象 | 作用 | 语言映射 | 实际来源 | 状态 |
| --- | --- | --- | --- | --- |
| Tom Fisk / Pexels `3057963` | 主封面 Hero + OG（采用相应裁切/压缩变体） | `shared`，ZH/EN同一无字照片，各自ALT本地化 | https://www.pexels.com/photo/top-view-photography-of-cargo-ship-with-intermodal-containers-3057963/ | `SOURCE_SELECTED / LICENSE_CHECKED / BINARY_NOT_STAGED` |
| Diego F. Parra / Pexels `24244234` | 视觉备选，不进入正式构建 | `reference_only` | https://www.pexels.com/photo/aerial-view-of-containers-and-machinery-in-a-port-24244234/ | `REFERENCE_ONLY` |
| YiPex既有Logo及VI | 只沿用官网现有资产和字体、页面体系 | `shared` | 站点源码及`projects/yipex/brand/README.md` | `EXISTING_ASSET` |
| 新闻图表 | 无图表需求，避免未授权转载与错误类比 | N/A | Glassnode研究文字、没有图片使用授权 | `NOT_SELECTED` |

授权详情：Pexels https://www.pexels.com/license/ ，可用于商业网站、博客及修改，不需要强制署名；不得暗示第三方品牌或人物为YiPex背书。

## 预定页面位置（真实路由仍待网站实施前验证）

- 中文：`/zh/resources/blog/stablecoin-supply-contraction-business-payments/`
- 英文：`/resources/blog/stablecoin-supply-contraction-business-payments/`
- 双语H1分别来自`08_Approved_Article_ZH.md`/`09_Approved_Article_EN.md`，视觉文件不烧录文字。
- 实际hero资源路径按官网`src/content/*.mjs`与`public/assets/...`约定确定；尚未生成文件和HASH，**不要将建议文件路径写成已存在**。
- Hero中文ALT：“俯拍集装箱货轮和港口装卸设施，展示国际贸易物流场景”；英文ALT：“Overhead view of a container ship and port cranes in an international trade setting”。
- 真实下载与素材调整须可回滚；保留原始来源 URL、授权页 URL、摄影师、图片SHA和实际落库路径。

## Source QA / Production Gate

- `VISUAL_SOURCE_QA`: 原始Pexels作品页及预览图片核实完成。
- `LICENSE_QA`: Pexels许可条款核实完成；不可暗示画面中品牌背书。
- `PRODUCTION_ASSET_QA`: `BLOCKED`（本执行环境不能下载素材原始二进制，也未按网站屏幕尺寸预览）。
- `BILINGUAL_BROWSER_QA`: `NOT_RUN`。
- `MOBILE_LAYOUT_QA`: `NOT_RUN`。
- `DEPLOYMENT`: `NOT_AUTHORIZED`、`NOT_DEPLOYED`。
