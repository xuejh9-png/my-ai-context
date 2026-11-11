# Stage 12｜YiPex AI Proxy Article — Codex Implementation Package

**Task scope**: Implement an already user-approved, fully written bilingual editorial article in the current YiPex website. Use exactly one **externally sourced, license-checked real photographic cover**; do not invoke image generation. Finish actual browser and mobile QA before marking ready for deployment.

## 1. Approval and evidence

- 2026-11-11: YiPex business owner explicitly approved Chinese V1.1 and instructed proceeding by SOP, finding at least one real photo as a cover.
- The approval is **editorial approval of the Chinese article**, not certification that an independent re-review, legal review, English deployment, source image download or production tests have occurred.
- An independent review of V1 (04) found 1 blocker + 8 major issues. They were adjudicated and revised in V1.1 (05/06); targeted independent re-review of V1.1 remains pending. **Do not claim its result without evidence.**
- Site implementation is a separate executable workflow; this document does not mean a production deployment was authorized or run from ChatGPT.

## 2. Exact frozen inputs

Root folder:
`xuejh9-png/my-ai-context/projects/yipex/articles/2026-11-11-ai-proxy-stablecoin-payments/`

| Input | File | Meaning |
| --- | --- | --- |
| Chinese | `07_Approved_Article_ZH.md` | Full user-approved ZH source, 7 H2, conclusion, [1]–[3] |
| English | `08_Approved_Article_EN.md` | Complete English localization of the same approved claims |
| Chinese SEO | `09_SEO_GEO_ZH.md` | H1, title/meta, route, citations, metadata |
| English SEO | `10_SEO_GEO_EN.md` | Independently localized title/meta/intent |
| Terminology | `11_Bilingual_Terminology_Glossary.md` | Number, legal-claim and CTA locks |
| Visual decision | `12_Visual_Routing_Decision.md` | 1 actual photo Hero; no body art required |
| **Cover source + license** | **`13_Cover_Asset_Manifest.md`** | **Real Pexels photo #4508751; exact validated source download and local final path** |
| Rights | `14_Source_License_Manifest.md` | Report and photo sources, use restrictions |
| Placement | `15_Material_Placement_Map.md` | Route/locale/visual placement |
| Bilingual QA | `16_Bilingual_Content_QA.md` | Editorial parity, outstanding verification |
| Evidence | `02_Evidence_Pack.md` | External claims and public-language boundaries |
| Review | `04_Independent_Review_2nd.md`, `06_Editorial_Adjudication.md` | Prior review + nine-point fixes |

**Source of truth**: the approved content files above; do not use the earlier V1 as a newer source, do not rewrite or summarize body content, and do not add new products, licensing, timelines, case metrics or services.

## 3. Site implementation context (verified source paths as of 2026-11-11)

- Repository: `xuejh9-png/yipex-website`; branch `main` / existing V7.3 tree, **no parallel copy**.
- Read `AGENTS.md`, current repo `README.md`, and `docs/brand/YiPex_VI_Brand_Guidelines_V1.0.md` before coding.
- Current resource category: `blog` = 洞察文章/Insights (not `insights`). English root `/`, Chinese root `/zh/` (no `/en/`).
- Existing content modules: `src/content/canada-stablecoin-bank-subsidiary-article.mjs`, `src/content/euro-stablecoin-qivalis-article.mjs`. Existing renderer `src/pages.mjs`; existing resource config `src/content/resources.mjs`.
- Add one bilingual article module consistent with current articles and route mappings; no new framework or sidecar blog platform.
- New slug: `ai-model-proxy-stablecoin-payments`; intended routes:
  - `/zh/resources/blog/ai-model-proxy-stablecoin-payments/`
  - `/resources/blog/ai-model-proxy-stablecoin-payments/`
- Category page and existing cards should include the new article with the **same found photo**.
- Use current site URL construction and source-tracked CTA. No additional form or fake CRM writes.

## 4. Actual cover is a hard implementation requirement

