# Stage 10｜Visual Need & Routing — FSB Türkiye

Date: 2026-11-16 · State: `VISUAL_SOURCE_SELECTED / BINARY_NOT_STAGED / VISUAL_QA_PENDING / NOT_DEPLOYED`.

## Reading purpose and minimum sufficient visual

- **Decision:** one authentic country-context photograph as the article hero, resource-card thumbnail and (after actual file processing) OG image; **no article-body illustrations**. The article is an FSB policy/regulatory explanation, not a technical funds-flow explainer. Creating crypto coin artwork, a Turkish government logo, a fictional CASP licence, or diagrams purporting to show local payment corridors would introduce ambiguity rather than evidence.
- **Selected new photograph:** *Historical peninsula and modern skyline of Istanbul*, Wikimedia Commons. Source: https://commons.wikimedia.org/wiki/File:Historical_peninsula_and_modern_skyline_of_Istanbul.jpg. Photographer Hunanuk; CC0 1.0. 3301×1595; historic peninsula and modern skyline. A contextual geographic image, **not** the FSB/CMB/TCMB headquarters, not evidence of any policy, and not a YiPex operating location.
- **Why this photograph:** uniquely specific to Türkiye (unlike generic banking tower/city stock), high source resolution, landscape ratio ~2.07 usable for 16:9 framing, no visually dominant crypto brand or readable business claims, and the source gives explicit CC0 rights. No need to generate a replacement.
- **Language:** same image across `assets/shared/`; no embedded text, no temporary translated overlays. Chinese/English alt text differs; content never overlays in the file itself.
- **Visual exclusions:** no FSB logo on photo; no Turkish flag implying government approval; no stablecoin issuer logos; no Photoshop overlays showing nonexistent market mechanisms; no speculative chart using 17% transactions.

## Duplicate audit performed (qualified, not exhaustive)

Read existing `xuejh9-png/yipex-website` source module references in `src/content/*.mjs`, including:
- `mega-ai-inference-capacity-market/datacenter-blue-hero.webp`
- `deutsche-bank-digital-asset-custody-stablecoin/deutsche-bank-towers-hero.jpg`
- `cequire-100m-stablecoin-ai-rwa/dubai-financial-district-hero.jpg`
- `stablecoin-supply-contraction-business-payments/container-ship-topview-hero.jpg`
- `aave-morpho-onchain-credit-committed-liquidity/office-towers-hero.jpg`
- `airwallex-ceo-alta-blockchain/city-skyline-hero.jpg` (Rahul Gangan / Unsplash, different photographer and scene)
- `ai-code-trust-stablecoin-payment-moats/ai-integration-laptop-hero.jpg`
- `ai-model-proxy-stablecoin-payments/server-racks-hero.jpg`
- `euro-stablecoin-qivalis-cross-border-payments/frankfurt-financial-district-hero.jpg`
- `canada-stablecoin-bank-subsidiary-rules/toronto-financial-district-hero.jpg`
- `stablecoin-global-payroll/cover-01-shared-blog.webp`
- `stablecoin-payin-risk-review-background-audit-materials/pexels-8297225.jpeg`

**Result:** none references the selected Commons photo by title/author or corresponding asset filename. Current GitHub tool inspection did **not** download every live hero or compute perceptual hashes across the entire CDN. Therefore **`NO_KNOWN_REUSE`**, not “globally unique proven.” During implementation, compare fetched photo SHA256 (and perceptual hash if possible) against current article image inventory before committing; reject if actually reused.

## Placement/QA decision

- Use one crop family: article hero 1600×840 (~1.905:1), social OG 1200×630 (same crop); resource-card 800×450 (independent constrained crop if component needs it).
- Original source is 3301×1595 (~2.07:1), so center-crop to 1600×840 removes horizontal edges. Confirm main mosque/modern skyline stay visible and composition does not falsely center a financial building as if it were an FSB headquarters.
- Accessibility: ZH `伊斯坦布尔海峡沿岸历史城区与现代城市天际线的航拍实景`; EN `Aerial photograph of Istanbul's historic peninsula and modern skyline`. Do not use “FSB office,” “Turkish regulator headquarters,” or “YiPex operations” in alt.
- Inspect at desktop 16:9, card 16:9, OG 1.91:1, mobile 360/375/390/414. The final binary must actually be present in GitHub and build output before `VISUAL_QA_PASS`.
- Do not turn an external image source URL into a production hotlink. Download, verify, process once, and commit optimized binaries to `yipex-website/public/assets/<article-slug>/` via the implementation Agent.

## Status boundary

Original Commons page and CC0 license have been checked; **actual photo bytes, any crop/optimization, and responsive/browser preview have NOT been performed here**. See [Source & Rights](./14_Source_License_Manifest.md), [Placement Map](./15_Material_Placement_Map.md), and [asset staging instructions](./16_Cover_Asset_Staging.md). Do not mark fully approved asset or final OG URL before the files exist.
