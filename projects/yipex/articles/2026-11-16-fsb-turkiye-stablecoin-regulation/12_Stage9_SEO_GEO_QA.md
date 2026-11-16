# FSB Türkiye｜Stage 9 双语 SEO/GEO 检查与裁决

- 日期：2026-11-16
- 上一Gate：`ZH_SOURCE_APPROVED / EN_V1_LOCALIZED / BILINGUAL_CONTENT_QA_PASS`
- 中文批准原稿：`04_Article_ZH_V2_EDITORIAL.md`，blob `61d71c4f8e91a3718cbe28e7b511874e52397775`
- 英文批准内容（已完成双语QA的本地化）：`08_Article_EN_V1_LOCALIZED.md`，blob `1a830e40bc4c47867cde8430d3ea829db4d9fbb3`
- 本轮新增：[中文SEO/GEO](./10_SEO_GEO_ZH.md)，blob `dc645ac091915196e32a626fc6d1621fa54862b0`；[英文SEO/GEO](./11_SEO_GEO_EN.md)，blob `7873433caa2c106900073ac8a70b6e4a31ed9c92`
- 结论：**`SEO_GEO_BILINGUAL_PACKAGE_PREPARED / STATIC_QA_PASS / VISUAL_ASSET_PENDING / NOT_DEPLOYED`**。此状态不表示已真实上线或获得SEO效果。

## 实际完成

- 两个语言各自完成 Title/Meta/OG 文案、Search Intent/Query候选、证据等级、H1/H2/FAQ保留、结构化数据与GEO可引用内容、内链与CTA边界、canonical/hreflang/slug设计。
- 实际搜索观察：英文查询返回FSB官方报告/新闻稿、Reuters报道和行业法律指南等关联结果；中文查询的长尾搜索需求证据不足。**即使有相关网页，也不能推导搜索量、CTR、竞争度或转化率。**
- 因此中英关键词不写虚假搜索量。中方词组大部分为`H1 hypothesis`，英文已有主题相关`H2 SERP evidence`但**没有准确词组搜索量/目标地区排名**。不存在H3工具量、H4客户语言或H5自有Search Console/有效Lead数据。
- 正式路径建议与网站工程现状对齐：`resources/blog/fsb-turkiye-stablecoin-regulation-2026/`（英文）和`zh/resources/blog/fsb-turkiye-stablecoin-regulation-2026/`（中文）；**这是提案，不是已存在的URL**。
- 保留原文无文章内土耳其销售CTA的边界：只允许正文外的常规相关阅读和站点导航，不承诺YiPex土耳其通道、牌照或具体交易可做。
- FAQ保持可见，但不把普通商业网站FAQ rich result当作目标。现有网站有Article、Organization、Breadcrumb、canonical和双语hreflang基础，工程阶段按实际已批准视觉资产和页面内容填充。

## 实际静态 QA（19/19 PASS）

1. 两份发布包均指向批准的中文与英文内容blob。
2. 中文包严格保留全部8个H2，英文包严格保留全部8个H2。
3. 中文4个FAQ原问、英文4个FAQ原问均出现，不新造合规答案。
4. 中英文两套拟议绝对URL相互对称，双方明确标记**not live**。
5. 两份均有`NOT_DEPLOYED`和未审批视觉素材标记。
6. 两份均未包含项目当前禁止展示的特定稳定币品牌词。
7. 未编造已验证关键词搜索量或营销结果。
8. 无YiPex土耳其当地牌照/通道承诺。
9. 均给出canonical/hreflang/FAQ schema的实现边界。
10. 均引用Google官方多语言SEO说明与官网现有`resources/blog`分类。
11. SEO title与原有正式H1区分，保留已批准正文源SHA不变。

上面合并列举检查类别，共执行19个逐项布尔文本/内容检查，**19/19 PASS**。这不是Search Console实测、真实浏览器QA、审查法律现势或工程测试。

## 公开出处与技术现状

- FSB 2026-11-11官方公告： https://www.fsb.org/2026/11/fsb-recommends-turkiye-further-strengthens-its-regulatory-framework-for-crypto-assets-and-stablecoins/
- FSB报告页面： https://www.fsb.org/2026/11/peer-review-of-turkiye/
- Google多语言SEO： https://developers.google.com/search/docs/specialty/international/localized-versions
- Google FAQ rich result限制： https://developers.google.com/search/blog/2023/08/howto-faq-changes
- 官网仓库实际读取：`xuejh9-png/yipex-website` → `README.md`、`src/content/resources.mjs`、`src/pages.mjs`、`scripts/build.mjs`。官网源码未修改。
- 外部搜索、站点页面抓取只能证明当次返回的公开结果或页面内容，不能替代线上最终部署校验。部分搜索缓存的官网版本可能滞后；不要把搜索快照当作最新生产HTML验证结论。

## 后续 Gate（未开始）

下一阶段依 SOP 执行 **Visual Need & Routing**：
1. 判断阅读价值和是否需要图片；用户既往要求文章至少选择一张可用封面，优先检索真实、许可明确的相关图像或权威素材。
2. 完成来源/版权/裁切/语言/移动端QA，确定真实可用的封面/OG image；缺素材不能将Article.image或OG image假装已批准。
3. 再组装双语正文+双语SEO/GEO+批准视觉的工程包，才交给实际本地工程Agent实现。
4. 工程后必须执行双语浏览器QA及360/375/390/414px窄屏检查，未验则明确标记NOT VERIFIED；正式上线需要按当次既有授权范围与发布门槛执行。

**不包含：**视觉素材选择、版权验证、站点实现、搜索实际效果证明和生产部署。