# From Stablecoin Skeptic to Blockchain Co-Founder: Why Airwallex CEO Jack Zhang Is Backing Alta

> YiPex Industry Insights | English localization of the approved Chinese V1.2 | November 11, 2026
>
> Editorial status: EN_LOCALIZED / BILINGUAL_CONTENT_QA_PASSED_2026-11-11 / FOCUSED_SOURCE_RECHECK_PENDING / NOT_DEPLOYED. The approved Chinese version remains the source of truth for facts, numerical claims and qualifications. References [1]–[9] are listed at the end.

In June 2025, Jack Zhang, co-founder and CEO of Airwallex, questioned whether stablecoins could actually reduce the end-to-end cost of business payments. Consider a company sending US dollars to a supplier that ultimately needs euros in a bank account. Once the sender purchases stablecoins and the recipient converts and withdraws them, why should the entire route necessarily be cheaper than an established foreign-exchange network? Zhang also publicly challenged claims that cryptocurrencies had solved meaningful real-world problems.[1][2]

But the same discussion contained an important exception. Of the arguments he had heard, demand for US dollars in emerging markets was one that made sense to him. A stablecoin wallet could offer an alternative means of payment in some of those markets. That was neither an endorsement of every stablecoin payment model nor a blanket rejection of the technology.[1][2]

On November 10, 2026, financial infrastructure company Alta announced a **$47.5 million Series A**, bringing its total funding to **$80 million** when combined with an earlier **$32.5 million seed round**. Zhang is one of Alta's co-founders, and Airwallex has chosen to connect its payment network to Alta's blockchain infrastructure.[3]

The headline suggests an abrupt reversal. The actual timeline is more gradual. By August 2026, Airwallex had publicly explained why it was developing stablecoin-related services for business customers. Fortune reported that month that the company was working on a “last mile” service converting dollar stablecoins into local fiat currencies, while backing a blockchain company then called Metal, subsequently renamed Alta.[8][9]

Fortune's November coverage added another layer: Airwallex was a primary backer of Alta's seed financing and is also an important distribution channel introducing the platform to its customer network. Capital 49, a venture firm established by Airwallex co-founders, also participated in the Series A.[6] Those reported relationships do not establish the exact ownership percentages, contractual terms or actual customer adoption.

The more useful question, then, is this: **why would a payments executive who had already acknowledged an emerging-market exception commit capital, distribution and technical collaboration to a deeper layer of financial infrastructure?**

## What Zhang's Original Criticism Got Right

It is tempting to retell the 2025 debate as traditional finance failing to understand crypto. That misses the substance of his original USD-to-EUR example.

A business paying €100,000 to a European supplier can use an established foreign-exchange and local payout network. A stablecoin-based alternative may add several steps: purchase the stablecoin with fiat, transfer it onchain, exchange it for euros, and deliver those euros to the recipient's bank account.

The blockchain transaction fee might be low. But it is only one component of the cost. Bid-ask spreads, trading fees, liquidity premiums, fiat off-ramp fees, banking processing time and necessary risk reviews all remain relevant.

**An onchain transfer is not the same as the recipient having usable fiat funds.** If a new rail adds steps without replacing an expensive part of the payment process, its technical novelty alone is not a compelling reason for a business to adopt it.

A working paper published by the Bank for International Settlements (BIS) on October 19, 2026 compares payment routes involving banks, fintech remittance providers and stablecoins. Within the paper's selected bank-transaction sample, foreign-exchange markups were approximately **2%–4.7%**, before separately disclosed wire fees. For a **$10,000** transfer from the United States into developed-market currencies covered by its sample, the median cost through fintech remittance services was roughly **$40–$60**. These are different channels and samples: subtracting one number from the other would not produce a valid universal savings estimate.[4]

Stablecoin routes also depend on intermediaries, including exchanges, to convert digital dollars into local currency. Trading, conversion, withdrawal and banking costs affect the full price, while liquidity between dollar stablecoins and non-dollar currencies is often thin.