1. **Download** the real, free-use Pexels photograph from verified link (see 13). No generated image and no screenshot of competitor content.
2. Store bytes locally as `public/assets/ai-model-proxy-stablecoin-payments/server-racks-hero.jpg`. Do not hotlink from Pexels in production; hotlinking is not equal to delivering the asset.
3. Verify JPEG decoding and size. Original is a 3:2 photo on source page; crop/resize with existing tooling for a stable widescreen Hero (>=1600 px width suggested) without distortion, preserving the data-center aisle.
4. Record downloaded file size, original source URL, final SHA-256 and image dimensions in the handoff.
5. Apply the same asset to ZH+EN Hero, Insights cards and OG. No brand or language text baked into the photo. Use accessible locale-specific ALT as locked in 13.
6. Verify 360/375/390/414 px image crops and object position in a real browser. Dark overlays are acceptable only if needed for readability; avoid a redesigned site layout.
7. Do not claim photo binary available in ChatGPT's GitHub repository now; its **source and rights are locked, actual download is pending**, to be completed by Codex/WorkBuddy.

## 5. Content/SEO/technical constraints

- Precisely reproduce all approved paragraphs and 7 H2 sections; source list [1]–[3] visible. No source [4] (internal news lead), no editorial status/comments displayed in HTML.
- `BlogPosting` + `BreadcrumbList` structured data. No `FAQPage` since the source article lacks independent visible FAQ.
- Ensure approved ZH and EN H1 are displayed, while custom SEO titles and meta descriptions follow 09/10.
- Self-canonical both routes; reciprocal `hreflang=zh-CN/en`; social `og:image` present; sitemap includes both pages; consistent dates.
- No other stablecoin brand except **USDC** in YiPex external content, following D-074; no CNY/HKD as YiPex public product claims in article visuals or metadata.
- Carefully preserve **100 sample, 40 services, majority among 40, 24,000 allegation, bank FX 2%–4.7%, fintech MTO $40–$60, and BIS causality**. Do not conflate issuer controls with the specific investigated AI services.
- Legal descriptions about export/capital controls are explicitly **attributed to Chainalysis / BIS**; text is not a finding of criminal liability.
- CTA remains informational and points to existing `contact` and real source-context tags, not an instantaneous onboarding or cost quote.
- Observe VI color and typography: #FAFCF8 warm white; #0D2119 deep brand night; #357E22 action; no lime small light-background text.

## 6. Workflow and verification

**Audit → Fetch assets → Implement → Build → HTML/metadata/asset QA → Real browser ZH+EN/mobile QA → Fix → Handoff**.

- Before editing: inspect actual current remote HEAD, working tree, any pending local changes/PR. Respect cross-agent anti-overwrite protocol.
- Build with documented site command `node scripts/build.mjs` (Node 20+); do not report it passed without real execution.
- Verify both URLs in static output, all 7 headings and source links, article body parity, correct cover bytes / responsive crops, no unauthorized brand, canonical / hreflang / OG / sitemap.
- Browser QA: at least desktop + 360/375/390/414px for **both ZH and EN**. Check long English H1, TOC, responsive reflow, overflow, asset readability, CTA, contact flow and console.
- Validate the image not just the source URL: opened actual local `.jpg`, OG/meta points to a locally hosted accessible resource, and original source + attribution manifest exists.
- Do not mark `VERIFIED` until the exact tests are run and committed source SHA identified. If test capability is missing, `NOT VERIFIED` and halt production.
- If current machine has authorized D-071 WorkBuddy publication flow, its action still requires an **approved content pack** meeting the above gates and real authenticated CLI execution; this handoff is not an instruction to bypass any failed gate. ChatGPT has not called WorkBuddy CLI.
- Do not auto-publish to social channels or invent web analytics outcomes.
- Maintain rollback ability via revert of this implementation commit, preserving the prior resource entries and image.

## 7. Expected output / responsibility

Codex/WorkBuddy should deliver:
1. Site source commit SHA, exact changed paths, source image file SHA-256/size/dimensions;
2. Real build/test commands and output, pass/fail IDs;
3. Actual desktop + mobile ZH/EN browser screenshots or recordings with viewports;
4. Exact pages/routes and confirmed local or preview URLs; deployed URL only if actually deployed and verified;
5. Independent review remaining status and any compliance/blockers;
6. Append-only handoff to `my-ai-context/projects/yipex/handoffs/` following `SYNC_PROTOCOL.md`, stating `NOT_DEPLOYED` if no deployment;
7. No silent changes to frozen article language.

**Do not conclude success merely because the Markdown files exist.**