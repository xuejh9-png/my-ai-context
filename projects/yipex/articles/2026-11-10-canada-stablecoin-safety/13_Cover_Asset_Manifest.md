# Stage 10–11｜正式封面素材选择与版权记录

日期：2026-11-10。负责人明确要求 **由 ChatGPT 自主筛选封面，不应将「不新增正文机制图」等同于「不需要封面」**。

## 素材决定

- 角色：**单张文章封面**；同时用于文章 Hero / 资源中心卡片 / og:image（各自裁切）。
- 唯一首选：Matthew Henry 拍摄的多伦多 Financial District 仰视玻璃大厦、薄雾场景摄影。
- Unsplash 原始作品页面：https://unsplash.com/photos/low-angle-photography-of-building-VviFtDJakYk
- 原图对应媒体源：https://images.unsplash.com/photo-1449157291145-7efd050a4d0e
- 作者：Matthew Henry；作品页显示拍摄地点 Financial District, Toronto, Canada；2015-12-03 发布。
- 视觉：深灰冷色调，建筑结构与透视张力；避免不明来源的加密币图标、硬币、锁头插画，不使用加拿大央行/某商业银行 logo 暗示背书。
- 版权依据：作品原始页面标注“Free to use under the Unsplash License”，官方条款 https://unsplash.com/license 允许一般商业使用、无需强制署名；仍需遵守商标、人物、受限制物业等独立权利，参考 https://help.unsplash.com/en/articles/2612329-releases-and-trademarks。
- 署名建议（非版权许可强制）：Photo: Matthew Henry / Unsplash；可放图片 caption 或网站媒体说明页。
- 描述边界：**仅为多伦多金融区环境摄影，不是加拿大监管机关、被引用银行、YiPex 合作银行或真实资金储备地点的证据。**

## 视觉规格（冻结目标，执行时验实际尺寸）

- 桌面文章 Hero：同一照片独立裁切为 16:9，建议输出 1800 × 1013 WebP / JPEG，保持玻璃大厦和白雾中心可辨；用原图实测安全裁切，不拉伸。
- 列表卡封面：在已有站点 card 组件按真实宽高比裁切，主体不跑出画面，避免焦点切错。
- 社交分享 / og:image：建议 1200 × 630 的图像版本；如站点有既定 OG 模板，遵从既有品牌规范。**不要把批准正文 H1 烧录成图片文字**，由页面 HTML 承担语言本地化。
- 中文 alt：`多伦多金融区玻璃建筑在薄雾中的仰视摄影，用于加拿大稳定币监管文章封面`
- 英文 alt：`Low-angle photograph of glass towers in Toronto's Financial District disappearing into mist, illustrating a Canadian stablecoin regulation article`
- 语言绑定：**单张无文字 shared 图即可**，ZH / EN 共用，不另生成文字覆盖版。
- 禁止：裁切导致模糊/变形、发光硬币/AI 银行 UI、叠加未经证实数据、增加银行标志、借图宣称与银行或加拿大政府存在合作。

## 当前资产 Gate

- Source/photographer/website license：`VERIFIED_BY_SOURCE_PAGE`（原始作品与平台官方许可已查看）。
- Content/brand relevance：`EDITORIAL_SELECTED`。
- 原始图实际二进制已下载/像素尺寸/封面裁切/小屏阅读/成品质量：`NOT_VERIFIED`（本轮工具环境无法获取原始图片并写入网站仓库）。
- 对外是否允许发布：**在工程端完成真实素材下载、裁切、版式 QA、无第三方权利问题、内容法务审查与正式部署条件之前仍未批准上线**。
- 计划官网路径（仅为实施目标，当前文件不存在）：`public/assets/canada-stablecoin-subsidiary-risk/toronto-financial-district-hero.webp`。工程按真实 article slug 与现有目录规则调整后在 handoff 记录最终路径。
- 如实际下载受限或授权复核出现疑问，报告 BLOCKED 并保留候选，不得静默换图、盗用缩略图或以随机图库替代。

## 正文其他视觉

此篇主要价值在法规时间线、赎回义务、历史事实和企业支付风险。**本轮不再另做正文装饰图片**；若工程实际排版发现大段文字确实难读，可另提出可读性更高的文本排版或带来源的精简数据展示，须遵守已批准文案事实。
