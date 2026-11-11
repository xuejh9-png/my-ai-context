# Stage 10｜正式封面指定与素材交接

日期：2026-11-11｜文章：[负责人批准中文正文](./01_Approved_Article_ZH.md)

**状态：HERO_03_USER_APPROVED / HERO_01_REJECTED / HERO_02_REJECTED / RIGHTS_SOURCE_CHECKED / ORIGINAL_FILE_NOT_IMPORTED / VISUAL_QA_PENDING / NOT_DEPLOYED**

## 正式选定：HERO-03｜商业城市天际线与蓝天

- **负责人指定原图（唯一有效来源）：** https://unsplash.com/photos/city-skyline-under-blue-sky-during-daytime-4JC8L1Qizvs
- **Unsplash Photo ID：** `4JC8L1Qizvs`
- **创作者：** Rahul Gangan（@drawhulgangan）
- **作品名称：** *City skyline under blue sky during daytime*
- **作品发布日期：** 2021-07-04（Unsplash 页面显示）
- **许可证据：** 原始作品页标明“Download free”与“Free to use under the Unsplash License”；Unsplash 官方条款 https://unsplash.com/license 允许免费下载、用于商业及非商业场景、改编和分发（不得未经实质改变转售照片、或复制其图库服务）。建议在资产记录保留 Photo by Rahul Gangan on Unsplash。
- **内容归属：** 真实商务城市/天空摄影，属于文章的情境视觉；不能声称是 Alta、Airwallex 或 YiPex 真实办公楼/服务器或业务现场。
- **视觉目标：** 与标题“空中云汇 CEO 从质疑稳定币到参与 Alta 区块链基础设施”保持 B2B 商业新闻语境；城市天际线代表现代金融商业环境，开阔天空带来不僵硬的封面氛围。
- **区别于旧图：** 不再使用居中对称的仰拍建筑图，不再用蓝色光纤微距技术图。此次使用城市整体视角与天空，防止跟加拿大稳定币政策文章的封面重复。

## 唯一生效的图片映射（Material Placement Map）

| 适用位置 | 素材选择 | 处理 |
| --- | --- | --- |
| ZH article card / cover / hero | HERO-03，Photo ID `4JC8L1Qizvs` | 统一使用这张，不替换为类似图 |
| EN article card / cover / hero | HERO-03，同一素材 | Shared，无内嵌文字 |
| Social OG | HERO-03 作为候选 | 需独立检查比例、裁切及文本覆盖再交付 |
| 其他文章 | 不变 | 不要替换加拿大稳定币政策文章的封面 |

## 给 Codex / 工程的具体实现约束

1. **下载指定原图，而不是 Unsplash 搜索结果或相似图片**。以 Photo ID `4JC8L1Qizvs` 及作品页的摄影师 Rahul Gangan 交叉确认，保留原图来源和许可证记录。
2. 下载后放入本文 shared 资产目录，建议逻辑名称 `airwallex-alta-hero-03`；实际扩展名、物理路径、像素尺寸、文件 SHA 在下载完成后记录，不得编造。
3. 对 article card 建议 16:9 横向裁切；优先保留城市天际线和蓝天。不要切成从楼底仰拍单楼，也不要让主体被标题或绿色蒙层遮挡。
4. ZH/EN 复用无字图片。标题/摘要由页面文本承载，保持 SEO、可访问性与布局响应性。
5. 建议 alt：中文“蓝天下的城市商务区天际线，用于跨境支付行业分析封面”；英文“City business skyline beneath a blue sky, illustrating a cross-border payments industry analysis.”
6. 在真实页面上验收 desktop、mobile 360/375/390/414px：裁切、质量、亮度、上下文字间距、首屏布局、CLS、无意外溢出。
7. 不得修改已批准中文正文与英文正文事实，不得因为封面更换改动其他文章图片。

## 已拒绝旧素材（不再进入工程）

- **HERO-01：** Mike Hindle｜Unsplash 建筑仰拍，Photo ID `TCCBk_tk3hE`。负责人认为与加拿大文章过于接近；REJECTED。
- **HERO-02：** Kashish Lamba｜Unsplash 蓝色光纤，Photo ID `DGwunSOMMbk`。负责人要求与文章标题更相关、更有商业与天空元素；REJECTED。

## 实际操作及未完成项

- 已核对选定作品页面与 Unsplash License；选材决策已锁定。
- 本次环境尝试通过 Unsplash 页面/下载接口获取原图，但网络获取失败；**没有原图文件入库**，不能声明物理图片已替换、素材 QA 已通过或官网已部署。
- GitHub 现有 yipex-website 仓库检索未找到该文章标题/旧 HERO-02 的已上线引用；因此目前替换的是文章交付包中的正式图片指定。等本文进入官网实现阶段，严格依照上述唯一选择放置。

**用户批准封面选择 ≠ 图片入库完成 ≠ 官方发布授权。**
