# YiPex 官网文章实施任务书｜SoFiUSD × Polygon｜2026-11-16

> **LATEST OWNER VISUAL REQUIREMENT · 2026-11-16 · OVERRIDES ANY OLD COVER DESCRIPTION BELOW:** This article must NOT reuse any previously used imagery. New selected source only: Rafael Rodrigues, Pexels #36652829, https://www.pexels.com/photo/cargo-containers-at-busy-shipping-port-36652829/. Original photo has NOT been downloaded into this package. Engineer must download, compare against existing/deployed assets and prior cover sources (including recrops), produce responsive/OG variants, verify commercial use/license and trademark/endorsement implications. Previously used import-export images or container-port.jpg are strictly prohibited; if new source is unavailable, seek another original licensed photo with owner-visible evidence, never fall back to old images. See `15_NEW_COVER_SOURCE_AND_DEDUP.md`.

**任务性质**：在现有 `xuejh9-png/yipex-website` 内增量实现一篇中英文官网文章，**不是重新设计官网、不是新建产品、不是自动获准部署**。中文源正文已于 2026-11-16 获负责人批准；英文为源正文约束下的专业本地化，已完成静态主张对照。**当前工程与浏览器 QA 尚未完成，正式生产发布禁止预先声明成功。**

## 1. 先读最新上下文（别只依赖这份任务书）

- `xuejh9-png/my-ai-context/projects/yipex/DECISIONS.md`：尤其 D-074（仅展示 USDC）、D-010（英文根路径/中文 `/zh/`）、D-014 与 D-071 的不同发布授权范围、D-050（内容与实现分离）。
- `xuejh9-png/my-ai-context/SYNC_PROTOCOL.md`：SHA、测试、可回滚、只记录真实结果。
- `xuejh9-png/my-ai-context/projects/yipex/brand/`：实际官网视觉资产、Logo、色值与字体，禁止创造平行 VI。
- 当前 `yipex-website` 的 `src/pages.mjs`, `src/content/*article*.mjs`, `src/styles/*`, `scripts/build.mjs`, `scripts/check-public-content.mjs`, `ASSET_SOURCES.md`；以最新仓库版本为准，不根据旧截图硬改。
- 本交接包 `01`（批准源）、`02`（EN 本地化）、`03–05`（双语 SEO/术语）、`06–09`（素材/授权/位置/视觉）、`10/11`（只去除内部编辑语句的**公开渲染候选**）、`12`（静态 QA）。

## 2. Primary Objective

新增文章：**银行自己都发行稳定币了，为什么还需要支付中台？**

- 中文 H1 不可更改；英文 H1 为 `Banks Are Issuing Stablecoins. Why Would Businesses Still Need a Payment Orchestration Provider?`
- 中文 `10_Publication_Render_ZH_CANDIDATE.md`、英文 `11_Publication_Render_EN_CANDIDATE.md` 是**拟渲染的唯一输入**。源稿/参考引用/图文位置必须保持一致；工程不得自行改写、概括、缩水、生成新业务承诺。
- 在已有文章模板上注册一个新的 URL/slug，遵循 root EN + `/zh/` 的约定，不另起 `/en/`。
- 文章应保持 B2B fintech 编辑式排版，可信、可读、移动端正确重排。

## 3. 本轮允许修改的最小范围

- 新增文章内容模块/相应语言字段或按当前架构复用现成文章组件。
- `src/pages.mjs` 的精确路由注册、文章资源索引/相关文章入口，必要的 CSS **仅局部追加**。
- 把以下新增 SVG 放入有版本控制的公开资源目录：`assets/zh/workflow_zh_desktop.svg`, `assets/zh/workflow_zh_mobile.svg`, `assets/en/workflow_en_desktop.svg`, `assets/en/workflow_en_mobile.svg`。按当前 public 资产策略处理内容哈希路径与缓存。
- Hero **必须是未经使用的新图片**：Rafael Rodrigues／Pexels #36652829（https://www.pexels.com/photo/cargo-containers-at-busy-shipping-port-36652829/）。下载原图、检查独一性、授权和标志，输出移动端与 OG 变体。禁止复用此前的官网图片、老封面或同原图改名/调色/裁切版本。
- 不允许修改 CRM、后台、表单字段契约、云部署配置、决策记录、品牌 Logo、全站基础布局或其它文章。

## 4. 完整双语实施细节