The BIS paper does find that stablecoins can offer attractive FX pricing **for transfers from developed markets to some emerging-market economies**. Crucially, however, it attributes that advantage to **distortions associated with capital controls, rather than to the underlying technology itself**. Limited market depth and volatile pricing can also constrain transaction scale.[4]

The paper examines particular transfer routes and sizes. Its findings should not be presented as a measured cost comparison for every large B2B payment. The practical principle remains sound: **assess the entire payment path, not just the blockchain gas fee**.

That is why Zhang's original challenge to the economics of payments between mature currencies still deserves attention.

## If Lower Transfer Fees Are Not the Main Goal, Why Build Another Chain?

Alta's proposed product direction points toward a different problem: how much capital payment providers must keep idle to make overseas payouts reliably.

Payment institutions commonly maintain balances across countries, currencies and partner networks before a customer initiates a payment. This is known as **prefunding**. It ensures that a payout can be executed even when moving liquidity from another market at the last minute would be impractical.[3]

Imagine a provider serving several emerging-market payment corridors. It must handle transactions arriving at different hours and in different currencies. To meet those obligations, it may need funds sitting in multiple accounts at the same time.

The money has not disappeared, but its use is constrained. That creates an opportunity cost and reduces how flexibly the institution can deploy capital elsewhere.

As a simplified illustration, suppose a provider maintains an average prefunded balance of **$2 million**. If that capital could otherwise safely earn **3% annually**, the opportunity cost would be approximately **$60,000 per year**, all else being equal. The balance and rate are hypothetical; they are not financial data from Alta, Airwallex or YiPex.

Alta estimates that about **$4 trillion** is tied up in prefunded accounts globally. Investor Index Ventures uses a different measure, estimating that roughly **$1.5 trillion** is in transit at any given time—funds sent but not yet received—creating approximately **$56 billion** in annual foregone interest.[3][5] **Prefunded balances and funds in transit are different categories.** The figures must not be added together, and neither estimate should be described as an independently audited industry total or a realized benefit delivered by Alta.

Alta's proposed approach connects tokenized assets, just-in-time funding, FX and treasury management. The goal is to move funds more flexibly when payment demand arises and, where conditions permit, put some otherwise idle capital into eligible yield-bearing tokenized assets.[3]

If successful, that would address the **efficiency of capital employed in payments**, not merely the fee charged on each transaction.

It is still a product objective, not a demonstrated outcome. Questions remain over redemption speed, asset liquidity, access to banks and local payment rails, responsibility for interest-rate and regulatory risk, and the behavior of the system under stress. Tokenization does not eliminate credit risk or liquidity risk.

## Why Would Financial Institutions Need a New Blockchain?

Blockchains already transfer value. What would make a new one worth using?

Alta co-founder and CEO Loong Wang has argued that existing public networks are not inherently designed around the privacy and compliance controls required by regulated financial institutions.[3]

A bank or enterprise payments provider needs more than confirmation that one address transferred assets to another. It must identify counterparties, conduct sanctions and anti-money-laundering checks, enforce permissions and approvals, and support appropriate audits and regulatory disclosures. At the same time, corporate customers may be unwilling to disclose every balance, counterparty and payment frequency to a public network.

Alta says it is using **recursive zero-knowledge cryptography** to support privacy, identity authorization and programmable compliance controls in its underlying architecture. Its stated aim is to allow required rules to be checked without exposing sensitive information to unrelated participants.[3][5] Index Ventures also states that **Alta is not issuing its own stablecoin**; the company is building infrastructure intended to support transactions involving tokenized assets.[5]

That design does not remove customer due diligence or automatically make a payment compliant with every jurisdiction. Rather, the proposed architecture seeks to incorporate some controls into the transaction infrastructure itself.

The relevant question for banks is therefore not simply how fast the chain runs. It is whether that architecture performs reliably under actual audit, permission, supervision and exception-handling requirements.

At the stage described in the published materials, these are technical designs and business claims. They should not be confused with independently verified, large-scale production security results.

## Why Is Airwallex Involved?

