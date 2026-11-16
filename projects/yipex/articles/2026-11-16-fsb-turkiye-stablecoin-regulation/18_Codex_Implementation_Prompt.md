# Codex / Engineering Implementation Task｜FSB Türkiye 双语洞察（可直接交接）

**工作目标：**在既有 `xuejh9-png/yipex-website` V7.3 体系中新增一篇中文/英文对应的监管洞察文章，完全复用已批准正文与SEO/GEO，获取并落盘一张**此前未用过的**CC0实拍封面，完成可检查的代码与构建结果。**本任务只授权 GitHub 受控工程实现与测试，不代表 S3/CloudFront 正式生产发布许可。**

## 0. 开工检查（必须执行）

1. `git status`、当前branch、远端HEAD、未提交修改、在途PR与最近handoff；不得覆盖其他Agent工作、不得强推。
2. 先阅读本仓库 `AGENTS.md`，并核对 `src/pages.mjs`、`src/content/resources.mjs`、`scripts/build.mjs`、`scripts/check-public-content.mjs`、相近已上线双语洞察内容模块的当前状态。勿使用旧归档版本。
3. 读取完整 Context Hub 文章目录：`https://github.com/xuejh9-png/my-ai-context/tree/main/projects/yipex/articles/2026-11-16-fsb-turkiye-stablecoin-regulation`。其下以[发布入口](./20_Publishing_Entry.md)为状态权威；如果文件与此 Prompt 冲突，保留差异并报告，不擅自融合新事实。
4. 已批准中文正文：[`04_Article_ZH_V2_EDITORIAL.md`](./04_Article_ZH_V2_EDITORIAL.md)；**固定 blob SHA `61d71c4f8e91a3718cbe28e7b511874e52397775`**。注意其头部仍留存批准前的编辑元数据，这是历史痕迹，**不是可公开显示的正文内容**。
5. 英文稿：[`08_Article_EN_V1_LOCALIZED.md`](./08_Article_EN_V1_LOCALIZED.md)；**固定 blob SHA `1a830e40bc4c47867cde8430d3ea829db4d9fbb3`**；状态 `BILINGUAL_CONTENT_QA_PASS`。
6. 语言发布层只读取[`10_SEO_GEO_ZH.md`](./10_SEO_GEO_ZH.md)和[`11_SEO_GEO_EN.md`](./11_SEO_GEO_EN.md)；其他审稿历史不当作新事实。
7. 照片唯一来源：[`13_Visual_Routing_Decision.md`](./13_Visual_Routing_Decision.md)、[`14_Source_License_Manifest.md`](./14_Source_License_Manifest.md)、[`15_Material_Placement_Map.md`](./15_Material_Placement_Map.md)。图片尚未落盘是**明确的待完成工程步骤**，不是允许另找图库的理由。

## 1. First step — 新封面下载、去重与实测

- **不要复用任何网站已用封面**；不要沿用 `container-port.jpg`、`deutsche-bank-towers-hero.jpg`、`city-skyline-hero.jpg` 等其他文章资产，也不要以旧站文件夹随便挑一张替代。
- 运行 [`17_stage_new_cover.py`](./17_stage_new_cover.py)，路径为 `--website-root <yipex-website>`，只在隔离工作树执行；它从Wikimedia Commons确切源图下载、校验3301×1595、遍历网站图片找完全相同与近似重复、生成1200×630 OG JPEG、1600×840 hero WebP、800×450 卡图 WebP。
- 原图和来源hash JSON保留于网站仓库 `docs/editorial/fsb-turkiye-stablecoin-regulation-2026/`，仅衍生封面存在 `public/assets/fsb-turkiye-stablecoin-regulation-2026/`。**不要把来源原始3.59MB高清图塞进每次构建的静态public目录。**
- 任何下载失败、重复素材提示、尺寸差异、视觉裁切不合格：中止此项，报告原始错误与证据，**不准随机换图**。
- 在提交前肉眼检查3张图片及最终双语页面里的显示，不把脚本产生的 `STAGED` 误报 `APPROVED`。
- CC0声明：<https://commons.wikimedia.org/wiki/File:Historical_peninsula_and_modern_skyline_of_Istanbul.jpg>；<https://creativecommons.org/publicdomain/zero/1.0/>。Hunanuk为作者；可选署名“Photo: Hunanuk / Wikimedia Commons (CC0)”。画面仅为伊斯坦布尔地理语境。

## 2. Bilingual content implementation — 只做准确实现

