# Stage 10–11｜Visual Need / Search-before-Create / 候选封面与素材映射

- 日期：2026-11-11
- 文章：`从Aave到Morpho，链上信贷正在补上传统银行的哪块拼图？`
- 状态：**VISUAL_SEARCH_DONE / HERO_SOURCE_SELECTED / RIGHTS_PAGE_VERIFIED / IMAGE_PROCESSING_PENDING / ASSET_QA_NOT_PASSED / NOT_DEPLOYED**
- 选择理由：应有一张真实、专业、不暗示 YiPex 具体合作银行/金融活动的商务建筑封面；文章是金融基础设施与银行承诺授信对比，图片只用于降低进入长文的视觉门槛和建立行业语境，不作为任何本文事实证据。
- 视觉方向：沿用 YiPex 官网既有 VI，**本次不重建配色、Logo、字体或 UI 风格**。不使用 AI 生成或复制竞品素材。

## 已选封面：真实摄影 / Primary

| 属性 | 记录 |
| --- | --- |
| Photo ID | Pexels 7078663 |
| 标题 | Contemporary glass skyscrapers under cloudless blue sky |
| 摄影师 | Laura Tancredi |
| 作品页（核实） | https://www.pexels.com/photo/contemporary-glass-skyscrapers-under-cloudless-blue-sky-7078663/ |
| 原图下载（由 Pexels 作品页的 Free download 链接实际打开、核实，不是猜 URL） | https://images.pexels.com/photos/7078663/pexels-photo-7078663.jpeg?cs=srgb&dl=pexels-laura-tancredi-7078663.jpg&fm=jpg |
| 原始尺寸（作品页） | 6000 × 4000，3:2 |
| 题材与构图 | 低视角蓝色玻璃建筑围绕天空，线条稳定，横向原图，适合 16:9 裁切；无可见人物特写、没有可识别金融机构 Logo |
| 色彩 | 蓝色、冷灰、玻璃结构；仅是摄影原图，不作为品牌色板 |
| 授权来源 | https://www.pexels.com/license/ |
| 授权判断 | Pexels 许可允许网站/博客商业使用及裁切，通常不强制署名；禁止暗示被摄对象/品牌为 YiPex 背书。视觉放置时建议保留摄影师署名和许可链接 |
| 建议署名 | `摄影：Laura Tancredi / Pexels · 用于展示一般商务建筑环境，不代表文中机构、合作关系或实际业务场景。` |
| 英文署名 | `Photo: Laura Tancredi / Pexels. Illustrative corporate architecture; not a depiction of any institution or partnership discussed in this article.` |
| 图片文本 | 无文字 → `shared`，ZH/EN 共用同一摄影素材 |
| 暂定文件名 | `public/assets/aave-morpho-onchain-credit/office-towers-hero.jpg` 和 `og-1200x630.jpg`，最终按项目现有资产规则检查 |

## 备选（未选）

- Pexels 18468708，Artem Zhukov，6543×4362，玻璃金融区立面：
  https://www.pexels.com/photo/glass-facades-of-modern-skyscrapers-18468708/
- 同为原始摄影和 Pexels Free 许可；偏局部建筑纹理，缺少首选照片的天空留白。只作后备，不应由 Codex 自由更换。

## 视觉工艺要求与 Quality Gate

1. 将**上述真实 Pexels 原图**下载到现有项目资产目录，保持文件可追踪；先记录下载原图字节数、SHA-256、实际解码尺寸与颜色模式。
2. 基于原图裁切 16:9 blog hero（建议 1800×1013 或遵循当前站点实际比例），另做 OG 1200×630。裁切中心需要人工检查建筑边缘与天空留白，**不得用拉伸、AI 扩图或合成虚假金融界面**。PNG/JPEG/WebP 按站点现有格式选择。
3. 审核桌面宽图、移动裁切（360、375、390、414px）与浏览器实际展示，不让建筑主体被标题或封面蒙层遮挡；移动若缩放后无意义，使用针对小屏的裁切或保持宽高比的图源。
4. 审核颜色、曝光、压缩与文件体积，并验证源图未出现可识别品牌 Logo、人物肖像、侵权印刷物；不强加 YiPex 色板或深色滤镜。
5. Alt ZH：`蓝天映衬下的现代玻璃商务楼宇，象征传统金融基础设施`。Alt EN：`Modern glass office towers seen from below against a blue sky`。注意“象征”仅是编辑意图，**不宣称这是真实 MUFG、NALA、Aave 或 Morpho 所在建筑**。
6. 实现前验证 Pexels License 当时的适用条款、照片网页仍有效；保留作品页、摄影师、许可页及访问日期在图片审核清单。
7. 当前仅完成 **source page + rights page + 视觉初筛**；**尚未实际生成/上传裁切后正式资产，没有浏览器 QA**，因此不能标记 `APPROVED_ASSET`，工程阶段需补硬 Gate。

## Material Placement Map（待资产正式 QA）

| 语言 | 页面位置 | 推荐素材 | 状态 |
| --- | --- | --- | --- |
| ZH | 文章 Hero / 资源卡片缩略图（如有） | shared 7078663 → 裁切完成的正式文件 | SELECTED_SOURCE_ONLY |
| EN | 文章 Hero / 资源卡片缩略图（如有） | 与中文共享同一张无字照片 | SELECTED_SOURCE_ONLY |
| ZH/EN | OG Social Preview | 同图 1200×630 独立裁切 | TO_PRODUCE |
| ZH/EN | 正文内部图 | **暂不添加**。四项责任已有独立文字说明；没有一张必要信息图非做不可 | NOT_REQUIRED |

## 不得由工程自行推断

- 这张真实建筑照片只承担视觉语境，不能在标题、Alt 或文字中当作 MUFG / NALA 合作证据。
- 不自行替换为银行 Logo、Crypto Logo 合成图、网上未经授权的资本市场宣传素材。
- Codex 仅完成已选真实来源的受控裁切和现有模板放置；最终 QA 前不得宣称素材已 APPROVED。
