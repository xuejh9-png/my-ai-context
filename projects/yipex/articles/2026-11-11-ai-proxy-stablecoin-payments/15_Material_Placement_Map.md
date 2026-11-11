# Bilingual Placement Map — Implementation Lock

## Route and copy

| Surface | zh-CN | en | Rule |
| --- | --- | --- | --- |
| Article body | `07_Approved_Article_ZH.md` | `08_Approved_Article_EN.md` | Full article, all 7 H2, conclusion and [1]–[3] reference links; do not summarize or rewrite |
| SEO metadata | `09_SEO_GEO_ZH.md` | `10_SEO_GEO_EN.md` | Do not machine-translate one locale's metadata |
| Hero image | `public/assets/ai-model-proxy-stablecoin-payments/server-racks-hero.jpg` | same | Asset must first be downloaded/optimized from verified Pexels source |
| Listing card image | same file | same file | `object-fit:cover`; no decorative placeholder substituted |
| OG / social image | same source | same source | May use optimized derived crop from actual source image, within existing site architecture |
| Image alt | 中文见 13_Cover | English see 13_Cover | No text inside photograph |
| CTA | Existing `/zh/contact/` | Existing `/contact/` | Preserve existing `source_type / source_slug / source_title / content_type / content_slug / cta_position` chain |
| Related articles | Existing verified real routes only | Existing corresponding English routes only | No invented case studies or external partnerships |
| Canonical | Chinese self URL | English self URL | hreflang alternates point to the counterpart |
| Path | `/zh/resources/blog/ai-model-proxy-stablecoin-payments/` | `/resources/blog/ai-model-proxy-stablecoin-payments/` | No `/en/` |
| Schema | BlogPosting + BreadcrumbList | BlogPosting + BreadcrumbList | No FAQPage for this article |

## Positioning

- At top: category eyebrow → H1 → editorial introduction/description → published date → full-width Hero photo.
- Below Hero: article reading layout, TOC constructed from approved seven H2; ordinary editorial paragraphs rather than pseudo-cards.
- At end: conclusion, source links, existing relevant resources module and business consultation CTA.
- No fake wallet screenshots, compliance diagram or blockchain network showing unverified real funds.

## Mobile QA

Cover crop must retain meaningful composition at 360 / 375 / 390 / 414px. Preserve heading and body alignment; avoid image text overlay on narrow viewports. Scan both languages separately for long titles and scientific/legal terms; no horizontal overflow, clipped arrows or unreadable lists.