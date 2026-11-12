# Stage 12｜YiPex 双语文章官网实施交接包（Asset Gate Pending）

- 日期：2026-11-12
- 当前任务：按已批准中文V1.1、英文本地化及双语SEO/GEO，把新文章在`yipex-website`做成可实际预览的中英文网页
- 当前授权：**允许准备工程任务与审查方案；没有本轮生产发布授权**。用户批准的是中文正文并要求继续生产流程，不能当作部署授权。
- 状态：`CONTENT_APPROVED / EN_LOCALIZED / EDITORIAL_QA_PASS / COVER_SOURCE_QA_PASS / IMAGE_BINARY_PENDING / BROWSER_QA_NOT_RUN / NOT_DEPLOYED`
- 固定标题：`30天减少142亿美元稳定币：市场资金正在撤离，企业跨境支付会受影响吗？`
- 建议英文标题：`Stablecoin Supply Fell $14.2 Billion in 30 Days. Are Cross-Border Business Payments at Risk?`

## 1. 唯一内容输入（不可重写）

`xuejh9-png/my-ai-context/projects/yipex/articles/2026-11-12-stablecoin-supply-payment-liquidity/`

| 必须读取 | 作用 |
| --- | --- |
| `08_Approved_Article_ZH.md` | 已批准中文V1.1，唯一中文内容源 |
| `09_Approved_Article_EN.md` | 完整英文专业本地化，唯一英文内容源 |
| `10_Bilingual_Terminology_Glossary.md` | 术语与数字锁定 |
| `11_Bilingual_Content_QA.md` | 既有编辑QA事实边界 |
| `12_SEO_GEO_ZH.md`、`13_SEO_GEO_EN.md` | 双语独立SEO字段、路径、Schema的候选配置 |
| `14_Visual_Routing_Decision.md` | 真实照片视觉决策V2 |
| `15_Source_License_And_Placement_Manifest.md` | 图片来源、许可、shared/zh/en映射 |
| `02_Evidence_Pack.md`、`07_Editorial_Adjudication.md` | 外部来源证据及审查裁决 |
| 当前本文README | 版本/审批状态与下一步 |

所有新闻事实、数据口径、公式与限制必须以锁定正文为准。中文批准源已在GitHub通过实际正文逐字对比核实，不需要重新生成一篇新稿。

## 2. 当前网站仓库事实（本次已读）

- 正式代码仓：`xuejh9-png/yipex-website`，当前默认`main`。
- 类似双语文章模块：`src/content/aave-morpho-onchain-credit-committed-liquidity-article.mjs`，已使用`bi(zh,en)`，`hero`、`structure:[{t:'ps'}, {t:'h2'}]`、来源与OG参数。
- 其它参照：`src/content/ai-model-proxy-stablecoin-payments-article.mjs`。
- 路由和聚合：`src/content/resources.mjs`、`src/pages.mjs`、`scripts/build.mjs`；实际导入位置与注册方式以当前源码检查为准。
- 现有页面体裁：`category:'blog'`；SEO、canonical、hreflang、OG、BlogPosting/BreadcrumbList应沿用已有机制，不新建平行博客系统。
- 现有站点资产：`public/assets/container-port.jpg`真实存在（GitHub blob `a3741ae5212cd938f24494aee202c85bf222d1f2`），可作为回退候选，但已有文章使用且本篇首选新图，**不得私自替换首选**
- 推荐slug：`stablecoin-supply-contraction-business-payments`，中文`/zh/resources/blog/<slug>/`，英文`/resources/blog/<slug>/`。

## 3. 图片导入/视觉 Gate（先做）

