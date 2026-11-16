# Release / Engineering QA Checklist — FSB Türkiye

**Current state:** `EDITORIAL_AND_SEO_READY / SOURCE_SELECTED / ASSET_BINARY_NOT_STAGED / WEBSITE_NOT_IMPLEMENTED / NOT_DEPLOYED`.

## Input integrity

- [x] Chinese article approved by user; SHA `61d71c4f8e91a3718cbe28e7b511874e52397775`.
- [x] English localization available; SHA `1a830e40bc4c47867cde8430d3ea829db4d9fbb3`; bilingual text QA passed 17/17.
- [x] Independent ZH / EN SEO/GEO publication packages, Stage9 static checks 19/19.
- [x] New photo selected with an original Wikimedia Commons CC0 rights page.
- [x] No photo with same Commons title/author found among inspected current article-cover refs.
- [ ] **Original photo binary downloaded, SHA256 recorded and committed to GitHub**.
- [ ] **All three optimized variants** generated and committed to `yipex-website`; correct licence provenance files committed.
- [ ] **Photo-wide duplicate/perceptual test** passed against the actual current `public/assets`.
- [ ] Hero, card and OG reviewed manually for crop, dimensions, compression and subject.
- [ ] Placement implemented in both language routes, correct ALT.
- [ ] Website build and existing regressions actually executed.
- [ ] ZH content exact source parity on final HTML.
- [ ] EN content exact source parity on final HTML.
- [ ] No editor status, SHA, internal code paths or handoffs visible in public HTML.
- [ ] Title/H1/Meta/OG/Schema/FAQ/sitemap/canonical/hreflang match both packages.
- [ ] No Turkey payment/corridor/licence claims, no prohibited public brand names.
- [ ] 360px ZH and EN inspected and screenshots recorded.
- [ ] 375px ZH and EN inspected and screenshots recorded.
- [ ] 390px ZH and EN inspected and screenshots recorded.
- [ ] 414px ZH and EN inspected and screenshots recorded.
- [ ] Desktop responsive layout and long reference URL wrapping checked.
- [ ] Existing site articles and cover/OG assets unchanged after build.
- [ ] Actual GitHub website commit(s) recorded, upstream confirmed, no force push.
- [ ] Source + website SHA, actual test outputs and rollback documented in handoff.
- [ ] **Production preview/test site** visited and approved if required by current deployment contract.
- [ ] **Explicit production deployment authorization** confirmed for this specific release.
- [ ] S3/CloudFront deployed and live ZH/EN URLs, source hashes and metadata verified after release.

## Risks to check first on failure

1. **Photo missing/rights** → original Commons URL, downloaded binary dimensions and rights manifest, dHash duplicate scan.
2. **Wrong language or article mismatch** → two source SHA, generated route and render pipeline, internal metadata stripping.
3. **Wrong SEO metadata** → source page route, `scripts/build.mjs` canonical and hreflang, schemaImage and sitemap.
4. **Mobile broken** → 360/375/390/414 viewport screenshots; no `scale()` fallback.
5. **False success** → compare `git commit` vs `website build` vs `S3 deployment` vs `live browser` independently; never equate them.

**Important:** This list is intentionally unchecked for actual website implementation. Written package QA is not a substitute for file and end-to-end release testing.