One point gets lost in the “crypto skeptic changes his mind” narrative: **Alta is a separate company**. It is not equivalent to Airwallex issuing a stablecoin, nor does it mean Airwallex already operates a fully mature blockchain network of its own.

Alta's CEO is Loong Wang, its president is Catherine Porter, and Zhang is also a co-founder. Alta identifies Airwallex as an early design partner. Fortune additionally reports that Airwallex was a primary backer of the seed round and serves as a distribution channel for Alta.[3][6] **Product collaboration, investment and customer distribution are three distinct relationships.**

This distinction matters because transferring value onchain is only one part of a business payment.

A supplier often still needs money credited in local fiat currency. Payment providers must arrange conversion, connect to banking or local clearing networks, screen counterparties and transactions, execute payouts and reconcile records. From the customer's perspective, payment is complete when the intended recipient can actually use the funds.

Alta's announcement describes plans to support stablecoin pay-ins and payouts through connections with Airwallex's fiat network, which the company describes as spanning approximately **200 countries and territories** and **90 currencies**.[3] This describes the announced network and integration direction; it does **not** confirm that every combination of token, country, currency and payment corridor is currently available.

The potential complementarity is clear. Blockchain infrastructure may improve certain asset-transfer and settlement functions; established payment networks connect those functions to real-world banking and local-currency delivery.

For business customers, the test is not which chain sits underneath the service. It is whether the combined system can reduce capital tied up in payments, lower total costs, improve availability and preserve sufficient operational and compliance control.

## Stripe Is Pursuing a Different Route With Tempo

Alta is not an isolated development.

**Tempo**, a payments-focused blockchain, was incubated jointly by Stripe and Paradigm. On March 18, 2026, Uniswap announced that its protocols, app and API were live on the Tempo network.[7]

Tempo and Alta emphasize different aspects of payment infrastructure. Tempo focuses on payment use cases and related developer and liquidity infrastructure. Alta puts greater emphasis on institutional privacy, authorization, compliance and treasury management. It would be misleading to treat them as interchangeable products.

Their strategic structures also differ. **Tempo was incubated by Stripe and Paradigm, while Alta is an independent company that Airwallex supports through investment, design collaboration and distribution.** One path involves directly incubating infrastructure; the other involves funding and integrating with infrastructure developed by a separate company.[6][7]

Both show an increasing interest among payment companies in the settlement and asset layers below their existing applications. Neither proves that public blockchains will replace traditional cross-border payment networks.

A more plausible outcome is that onchain settlement and fiat payment systems coexist, each handling different functions. Competition will then center in part on how reliably companies can connect those systems.

For Airwallex, investment, product connectivity and distribution are observable actions. Suggestions that the company is trying to avoid dependence on a competitor-controlled settlement layer remain strategic interpretations, not publicly confirmed motivations.

## What Does This Mean for Companies Making Cross-Border Payments?

An importer paying an overseas supplier is unlikely to begin by asking whether its payment provider has invested in a blockchain.

The buyer has more concrete questions. Can the supplier receive the agreed currency? What is the all-in fee, including the FX spread? How predictable is the arrival time? What documentation will be required to establish the source of funds and the underlying trade? If a payment is delayed, reviewed or rejected, who can explain the problem, provide records and help resolve it?

Those should also be the criteria used to evaluate a stablecoin-based payment solution.

A complete cost assessment includes conversion and transaction charges, payout and off-ramp fees, capital tied up in prefunding, processing time, the operational cost of failed or frozen payments, reconciliation and compliance work. Comparing only the average network transaction fee risks producing the wrong business decision.

For trading businesses, these issues ultimately appear in the practical workflows of collections, conversion, fiat payout and treasury management. They are relevant to the enterprise-payment use cases addressed by YiPex. Under the current public positioning recorded for this project, YiPex provides services including **USDC collections, currency conversion, fiat payouts and global treasury management**. Availability across countries, chains, currencies, payment rails and business models must be confirmed case by case through commercial and compliance review.

