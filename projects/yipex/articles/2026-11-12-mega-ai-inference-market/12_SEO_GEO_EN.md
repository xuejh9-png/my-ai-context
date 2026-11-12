# Stage 9 — English SEO/GEO Publishing Proposal | MEGA's AI Inference Market

**Status:** `APPROVED_ZH_SOURCE / EN_LOCALIZED / BILINGUAL_QA_PASSED / EN_SEO_GEO_PREPARED / NOT_IMPLEMENTED / NOT_DEPLOYED`.

**Frozen source:** `09_Article_EN_V1_LOCALIZED.md` (blob `bc7c6a1e711123d226c0bbbc5b73a7148afdbc2b`), aligned with the owner-approved Chinese V1.1 (blob `b7133fa15c2e42429916c89a0bda58d7f8cf04ca`). Reporting cutoff: November 12, 2026. This proposal **does not authorize rewriting source content or shipping a website page**.

## 1. Search intent: English is not a translated Chinese keyword list

The English-language query opportunity is split between **entity/news discovery** (“MEGA inference market”, “MegaETH AI inference marketplace”) and **specific commercial-mechanism explainers** (“AI inference capacity reservation”, “transferable inference capacity contracts”). Searchers in the latter group are likely to be AI application builders, model-hosting operators or API procurement decision-makers. The article is a research/awareness resource, **not a YiPex payment product or sales-conversion page**.

Distinct informational problems already answered by the approved article:
- What MEGA actually announced on November 10, and what the planned December launch does **not** establish.
- How on-demand API inference, reserved throughput and potentially transferable future inference rights differ.
- Why a reservation market does not automatically imply a liquid resale market.
- What model substitutions, falling quality-adjusted inference costs, offchain delivery and privacy do to contract viability.
- What OpenRouter, Amazon Bedrock and Antseed already do—and why their capabilities are not proof of MEGA's implementation.

**Evidence level:** Public web search located recent The Block and TechFlow coverage of the announcement, alongside articles and product pages about inference procurement. It supports the topical relevance of these concepts, not a ranked SERP share estimate, keyword volume or conversions. No English-region GSC query export, Search Console impressions, CPC, KD, autocomplete/PAA measurement, or attributable revenue dataset was available for this task. Do not describe these candidates as “high-volume” or “validated acquisition terms”.

## 2. English keyword hypotheses, not measured demand

| Purpose | Hypothetical query / topic | Exact reader question | Existing section |
| --- | --- | --- | --- |
| News/entity | `MEGA AI inference market` | What did MEGA announce? | Opening / §1 |
| News/entity | `MegaETH $30 million AI inference` | How large is the commitment, what is funded? | Opening / §1 |
| Main business concept | `AI inference capacity reservation` | What does an advance capacity purchase secure? | §2 / §3 |
| Distinctive mechanism | `transferable AI inference capacity` | Could future capacity entitlements be resold? | §2 / §4 |
| Secondary mechanism | `forward inference capacity contract` | What does a future service contract specify? | §2 / §4 |
| Existing product comparison | `Amazon Bedrock provisioned throughput` | What reservation options already exist? | §3 |
| Delivery and trust | `verifiable AI inference provider` / `model fingerprinting` | How could the buyer check service delivery? | §4 |
| Contract risks | `inference capacity liquidity` / `model version risk` | What makes a resale market hard to run? | §4 / §5 |

Avoid targeting token price, token investment, “GPU futures are live”, or trading-performance terms: those promise content the approved research does not deliver.

## 3. Proposed English metadata (separate from article H1)

