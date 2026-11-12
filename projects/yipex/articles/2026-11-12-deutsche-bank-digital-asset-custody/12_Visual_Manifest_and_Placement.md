# Stage 11–12｜视觉素材清单与双语映射

状态：SOURCE_SELECTED / DERIVATIVES_PENDING / NOT_DEPLOYED

## 1. Source & License

源图 SRC-DB-01 = Masood Aslami / Pexels #19335816
- Source：https://www.pexels.com/photo/deutsche-bank-in-frankfurt-am-main-19335816/
- License：https://www.pexels.com/legal-pages/license/
- Direct photo：https://images.pexels.com/photos/19335816/pexels-photo-19335816.jpeg
- 许可条件：网站/博客商业使用允许，可裁切，勿暗示摄影对象或品牌对 YiPex 认可/背书。

## 2. 交给官网 Agent 的目标文件路径（当前尚未存在）

HERO-DB-01：
public/assets/deutsche-bank-digital-asset-custody-stablecoin/deutsche-bank-twin-towers-hero.jpg
1800×1013，适用于中文与英文文章首屏、资源卡片。

OG-DB-01：
public/assets/deutsche-bank-digital-asset-custody-stablecoin/og-1200x630.jpg
1200×630，适用于两语各自 og:image 与分享卡片。

MOBILE-DB-01（条件式）：
public/assets/deutsche-bank-digital-asset-custody-stablecoin/deutsche-bank-twin-towers-mobile.jpg
960×1200，仅双塔在手机显示被错误截断时生成。以上都是同一张许可原图的裁切，不是新增选图。

## 3. Material Placement Map

中文：/zh/resources/blog/deutsche-bank-digital-asset-custody-stablecoin/
- Hero/OG：HERO-DB-01 / OG-DB-01
- alt：法兰克福德意志银行双塔实景摄影，用于介绍其机构数字资产托管业务的行业观察文章
- credit：摄影：Masood Aslami / Pexels。法兰克福德意志银行双塔实景；仅为新闻场景配图，不代表 YiPex 与德意志银行存在合作或获得其背书。

英文：/resources/blog/deutsche-bank-digital-asset-custody-stablecoin/
- Hero/OG：HERO-DB-01 / OG-DB-01
- alt：Editorial photograph of Deutsche Bank's twin towers in Frankfurt, illustrating an article on institutional digital-asset custody
- credit：Photo: Masood Aslami / Pexels. Editorial imagery of Deutsche Bank's Frankfurt towers; it does not indicate a partnership with or endorsement of YiPex.

无文字的照片在 ZH/EN 两语共享；alt 和 credit 必须本地化。使用现有文章 hero/credit 字段和版式，不造新视觉系统。

## 4. 封面与内容关联

- 双语 H1、6 个 H2、正文、文末五条来源，以 01_Approved_Article_ZH.md 和 02_Article_EN_V1_LOCALIZED.md 为准。
- 中英 Title/Meta/OG 文案从 08_SEO_GEO_ZH.md 与 09_SEO_GEO_EN.md 读取，注意 SEO Title ≠ 可见 H1。
- 封面不代表德意志银行的产品 UI，不代表 YiPex 托管能力、合作网络、资金安全保障或储备资产。
- 正文不新增未经批准图表或视觉数据，避免将公司未确认事实视觉化。

File Gate：源码文件尚未下载到本次 GitHub 文档仓库，不能把产物路径当成已经提交的真实资源。工程端下载、导出、提交后才有文件 QA。