Nothing in this discussion implies that YiPex has integrated Alta, offers tokenized yield products or guarantees particular costs or settlement times.

The value of payment infrastructure should be judged by **verifiable end-to-end results**, not the presence of blockchain technology on its own.

## From Cost Skepticism to Infrastructure Investment

Return to Zhang's comments in June 2025.

If the question is whether stablecoins necessarily make payments between mature currencies cheaper, there is still no basis for declaring that his original concern has been comprehensively disproved.

If the question is how payment companies could reduce prefunding requirements, move liquidity more efficiently and connect tokenized assets with existing banking networks under appropriate controls, blockchains may have a different role.

Considered together, Zhang's early exception for dollar demand in emerging markets, Airwallex's stablecoin-related services in 2026, and its investment and partnership with Alta suggest a **gradual expansion of the commercial use cases under consideration**.[1][6][8][9] That is an editorial interpretation of public actions, not a claim to know Zhang's personal reasoning.

The model still needs to prove itself through transaction volumes, funding costs, exception rates, regulatory fit and real customer adoption.

The industry-wide challenge is to connect onchain assets, fiat networks and compliance controls into a payment path that businesses can use reliably.

**Businesses evaluating stablecoin-enabled cross-border collections and payouts can contact YiPex with their target markets, payment currencies, expected transaction volumes and specific use cases.** The team can then discuss potentially supported payment routes, documentation requirements and commercial terms. Actual service availability and terms remain subject to review and formal confirmation.

---

### Sources and limitations

[1] [TechFlow, “Airwallex Founder Changes His Tune on Stablecoins” (Nov. 11, 2026)](https://www.techflowpost.com/article/35281). Secondary news and statements; not a first-party financing announcement.  
[2] [Jack Zhang, June 2025 public remarks (LinkedIn cross-post; original discussion on X)](https://www.linkedin.com/posts/jack-zhang-05200222_investors-keep-asking-me-about-stablecoins-activity-7337506202332839938-asYf). Used for the original cost argument and emerging-market qualification.  
[3] [Alta, “Alta Raises $80 Million to Build the Infrastructure for Global Onchain Finance” (Nov. 10, 2026)](https://alta.finance/news/series-a-release/). First-party information on financing, management and announced product direction.  
[4] [BIS Working Paper 1385, “Competing Rails for Cross-Border Payments: Banks, Fintechs, and Stablecoins” (Oct. 19, 2026)](https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins). Evidence for selected remittance costs; not a measurement of every large B2B payment.  
[5] [Index Ventures, “Alta: Fixing the Pipes Behind Global Payments” (Nov. 10, 2026)](https://www.indexventures.com/perspectives/alta-fixing-the-pipes-behind-global-payments/). Investor perspective, including opportunity estimates and architecture claims.  
[6] [Fortune, “Alta Raises $48 Million for Its Compliance-Focused Blockchain” (Nov. 10, 2026)](https://fortune.com/2026/11/10/alta-series-a-airwallex/). The headline rounds the $47.5 million Series A figure.  
[7] [Uniswap, “Uniswap Is Live on Tempo” (Mar. 18, 2026)](https://blog.uniswap.org/uniswap-is-live-on-tempo). Official ecosystem announcement.  
[8] [Fortune, “Stablecoins Are Crypto’s Killer App—but No One Can Agree on Who Will Use Them” (Aug. 31, 2026)](https://fortune.com/2026/08/31/who-will-use-stablecoins-airwallex-dan-kim/). Airwallex's 2026 timeline and Metal/Alta context.  
[9] [Airwallex, “Why Airwallex Customers Didn’t Need Stablecoins, and Why We’re Building for Them Now” (Aug. 25, 2026)](https://www.airwallex.com/en-us/blog/why-airwallex-customers-didnt-need-stablecoins-and-why-were-building-for-them-now-us). First-party explanation of its changing product approach.

*This article is industry commentary, not investment advice. It does not independently verify Alta's production performance or guarantee the availability, pricing, returns or regulatory treatment of any YiPex service.*