- **Frozen H1 (do not change):** `Can You Reserve—and Resell—AI Inference Capacity? MEGA’s Bet on a New Market`
- **HTML Title (proposed):** `MEGA AI Inference Market: Can You Resell Capacity? | YiPex`
- **Meta description (proposed):** `MEGA plans an AI inference market following a $30 million product commitment. Could reserved inference capacity be resold? Explore demand, delivery risks and liquidity.`
- **Open Graph title:** `MEGA’s Next Bet: Can Future AI Inference Capacity Be Traded?`
- **Open Graph description:** `Capacity reservations exist today. A liquid market for transferable inference rights does not yet. Explore MEGA’s proposal, buyers, risks and verification.`
- **Section/category:** Insights (`resources/blog`), not Solutions, Product or a trading offer.
- **Proposed shared slug (not registered):** `mega-ai-inference-capacity-market`.
- **Proposed EN route:** `/resources/blog/mega-ai-inference-capacity-market/`.
- **Proposed self canonical:** `https://yipex.tech/resources/blog/mega-ai-inference-capacity-market/`.
- **Alternates if implemented:** `en` + `x-default` → proposed English canonical; `zh-CN` → `https://yipex.tech/zh/resources/blog/mega-ai-inference-capacity-market/`. The two pages must reciprocally declare their language alternatives.
- **Image:** pending an approved visual source and real public asset. Never manufacture an OG image URL or schema image property.
- **Byline and dates:** use the existing YiPex editorial byline only if visibly rendered; set publication and modification dates to real release/edit events, **not** automatically to the November 12 reporting cutoff.

Search engines may rewrite title links/snippets based on actual on-page content; Title and Meta are descriptive proposals rather than guarantees. Google's guidance does not prescribe a rigid character count that guarantees display on all devices.[G1][G2]

## 4. H2/H3 mapping — retain approved wording

English H1 and the following six H2 headings are **locked by approved source**:

1. `1. From a faster blockchain to a service customers will actually buy`
2. `2. Buy capacity today, need it tomorrow—and sell the reservation?`
3. `3. Is there real demand for reserving AI inference capacity?`
4. `4. Why turning inference into a tradable market is so difficult`
   - `Challenge one: models and prices change quickly. Who wants to lock in?`
   - `Challenge two: onchain records do not prove that offchain AI work was delivered`
   - `Challenge three: the right to resell does not guarantee a buyer`
5. `5. MEGA’s competitors may not be other blockchains`
6. `Conclusion: what MEGA may be selling is certainty, not just cheaper compute`

The reference section remains a real visible source list, not an SEO-generated “extra keyword H2”. Do not add a new heading or rewrite an existing one solely to force keyword repetition.

## 5. FAQ research candidates — not authorized page content

**Decision: no new visible FAQ; no `FAQPage` structured data.** The frozen English article did not approve an FAQ section. If editors later approve a dedicated FAQ, questions and answers must be visible and consistent with the actual article, not added to markup alone. Google's FAQ rich results are generally limited to authoritative government and health sites.[G3]

| Candidate user question | Already supported answer boundary | Article location |
| --- | --- | --- |
| Has MEGA launched an AI inference market? | As of the November 12 cutoff, a December launch was planned; forward contract trading remained a proposal. | Opening / §1 |
| What would be resold in an AI inference capacity market? | A contractual right to future service, not tokens already consumed; transferability depends on contract and performance rules. | §2 |
| Is Amazon Bedrock's Provisioned Throughput a resale market? | AWS sells capacity reservations. The cited documentation does **not** establish free resale of those entitlements. | §2 / §3 |
| Why doesn't blockchain settlement prove inference delivery? | Service-level performance, model identity and disputes still require offchain verification. | §4 |

These are **intent examples**, not Google People Also Ask observations.

## 6. Structured data guidance

- **Propose `BlogPosting`** (schema subtype of `Article`) and `BreadcrumbList` only when matching actual site UI and route structure. Do **not** add `FAQPage`, `HowTo`, `Product`, `FinancialProduct`, trading instrument or invented `AggregateRating` schema.
- `BlogPosting.headline` must match visible English H1; `mainEntityOfPage` and `url` must match the English canonical; `inLanguage: en`; `author` and `publisher` must reflect the actual visible editorial byline. Add `datePublished` / `dateModified` only from real operational dates.
- Only supply `image` after approved assets are staged and the URLs are crawlable. The visual source gate is not yet complete.
- `BreadcrumbList` when rendered: `Home > Resources > Insights > Article`; items link to real English paths and match the visible hierarchy.
- Google supports Article markup, but structured data does not guarantee a rich appearance.[G4] Google AI Overviews/AI Mode do not require special AI markup or `llms.txt`.[G5]

## 7. Internal links and related reading

The website source currently declares `resources/blog` for Insights, and links each bilingual article to a shared semantic slug with language-prefixed Chinese URLs. The source repository is `xuejh9-png/yipex-website` `src/pages.mjs`. Source route existence has been checked; **this turn's web fetch did not confirm live HTTP 200 on the suggested pages**.

