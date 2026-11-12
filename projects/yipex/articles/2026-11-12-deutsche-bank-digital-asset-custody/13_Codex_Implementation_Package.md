# 执行任务｜德意志银行 DAC 新闻文章双语官网落地

日期：2026-11-12
指派角色：Engineering Implementation Agent（Codex / WorkBuddy 均可）
目标：按冻结的双语正文、SEO 与唯一封面，将这篇文章准确实现到现有 yipex-website 源码；完成构建和 QA，提交 GitHub；不生产部署。

## 开工核对

上下文仓库：xuejh9-png/my-ai-context
权威文章目录：projects/yipex/articles/2026-11-12-deutsche-bank-digital-asset-custody/
工程仓库：xuejh9-png/yipex-website

交接时读取：
Context Hub main = abbb6624abcb78fc2bdb1f91452c058fe6a4ab99（本次文档提交后会变化）
Website main = 01258f43b829566383879d2cdf0cdaebd5eb6efd

开工先 git fetch 并检查最新远端 SHA、现有工作树与其他 Agent 变更，避免覆盖；按网站 AGENTS.md 与 Context Hub SYNC_PROTOCOL.md 执行。没有源码本地访问时报告 BLOCKED，不能冒充已经实现。

## 不可改的内容输入

- 01_Approved_Article_ZH.md：已批准中文 V1.1，事实、段落、6 个 H2、引用 [1]–[5]、原 H1 全部保持。
- 02_Article_EN_V1_LOCALIZED.md：正式英文稿，不自行直译或改写。
- 06_Bilingual_Content_QA.md 和 07_Bilingual_Terminology_Glossary.md：跨语义验收。
- 08_SEO_GEO_ZH.md、09_SEO_GEO_EN.md、10_SEO_GEO_QA.md：SEO/GEO 元信息和验收。
- 11_Cover_Selection_and_Rights_QA.md、12_Visual_Manifest_and_Placement.md：本轮已冻结唯一封面与 ZH/EN 映射。
- 02_Evidence_Pack.md：事实与口径边界。YiPex 公开仅 USDC，不扩展自身产品 Claims。

## A. 图片：直接执行，不再让 Agent 重新选图

1. 从 Pexels #19335816 下载 Masood Aslami 的德意志银行法兰克福双塔照片；验 HTTP、JPEG 文件签名、分辨率、水印与画质。不得使用不明来源的缩略图/银行官网广告配图/AI 图。
2. 按 12 号清单生成 1800×1013 Hero、1200×630 OG；360–414px 主体被切断时再导出同源 mobile crop。
3. 中英文共享照片，不叠加图片内文本；按语言配置各自 alt/credit。引用作品页、许可页，禁止视觉上暗示德银为 YiPex 合作银行。
4. 把真实 JPG/WebP 二进制提交 yipex-website 的指定 public/assets 路径；若图片下载失败，报告具体阻断，不擅自替换素材。

## B. 文章与 SEO：准确实现

1. 在当前唯一官网仓库新增单一双语 Insights / blog 文章，建议 slug deutsche-bank-digital-asset-custody-stablecoin。先核对实际路由冲突。参考已有 src/content/canada-stablecoin-bank-subsidiary-article.mjs、euro-stablecoin-qivalis-article.mjs，复用现有资源页注册、模板和渲染，不单独新建整套网站。
2. 中文 Title tag：德意志银行上线数字资产托管：企业如何看稳定币风险？｜YiPex
3. 英文 Title tag：Deutsche Bank Digital Asset Custody: Stablecoins & Risks | YiPex
4. H1 分别从两份 Approved 正文读取，**不换成上面 SEO Title**；6 个 H2 与全部段落、来源、免责声明要实际保留。不要重写摘要、补 FAQ、编造案例或截短长文。
5. 中文 route /zh/resources/blog/deutsche-bank-digital-asset-custody-stablecoin/；英文 route /resources/blog/deutsche-bank-digital-asset-custody-stablecoin/。按现有生成器实现两个 200 页面、自指 canonical、双方 hreflang、sitemap、Article/BlogPosting Schema、来源超链、OG 图与真实尺寸；发布日从真实上线时间确定，勿把研究日当成页面发布日期。
6. 两语 Meta descriptions 与 OG titles / descriptions 必须从 08 和 09 文档取精确值，不直接翻译。既有站内资源卡片/相关新闻入口可接入；正文不能因为追求 SEO 添加新事实。
7. 不改 Lead Intake 接口、public/assets/config.js、表单字段、CRM、部署设置。CTA 保持原文章业务含义，不新增德银开户、托管服务或 YiPex 安全保证。

## C. 自检和交接

1. 逐段比对中英稿，输出 H1/H2 顺序、正文长度与五条来源 URL 的对照证据；校验页面实际标题标签不是 H1。
2. 运行 npm run build、npm run verify 和站点现行的内容/SEO 检查；若命令在当前环境不可运行，原样记录错误，不写虚假 PASS。
3. 浏览器 QA 至少 ZH/EN × 1440/360/375/390/414px，检查双塔裁切、文字断行、图片 CLS、来源超链、CTA、导航、横向溢出、内链与 schema。实际核验 og:image 图片资源可读、双语路由 200、canonical/hreflang 与 sitemap。
4. 按已有权限提交并推送源码；检查差异不覆盖其他 Agent。追加 handoff：输入 SHA、网站新 commit SHA、真实运行命令与输出、截图路径、遗留风险、回滚步骤。网站 SHA 未产生前写 NOT_YET_CREATED。
5. **本轮不执行生产部署**。上传源码不等于官网上线；如需生产发布必须另走负责人正式授权。

只有实际取得图片、产物、运行结果、浏览器截图后，才能把相关 Gate 改为 PASS。