- New route proposed: `resources/insights/bank-issued-stablecoins-payment-orchestration-sofiusd-polygon`；若发现同 slug 冲突，记录并选择最小兼容变更，不能覆盖历史 URL。
- EN canonical: `https://yipex.tech/resources/insights/bank-issued-stablecoins-payment-orchestration-sofiusd-polygon/`。
- ZH canonical: `https://yipex.tech/zh/resources/insights/bank-issued-stablecoins-payment-orchestration-sofiusd-polygon/`。
- `hreflang`: `en`、`zh-CN`、`x-default` 按已有构建器生成，确保互指；不要交叉 canonical。
- SEO title/meta/OG 一律按对应 `03/04` 文件分别处理，不能逐句翻译。
- 作者和发布日期实际填写；不得把稿件创建日期冒充发布日期。
- Article/BlogPosting + Breadcrumb schema 与可见内容一致；**不要新增没有页面可见 FAQ 的 FAQPage Schema**。
- 引用 [1]–[9] 保留、可点击、可访问；引用区不要泄漏任何“内部审稿、待批准、版本号、附件目录”字样。
- CTA 指向当前语言 `/contact/`，沿用已有 `articleLeadCta` 或同等可验证机制，传 `source_slug`、`source_title`、`content_type`, `cta_position` 等已有字段，**禁止自行改表单字段/来源规则**。
- 两种公开渲染候选仅对头部编辑状态、页尾参考资料标题与单句“负责人确认后发布”进行了**有日志的 editorial exclusion**，见 `10A_Publication_Exclusion_Log.md`；不得用此名义改写其它句子。
- D-074 是**最终构建扫描硬门槛**；既有站点的历史文章、表单、图片和 metadata 也在范围内。如果既有源稿含不允许公开的词，应记录真实位置/数目与本次文章无关的既存缺陷，不能“为了过 Gate”直接改动其余站点或跳过检查；应停在可报告状态。

## 5. Visual implementation & responsiveness

- 封面采用新的 Pexels #36652829 原始摄影，尚无本地图片文件。必须下载并检查 SHA/近似图像重复、分辨率、主体裁切、商标与 OG 展示；不得偷换旧图，未完成则记 PENDING。
- 機制图仅使用四个已冻结 SVG；`zh/en` 不交叉；桌面/手机各自用对应版本。
- 图示位于第二章三问之后、五个业务环节之前；提供可访问性 alt/figcaption，强调这是**通用业务机制示意**，不是 YiPex 实际使用某条受监管支付通道的保证。
- 真实 360/375/390/414px，必要时 768px，桌面 ≥1280px，分别测试 ZH 与 EN。多列结构在窄屏正确重排，不可 `transform: scale()` 硬缩、不用极小字号或临时 CSS 堆修补；关注长标题、长英文术语、表单与 SVG 可读性。
- 文章的真实链接、图像载入、CTA、Anchor、Source citation、复制链接、语言切换均须验收；不加无目的的装饰图。

## 6. QA 工作流（必须执行，不是列清单就算通过）

1. Audit latest remote state/branch/dirty worktree and tracked files. 对可能由内容工作台发布、但不在 Git 的现有文章先确认来源，不盲目覆盖。
2. Implement minimal changes and produce exact file list/diff. Confirm the article source and numerics retain all key boundaries: >$25bn projected annualized **card-program**, not settled volume; 48 US states, 37 licenses and 11 exemptions; BIS $10k and IMF $200 are not applied to $100k trade example; bank settlement distinct from cross-border supplier payouts; no inferred SoFi/Polygon cooperation with YiPex.
3. Run existing build and tests, including `scripts/check-public-content.mjs`; record actual command/exit/output. New article ZH/EN prohibited terms should be zero; run overall public build gate as required. **Do not delete/disable tests or weaken regex gates.**
4. Run **real browser QA** (not HTML parse) on desktop and fixed 360/375/390/414px sizes for ZH and EN; inspect DOM structure, image/asset visibility, clipping, console errors, CTA/click path; attach truthful screenshots or QA logs if supported.
5. Cross-language QA: same 6 major sections and all [1]–[9] references; verify all numbers and unit scopes and no textual drift.
6. Publish a **test preview only** if environment/authority allows. Distinguish successfully built, preview available and production deployed. Do not mark production live on the basis of a Git commit or local `dist/`.
7. **Formal production**: this standalone editorial package has not been confirmed as a D-071 YiPex Workbench-approved automatic-deployment job. Follow the current applicable approval path: user approval of Chinese text is not blanket permission for new cloud deployment or unrelated fixes. Obtain required preview/production authorization if D-071 scope is not established.
8. When complete, append an accurately evidenced handoff with source SHA, build/test SHA, test command and result, screenshots / viewport coverage, open risks, rollback. No strong push/reset.

## 7. Stop conditions

- Any claim or business capability would need to be invented or adjusted to make article work;
- D-074 final public build gate fails in an area that is outside this article's authorized scope;
- source/asset license cannot be established or current image is unusable;
- missing real browser/mobile QA;
- unpublished source files or another Agent's changes are detected and overlap;
- deployment approval/credentials not within current scope.

Report as `READY_FOR_REVIEW` or `BLOCKED_WITH_EVIDENCE`; do **not** claim `PUBLISHED` or `VERIFIED` without release evidence.