| Priority | Intended link | Proposed path and constraint |
| --- | --- | --- |
| Required | Insights parent category | `/resources/blog/` in breadcrumbs and index card |
| Optional | Adjacent AI/software trust analysis | `/resources/blog/ai-code-trust-stablecoin-payment-moats/` only as broader reading on AI and financial infrastructure; **not** the same market |
| Optional | Adjacent AI API distribution risk analysis | `/resources/blog/ai-model-proxy-stablecoin-payments/` as a distinct adjacent topic; do **not** characterize MEGA as an underground AI proxy |
| Not recommended | Payment product pages / lead form | No artificial payment CTA; this article is not a customer-qualified YiPex payment solution |

Do not edit frozen body paragraphs or other already approved articles simply to add a keyword-rich anchor. All real paths, per-language URLs, sitemap and redirects must be rechecked at implementation.

## 8. GEO: answer extraction that is genuinely supported

**No “AI citation guarantee.”** Put the existing source-based claims in crawlable visible text with links:

- News fact: foundation rebrand and **$30 million commitment across several products**; inference marketplace **planned** for December.[1][2]
- Definitions: on-demand inference ≠ reserved capacity ≠ a transferable future-service contract. A “resold unit” is a future service claim, **not used tokens or a GPU hour**.
- Existing market evidence: AWS reservation = proof of an available commercial offering; OpenRouter routing = provider competition. Neither validates an active forward-capacity secondary market.[3][5]
- Critical measurement boundary: Epoch AI's **47% per quarter** describes quality-adjusted cost at comparable capability levels, not every model's API tariff.[6]
- Execution boundary: a recorded contract or transfer on a blockchain does not itself prove an offchain model performed properly or protected private prompts.
- Outcome criterion: named suppliers, signed buyers, specifications, fulfilled deliveries and remedies for non-performance would be stronger evidence than hypothetical transaction volume.
- Attribution: MEGA's whitepaper was **not directly inspected in full**; forward-trading details rely on Bankless's interpretation. Keep the approved article's explicit limitation and its original [1]–[7] source URLs.

No new machine-readable file, artificial “AI answer blocks”, token pricing table or invented product-terms summary is required solely for AI search.[G5]

## 9. Engineering handoff checklist — not performed now

1. Check proposed `mega-ai-inference-capacity-market` slug for collisions in the latest `src/pages.mjs`, list/index and sitemap generator, then register EN+ZH routes only after separate engineering authorization.
2. Preserve frozen article text and refs. Strip editorial approval-status notes from rendered public content; don't remove reported date caveats in the article body.
3. Self canonical + reciprocal `hreflang=en/zh-CN/x-default`; English `lang=en` and no Chinese text in Title/Meta; corresponding Chinese `lang=zh-CN`.
4. `BlogPosting` must describe visible information; `BreadcrumbList` only if visible. No FAQPage without approved visible FAQs; verify robots/indexability/sitemap, title, description and article citations.
5. No invented hero/OG asset; complete visual permission and asset QA before setting URL fields.
6. Desktop + 360/375/390/414px bilingual real render checks for long H1/H2, references, TOC, image crop and internal links; website CI/browser/build not tested in this research turn.
7. On publication, measure query impressions, clicks, qualified user paths and actual attributable leads separately. A crawl/index success is not proof of AI citation or business impact.

## Source and policy links

- [1] Bankless, November 11, 2026: https://www.bankless.com/read/mega-s-30m-bet-on-inference-markets
- [2] The Block, November 10, 2026: https://www.theblock.co/news/ecosystems/2026-11-10-megaeth-rebrand-30-million-new-products-ai-inference-437249
- [3] AWS Provisioned Throughput: https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html
- [5] OpenRouter routing: https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/
- [6] Epoch AI research: https://epoch.ai/publications/the-plunging-price-of-thought
- [G1] Google Title Links: https://developers.google.com/search/docs/appearance/title-link
- [G2] Google Snippets: https://developers.google.com/search/docs/appearance/snippet
- [G3] Google FAQ guidance: https://developers.google.com/search/blog/2023/08/howto-faq-changes
- [G4] Google Article markup: https://developers.google.com/search/docs/appearance/structured-data/article
- [G5] Google AI search features: https://developers.google.com/search/docs/appearance/ai-features