**唯一新封面首选**：Tom Fisk / Pexels #3057963
- 作品： https://www.pexels.com/photo/top-view-photography-of-cargo-ship-with-intermodal-containers-3057963/
- 原图下载链接： https://images.pexels.com/photos/3057963/pexels-photo-3057963.jpeg?cs=srgb&dl=pexels-tomfisk-3057963.jpg&fm=jpg
- 许可： https://www.pexels.com/license/
- 中文alt：俯拍集装箱货轮和港口装卸设施，展示国际贸易物流场景
- 英文alt：Overhead view of a container ship and port cranes in an international trade setting
- shared图片，不嵌入中文/英文文案，不合成YiPex客户或业务信息，不暗示图中航运公司/港口与YiPex合作。
- 首先检查原始文件的真实格式、尺寸、照片中可辨认商标、图片可裁切范围、版权页和实际下载结果；再按现有站点图片约定落到`public/assets/<article-slug>/...`。
- 生成适合实际文章Hero与OG的变体，并输出文件SHA256、尺寸、文件大小、裁切位置、来源/授权；移动端不能硬裁掉主体。
- **当前本执行者无法下载外部照片二进制、也没有在GitHub上传图片**；不能把素材文本链接当作已经完成生产落库。若下载、许可、裁切、品牌风险、浏览器QA任何一步失败，应报告阻断，不得用AI图或旧图片悄悄代替。

## 4. 实现要求

1. 审查本地工作树、当前branch/HEAD、未提交diff、已发生的文章相关变更与手工发布产物。发现其他Agent未同步修改先保护，禁止覆盖。
2. 通过现有正文/渲染契约，把两份批准正文分别转换为站内`bi()`数据。保持段落顺序、7个H2、关键粗体、数字、[1]–[4]引用与所有限制条件；不得生成全新英文或重写中文。
3. 使用准备的双语H1、SEO title、Meta；发布日期应是实际发布日，部署前不能伪填`published:'2026-11-12'`为“已上线”证据。若内容模板需要日期字段，必须区分稿件日期与真正的发布时间。
4. 首屏Hero沿用现有网站成熟版式，复用VI和现有字体；无需再讨论字体、配色和布局方向。利用既有文章组件的统一导语样式，勿另造CSS覆盖。
5. 站点内真实内链、CTA路由和来源埋点字段按现有契约接入。没有真实目标链接就不添加。
6. 不新增任何YiPex报价、牌照、风控措施、固定费用、到账速度或国家覆盖的承诺。不出现D-074禁用资产/品牌（包括图片文本、meta、schema、中文英文可见正文）。
7. 不新设FAQPage（正文没有独立批准的FAQ条目）；BlogPosting/BreadcrumbList和hreflang按现有实际模板执行。
8. SEO/OG图片要跟Hero引用一致，图注应标注摄影者与Pexels平台，避免第三方背书暗示。
9. 此阶段**只允许实现与预览/验收**，禁止自动部署到正式`yipex.tech`或改变正式DNS、S3、CloudFront配置。

## 5. 双语与移动端硬 Gate

在实际代码构建后执行至少以下验证：
- `npm run build` 或仓库实际定义的等价构建命令；
- `npm run verify` 或现有测试脚本，并保留完整命令、结果与失败ID；
- 中文与英文分别检查：H1/7个H2、文末4条来源、数字对齐、可点击CTA、图片真实展示、Alt、宽度/裁切、canonical/hreflang、OG、BlogPosting与BreadcrumbList、无FAQPage误加；
- **桌面1440px + 移动360/375/390/414px**至少8个语言×宽度组合；必要时768px平板；
- 严禁全局scale、极小字号、横向滚动、图中文字不可读、CTA错位、两端文本或图像高度异常；
- 中文和英文使用相同无字摄影素材，语言特异的ALT/SEO/文案独立，不能使用自动翻译重新编辑批准正文；
- 使用原稿实际冻结文本构建独立校验：不是“有7个H2就算过”，要确认每一段含义未被删改，并保留统计口径限定。

## 6. 交付给ChatGPT/负责人

最终需在GitHub提交并推送可审查变更，追加handoff包含：
- 实际commit SHA、改动文件清单、具体素材路径与SHA256、原始来源/许可
- Build/Verify真实输出，错误/失败ID，Bilingual Browser QA/移动端截图与检查结论
- 本机不能验收的项目写`NOT_VERIFIED`，不能写PASS
- 新增路径的实际本地预览URL（仅有真实服务后方可填写），不捏造线上链接
- 未完成事项和安全回滚步骤
- `NOT_DEPLOYED`，并等待对预览/生产发布的明确授权

工程阶段完成不是内容自动发布。负责人仍掌握最终验收与发布决策。
