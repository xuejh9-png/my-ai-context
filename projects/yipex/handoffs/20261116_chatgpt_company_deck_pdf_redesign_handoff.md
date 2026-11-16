# YiPex Company Deck PDF Redesign — Codex Handoff (2026-11-16)

**Status:** SPEC_PUBLISHED / SOURCE_CODE_NOT_CHANGED / PDF_NOT_GENERATED / BUSINESS_CLAIMS_NOT_APPROVED_BY_THIS_HANDOFF

## What was delivered

- Spec: [YiPex Company Overview English PDF Deck Redesign V1.0](../YIPEX_COMPANY_DECK_PDF_REDESIGN_SPEC_20261116_V1.0.md)
- Document commit: 8d83bc7dae2780652d03b2c20c26a22acafab878
- Exact scope: 11 main pages with **zero conventional tables**, plus two fact-reference appendices; current official website VI; PDF-only output; money movement journey as the narrative spine.
- Original baseline: 12-page conversation attachment named YiPex_Company_Overview_EN_20261116.pdf, **not included as a binary file in GitHub**.
- Verified in this task: file was created on my-ai-context/main and fetched back from GitHub. Verified content includes pages P01–P11, both appendices, PDF-only instruction.
- Not verified: original PDF accessible to other AI tools, actual PDF rendering, business claims/currency/network facts, PDF output quality or any website deployment.

## Instructions for next implementation agent (Codex)

Read the spec in full, then inspect current website brand sources:
- [VI source](../brand/YIPEX_BRAND_GUIDELINES_V1.0.md)
- [Visual asset index](../brand/YIPEX_VISUAL_ASSET_INDEX_V1.0.md)
- [Approved historical decisions](../DECISIONS.md)
- [Website source](https://github.com/xuejh9-png/yipex-website)

**Deliverable:** internally reviewable 13-page English 16:9 **PDF Deck only** (11 main + 2 appendix), with page previews/contact sheet and a claim-review checklist. Do not make PPTX.

Begin with a 13-page wireframe composition. Make P05 the financial journey anchor, P06 a dual-flow trade relationship, P07 a milestone diagram, P08 a fan-out payment graph, P09 a grounded geographic map and P10 a layered infrastructure composition. **Do not convert the original tables into differently colored boxes.**

Use original business numbers and country/currency/routing data as **unverified candidates** pending owner approval. All public claims need explicit clearance; do not copy old CNY/HKD/CNH references into the new public-facing deck by default. Original case scenarios are illustrative, not verified customer proof. Use approved official logos; white-only logo on dark slide.

**Implementation boundary:** don't alter or deploy the production website. Identify the proper implementation repository before placing PDF generator scripts; the Context Hub is for specs and handoffs, not a second website/codebase.

## Acceptance and rollback

- Acceptance: output files exist; 13 rendered-page visual audit; zero tables on pages 01–11; 2 appendices; PDF links selectable/clickable; content and VI gates documented.
- No app, site, customer data or source code was changed by this handoff.
- Revert the specification if needed with a normal Git revert of the document commit; keep audit history rather than force-pushing.
