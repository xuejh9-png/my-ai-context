# Codex Implementation Handoff — Korea Won Stablecoin Insights

Status: **READY FOR ENGINEERING INPUT REVIEW, NOT DEPLOYED**. Chinese V2 approved by Growth Owner in chat on 2026-11-17. No authorization here to deploy production without existing release gates.

## Target
- Reuse current `yipex-website` article infrastructure and current company visual identity.
- Add matching ZH/EN Insights article based on frozen content in this directory, with at least one non-reused licensed cover.
- Push implementation through normal project workflow, tests and browser QA. Do not treat committing to `my-ai-context` as website publication.

## Inputs, read completely before coding
- `06_Article_ZH_V2_REVISED.md` — approved original Chinese source (freeze Claims).
- `07_Article_EN_Localized.md` — professionally localized English draft.
- `08_SEO_GEO_Bilingual.md` — title, metadata, SEO/GEO and CTA requirements.
- `09_Bilingual_Terminology_Parity.md` — parity/glossary.
- `10_Visual_Asset_Rights_Manifest.md` — mandatory source-selected licensed cover, duplication and license QA.
- `02_Evidence_Pack.md` — factual boundaries.
- Read existing website implementation, current routes, published article inventory, reusable assets, and `projects/yipex/` latest handoffs/decisions first.

## Required implementation sequence
1. Audit current article data model, localization routes, front matter fields, existing cards and image inventory; do not assume existing framework paths.
2. Verify approved ZH V2 unchanged; render the EN localized article accurately. If an English mismatch appears, fix only against source approval and document edit. Do not introduce Korean product/corridor claims.
3. **Search-first cover**: download exact authorized original file from manifest, record source / license / author / modifications. Check against previously used article images by path, URL, SHA-256 and perceptual similarity where possible. If image exists elsewhere in another article, do not reuse: source an alternative with comparable rights and update manifest.
4. Produce responsive image derivatives if needed; use explicit shared image mapping with localized alt/caption. Keep attribution and legal links.
5. Set real route-aware SEO titles, meta descriptions, canonical/hreflang, OG card and structured data. Use actual existing site URL patterns; do not invent production URLs.
6. Preserve clickable [1]–[6] source references; do not strip caveats or alter the approved hypothesis percentages.
7. Wire actual existing CTA and trackable source context; avoid promising South Korean regulated services.
8. Run tests + real browser QA on ZH/EN desktop and 360/375/390/414px mobile (768 tablet if applicable): typography, reflow, overflow, images, source links, CTA, language navigation, accessibility and browser errors.
9. Record exact files, source SHA, test output, route screenshots/QA evidence, image-hash check and remaining risks in additive handoff per `SYNC_PROTOCOL.md`.
10. Production release only within existing authorization gate; if unavailable, stop at implementation candidate and report exact blocker. Never claim published solely because content is on GitHub.

## Hard boundaries
- Do not change product facts, compliance status or editorial ownership decisions.
- No placeholder/AI-generated fake product UI; no unsupported numeric marketing claims.
- No CNY/HKD promotion, no fabricated Korean licensing, rails or availability.
- No visual redesign or global CSS scaling; preserve existing navigation and brand system.
- If remote image fetch/rights, source links or browser QA fail, report failure and do not claim production-ready.

## Acceptance evidence
- ZH and EN rendered routes + source comparisons
- image exists in site repo, is new (not previously used), credit/license visible and SHA recorded
- SEO metadata and language mapping validated
- no responsive or CTA defects
- actual commit IDs, tests, unresolved issues, production status stated precisely
