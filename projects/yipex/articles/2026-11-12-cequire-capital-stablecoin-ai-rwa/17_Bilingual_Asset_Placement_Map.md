# Stage 11–12｜Cequire 中英文视觉素材映射与版式规范

**双语源稿锁定**：`08_Approved_Article_ZH.md` / `09_Article_EN_V1_LOCALIZED.md`。不重写标题、正文、H2、数字或脚注。

**唯一封面来源**：`15_Stage10_Cover_Visual_Decision.md`。此处路径为**预定路径，不是已存在的正式二进制文件**。

| 位置 | 中文 `/zh/resources/blog/cequire-100m-stablecoin-ai-rwa/` | 英文 `/resources/blog/cequire-100m-stablecoin-ai-rwa/` | 文件 |
| --- | --- | --- | --- |
| 文章顶部 Hero | 已选定迪拜金融区摄影；在H1之后采用站内既有主图布局 | 同一摄影，不把中文标题烙入英文图 | `public/assets/cequire-100m-stablecoin-ai-rwa/financial-district-hero.webp` |
| 列表卡片 | 同一主图，卡片缩裁需保留金融区主体 | 同一主图，标题采用已有英文稿 | 同上 |
| OG / Twitter | 中文title/description按 `12_SEO_GEO_ZH.md` | 英文title/description按 `13_SEO_GEO_EN.md` | `public/assets/cequire-100m-stablecoin-ai-rwa/financial-district-og.jpg` |
| Mobile Hero | 360/375/390/414px与正文分离排版，不压缩整页 | 同一份无文字图片；分别测英文长标题 | 首选Hero；必要时 `financial-district-mobile.webp` |
| 正文 | 不新增装饰图或未经批准的数据图 | 相同 | `none` |

### Alt text（不可虚构合作或办公地点）
- ZH：迪拜金融区城市天际线，现代高楼与城市道路
- EN：Modern high-rise buildings and roads in Dubai’s financial district

### 来源/署名
- Photo: Kate Trysh / Unsplash；在素材来源清单保留，页面是否显示遵守原有文章来源组件，不额外强造UI。
- 原始页面：https://unsplash.com/photos/a-view-of-a-city-from-across-the-water-3Si_buQHhYs
- License：https://unsplash.com/license

### 图片和SEO硬限制
- 正式路径必须实际存在并通过文件/图片QA后，才能加入`BlogPosting.image`、`og:image`、`twitter:image`；不能出现 `undefined`、404或远程页面URL。
- 不能复制两份相互不一致的图片；原图为shared，无文字时共用。不要在封面加“YiPex x Cequire”或其他合作暗示。
- OG两个语言版本都应使用同一个真实可访问的1200×630资源。
- 不能把规划路由当现有在线页面；实际发布时间在真实发布时写入。

### 布局验收
- 复用现有 Insights 文章组件和已有VI、文章导语样式（最近站点已有更新），不重构全站。
- desktop 1440px、中英文全宽对齐无变形；mobile 360/375/390/414px分别检查图像取景、H1折行、导语、内容、CTA和任何溢出。
- 未执行真实图片QA时，本映射文件仅属 `IMPLEMENTATION_SPEC_READY`，不是生产已验收素材。
