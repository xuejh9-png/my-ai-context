# Frozen Visual Spec｜Enterprise payment five-stage workflow

- Reading purpose: disambiguate chain settlement from end-to-end business payout in a 5-stage sequence.
- Vocabulary: locked to approved article §2; illustrative only, not a description of actual YiPex transaction processing.
- Desktop: 1200×330 SVG, top editorial heading/subtitle, row of five equal 214×152 cards, left-to-right 01–05, four simple arrows, bottom notice. Dominant light page background `#FAFCF8`, cards `#F1F7EC`, typography `#173528`, connectors `#357E22`. No fake wallet screenshots or 3D.
- Mobile: 390×835 SVG with two-line title, 5 vertical full-width cards, downward arrows. English and Chinese are independently typeset; no transient translations overlaid on bitmaps.
- Figure caption and alt should distinguish *illustrative payment journey* from a real product capability. Do not imply the services are provided end to end by a single licensed entity.
- Use existing B2B long-form website components. Do not reset font/tokens/design system; SVG's generic system font stack is self-contained and follows the website's conventions.
- Current local visual QA: Chinese desktop (1200 px) and English mobile (390 px) render without apparent clipping in static samples; still requires all ZH/EN × desktop/mobile browser QA. `STATIC_QA ≠ BROWSER_QA`.
- Acceptance: legible labels at native sizes, consistent card spacing, no clipped English label, no overflow at 360/375/390/414px, clear source/caption, correct route-specific SVG, image lazy-load does not shift layout, no unsupported business promise.