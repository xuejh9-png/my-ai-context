# Stage 11｜Visual QA、ZH/EN Material Placement Map 与 Release Gate

> 时间：2026-11-12。状态：`ASSET_SOURCE_QA_PASSED / BINARY_IN_GITHUB / LANGUAGE_MAPPING_FROZEN / BROWSER_MOBILE_QA_NOT_RUN / NOT_DEPLOYED`

## A. 双语映射（无需再让工程选择图片）

| 位置 | ZH 路由 | EN 路由 | 共享资产 | 说明 |
| --- | --- | --- | --- | --- |
| Blog/Insights Hero | `/zh/resources/blog/mega-ai-inference-capacity-market/` | `/resources/blog/mega-ai-inference-capacity-market/` | `assets/shared/server-racks-hero.jpg` | 在 H1/摘要/日期之后、正文之前；没有叠加文字 |
| Insights 首页列表卡/关联阅读卡 | `/zh/resources/blog/` | `/resources/blog/` | 同上 | 用现有 cardFit cover，注意裁切和栏目文案分语言 |
| Open Graph / Twitter preview | 同上 | 同上 | `assets/shared/og-1200x630.jpg` | 1200×630；SEO Title/Description 各语言独立 |
| 正文解释图 | — | — | **无** | 未批准 MEGA 交易机制图或假想 UI |

**正式工程目标资产目录（在唯一网站仓库内）**：
- `yipex-website/public/assets/mega-ai-inference-capacity-market/server-racks-hero.jpg`
- `yipex-website/public/assets/mega-ai-inference-capacity-market/og-1200x630.jpg`

Context Hub 已在 `projects/yipex/articles/2026-11-12-mega-ai-inference-market/assets/shared/` 存放同名源文件；**这是内容资产库，不是网站生产路径**。工程执行者复制文件后对比 Git blob SHA / 图片尺寸，不能继续引用另一篇文章的图片 URL 以掩盖重复素材。

## B. 静态 Visual QA（实际有证据的结果）

1. 官方 Pexels 页面已核对摄影师、ID、免费许可证入口，商用使用允许但第三方权益需留意：PASS。
2. Hero 与 OG 都已作为 GitHub **真实二进制**提交，不是 Markdown 图片链接冒充图片：PASS。
3. 原图与 OG 内容均打开检查：数据中心机架场景真实、无文字叠层，适用于无语言依赖共享资产：PASS。
4. 两张图与官网原始素材 SHA 完全一致；尺寸依据原站内内容记录（1800×1013 / 1200×630）：PASS。
5. 中文/英文 alt 与摄影者来源提示已各自冻结：PASS。
6. 复用旧文章同源摄影：**已知编辑性不足**，不影响实拍真实性/授权；如需唯一封面必须另开资产替换审批，不能 silent swap。

## C. 浏览器与响应式检查（尚待工程执行，不虚报通过）

- **尚未执行** HTML 真实构建、Open Graph 抓取、1440px Desktop、768px Tablet、360/375/390/414px Mobile 的真实页面检查；
- 必测：H1 不截断、Intro 摘要不压图、英文长词重排、目录导航、中英对应、图片 object-fit 不异常、摄影者 credit 与来源链接可点击、参考文献 7 条来源可达、页面无横向溢出；
- Canonical 自指、hreflang reciprocal、OG 不含错语言，robots/sitemap 正常；
- 如果使用通用 `insightArticlePage`，注意模板默认在侧边和文末调用 `articleLeadCta` 且访问 `a.cta`；本篇已批准内容**没有商业 CTA**，工程必须为此篇安全地禁用自动商业表单 CTA（只影响本篇），否则与内容目标和现行事实边界冲突。
- **不能用 CSS 全局缩放**解决移动端，按 VI 的 Reflow 标准对齐。

## D. QA / 发布阶段边界

`EDITORIAL_CONTENT`: APPROVED_ZH / EN_QA_PASS  
`SEO_GEO_PROPOSAL`: PREPARED  
`COVER_SOURCE_RIGHTS`: PASS  
`COVER_BINARY_GITHUB`: PASS  
`VISUAL_QA_STATIC`: PASS  
`VISUAL_QA_BROWSER`: NOT_RUN  
`ENGINEERING_IMPLEMENTATION`: NOT_STARTED  
`PRODUCTION_DEPLOYMENT`: NOT_DEPLOYED

本交接允许工程安装本次文章资源、配置路由及做自测的**候选实现**，但不自动授权发布生产。正式发布前须经项目现行审批、构建和双语浏览器验收，不得以静态图片 QA 代替页面端到端完成。