- 复用当前可运行`src/content/<slug>-article.mjs`模块、现成 `src/pages.mjs` 文章渲染模式、`src/content/resources.mjs`分类；**不是**新建独立CMS/Blog、重构全站或新开平行版本。
- 分类是 `blog`（UI显示“洞察文章 / Insights”）。共用语义slug：`fsb-turkiye-stablecoin-regulation-2026`。
- 预期英文 `/resources/blog/fsb-turkiye-stablecoin-regulation-2026/`；中文 `/zh/resources/blog/fsb-turkiye-stablecoin-regulation-2026/`。开工先查不存在路径冲突。
- 中文 H1 + 完整正文、六个大节、四问FAQ、五个一手来源、免责声明逐字准确；英文同理。保留强调粗体、法条、日期、市场数字与“企业核验五问”；所有引用[1]—[5]必须有可访问链接。**不得显示内部审核状态、blob SHA、Agent handoff/备注**。
- 中文正文与已批准中文原版对比；英文正文与英文固定版对比（可以按规范化空白、引用Markdown渲染等价）。任何实质语义、数字或免责声明差异都阻断。不可为了SEO擅改正文。
- 文章没有土耳其业务推广CTA。可以使用当前站点导航、真实相关阅读，但不得插入土耳其支付解决方案、牌照、客户或可用国家的宣称。

## 3. SEO/GEO & technical metadata

- 采用中文/英文**各自**Title Tag、Meta、OG，而不是H1互相翻译。具体文案以`10`/`11`为准。
- 同一真实route分别生成 self-canonical、双向 `hreflang=en` / `zh-CN`、`x-default`和站点 sitemap 两条 URL；复用现有`scripts/build.mjs`逻辑。
- 文章 schema `Article/BlogPosting`、`BreadcrumbList`与页面实际标题、日期、分类、图片真实 URL 一致；正式首发日期须按实际发布操作记录，不能用“2026-11-16草稿日期”冒充上线日期。
- FAQ保留可见内容，但普通商业网站不靠FAQ rich results做指标；若站点默认为FAQPage schema，确保只用可见/批准的原文问答，不能写出新的土耳其监管结论。
- OG源图必须为**站点自己的**真实资产 `/assets/fsb-turkiye-stablecoin-regulation-2026/istanbul-skyline-og.jpg`，不能热链Commons或指向不存在的路径。首页导航链接、卡片缩略图与Article ImageObject按真实路径映射。
- ALT：ZH“伊斯坦布尔海峡沿岸历史城区与现代城市天际线的航拍实景”；EN“Aerial photograph of Istanbul's historic peninsula and modern skyline”。
- 不加入真实没有的YiPex Turkish licence/corridor/merchant payment claim；不将“电子货币可能涉及支付路径”写成“本地稳定币支付完全解禁”。
- 官网D-074约束：最终所有公开构建产物应遵守官网禁止特定稳定币品牌的检查，不得为了回答新闻问题加入禁止公开品牌。

## 4. Visual & Mobile implementation

- 同一无字图片供ZH/EN使用，无需复刻不同语言图片。Hero WebP 1600×840、卡图WebP 800×450、OG JPEG 1200×630。
- 只允许图片区域 `object-fit: cover`，不要对正文整体 `transform:scale()`；避免覆盖标题、浮层遮挡画面。检查 `width/height` 防止CLS。
- ZH/EN均要人工检查桌面及至少 **360/375/390/414px**，主要关注：H1换行、目录可读、英文长词、两种页面图片裁切、列表/FAQ、来源超长URL换行、CTA/页脚不溢出。
- 确认Wikimedia照片不包含第三方水印、政府或金融机构标志构成未经授权的背书，不额外加政策文案图层。

## 5. 验收、GitHub交付与边界

1. 用实际网站脚本 `node scripts/build.mjs` 和项目既有测试完成全量构建/回归、公开内容扫描，记录完整命令/输出。
2. 校验源中文/英文SHA、页面输出文本、各语言title/meta/canonical/hreflang、图片真实存在/尺寸/响应状态、sitemap、Schema，以及FAQ可见一致；英文/中文浏览器QA和 360/375/390/414px 截图。**未运行写NOT VERIFIED，不得写PASS**。
3. 回归检查**其他文章封面和现有路由**：特别是旧city-skyline、deutsche-bank、container-ship等视觉不被本轮替换或破坏。
4. 在取得此任务范围内GitHub写入授权后，小步 `git commit` 和普通 `git push`（不得force、不得覆盖别人工作），记录commit SHA。只提交本篇新增/必要索引/资产/所需局部构建结果与证据。做完在 Context Hub新增handoff（真实Git SHA、命令和结果、遗留风险、回滚步骤）。
5. **不要发布S3/CloudFront生产**。本任务的“方便我发布”授权的是GitHub完备交付，不自动等同正式上线点头。需要正式生产发布时按照该环境现有审批与可回滚流程执行。

### 通过标准

`VISUAL_QA_PASS + ZH_EN_PARITY_PASS + BUILD_PASS + BROWSER_QA_PASS + MOBILE_360_375_390_414_PASS + ASSETS_COMMITTED + ROUTE_READY`，且官网未部署。上述任一缺失则标记 `NOT_READY_FOR_RELEASE` 并列证据。不能因为GitHub有Markdown和脚本就宣称“页面可直接上线”。
