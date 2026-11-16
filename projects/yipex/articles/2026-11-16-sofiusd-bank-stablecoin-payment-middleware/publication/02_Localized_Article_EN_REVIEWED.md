# Banks Are Issuing Stablecoins. Why Would Businesses Still Need a Payment Orchestration Provider?

> English localization of the owner-approved Chinese V1.1, 2026-11-16. B2B payments editorial adaptation, not a literal translation. Publication status is conditional on bilingual and production QA. Source references [1]–[9] correspond to the Chinese original.

On November 12, 2026, SoFiUSD went live on Polygon and joined its Open Money Stack (OMS) payments infrastructure. The dollar stablecoin is issued by SoFi Bank, N.A., the nationally chartered banking subsidiary of SoFi Technologies, and was already supported on Ethereum and Solana. The Polygon integration lets SoFi members buy, sell, hold and convert SoFiUSD within the SoFi app. [1][2]

This was not SoFiUSD's first use in live settlement. On September 22, SoFi and Mastercard announced that SoFi Bank's debit and credit card program had begun settling transactions on-chain using SoFiUSD, with the broader card program being migrated to this model. **SoFi expects the card program to process more than $25 billion in annualized volume.** That is a company projection for the card program—not a verified amount already settled in SoFiUSD, and certainly not a measure of third-party B2B cross-border payments. [9]

The development raises a harder question for businesses: if a bank can issue digital dollars and use them for actual settlement, while blockchain infrastructure providers bundle wallets, transfers and fiat access, why pay another provider to manage payments?

**The answer is that businesses may still need one—but there is no automatic case for an intermediary.** In this article, *payment orchestration provider* refers to a third-party cross-border payments firm, or the orchestration layer it operates, that brings together payout routes, conversion, applicable compliance workflows, payment status and reconciliation into a service a business can actually purchase and run. It does not mean an enterprise's internal software “middle platform.” Issuing a stablecoin, settling obligations between institutions on a card network, and paying a supplier in another country and currency are related but distinct activities. The provider that can execute the last of these more reliably, economically and accountably has a reason to earn the customer's payments budget.

## 1. What actually changes when a bank issues a stablecoin?

SoFi announced SoFiUSD on December 18, 2025. Its issuer, SoFi Bank, N.A., is a national bank regulated by the US Office of the Comptroller of the Currency (OCC). SoFi described the token as reserve-backed and redeemable for US dollars at a one-to-one rate under applicable terms, with infrastructure intended for banks, fintech companies and enterprise platforms. A subsequent September 2026 announcement described its reserves as consisting primarily of cash. [3][9]

Two capabilities are converging. The first is **the digital asset itself**: a dollar-denominated token that can be transferred on supported networks and redeemed under its governing terms. The second is **payments infrastructure**: the systems through which institutions incorporate that token into settlement, accounts and treasury operations. Banks are not limited to the first role. SoFi's live Mastercard card-program settlement demonstrates that the second is already operating within a defined use case.

There are two limits to keep in view. **A regulated bank issuing a stablecoin does not turn the token into an insured bank deposit.** Polygon's disclosure says SoFiUSD is not a bank deposit, is not covered by FDIC or SIPC protection, and is not legal tender. [2] Nor does live institutional settlement through a card network establish that companies worldwide can use the same arrangement to pay any supplier. Mastercard is an open-loop card network; the useful distinction here is between **institution-to-institution settlement within that network** and **an end-to-end supplier payment that crosses entities, currencies and jurisdictions**.

SoFi's own disclosures distinguish three stages: card-program settlement **is live**; direct stablecoin settlement arrangements with major US merchants **are under discussion**; and additional use cases such as cross-border payments and remittances **remain areas to explore**. [9] Treating all three as deployed services would overstate what a cross-border enterprise customer can buy today.

## 2. Why doesn't an on-chain transfer complete a business payment?

Consider a hypothetical trading company that needs to pay a supplier the equivalent of $100,000. The buyer holds a US dollar stablecoin, but the supplier needs local fiat currency credited to a specified bank account by a contractual deadline, with the amount matching an invoice and records that accounting can reconcile. **This is an illustrative transaction, not evidence that YiPex—or any named provider—offers the route concerned.**

The company needs answers to three questions: **Can the payment route actually be executed? What is the total cost from start to finish? Who is responsible when something goes wrong?** Those decisions depend on at least five stages.

**First, establish the parties and payment purpose.** Who is paying and receiving? What contract or commercial activity supports the transfer? Which parties must perform customer due diligence, sanctions screening or other checks under the laws and risk policies that apply to them? Blockchain address history is one input into risk assessment, but cannot by itself establish that a trade contract is authentic or lawful. Requirements vary by entity, transaction and jurisdiction.

**Second, receive and identify the payment asset.** The token, blockchain, address, confirmation status and underlying order must all match. A transfer on the wrong network, an incorrect address, a payment initiated by a third party, or a confirmed transfer that cannot be matched to an invoice can turn apparent success into an operational exception.

**Third, confirm conversion and executable liquidity.** An indicative quote may not be a price available for a $100,000 trade. Bid-ask spreads, transaction charges, order-book depth, fiat entry and exit costs and quote expiry can change the recipient's final amount. Some routes require prefunding or settlement balances, adding a working-capital cost to the overall economics.

**Fourth, execute the local payout.** Where the destination is a local bank account, the process must still deal with beneficiary validation, payout rails, local restrictions, bank acceptance and potential returns. “Broadcast to the network,” “confirmed on-chain,” “accepted by a local partner” and “credited to the supplier's account” are four different statuses. None should be substituted for another.

**Fifth, reconcile the transaction and resolve exceptions.** The finance team must match contracts, invoices, orders, fees, exchange differences and payment outcomes. Delays, returns, missing documents and unexplained funds also require a clear investigation owner, auditable records and identification of the parties responsible for their own legal and compliance duties. These capabilities determine whether a company can safely outsource frequent or high-value payment operations.

No single institution is necessarily responsible for every step; enterprises can also connect to individual providers themselves. A payment orchestration layer creates value only when it makes these separate steps more executable while reducing the customer's total costs or operational burden.

Research supports the need to evaluate *end-to-end* costs, but does not provide a quote for the illustrative $100,000 trade payment. An October 2026 Bank for International Settlements (BIS) working paper compares bank wires, fintech money-transfer operators and stablecoin routes. It finds that fintech transfer operators have significantly reduced cross-border payment costs relative to traditional retail bank wires. In the study's examples of **$10,000 transfers originating in the US**, median costs for some developed-market currency groups are approximately **$40–$60**. The paper also cautions that stablecoin routes still involve exchange, conversion, cash-out and intermediary charges, while thin local-currency liquidity can undermine their competitiveness. [5]

A separate October 2026 International Monetary Fund (IMF) working paper examines **270 directed payment corridors, 18 countries, 29 exchanges and more than 4,000 complete routes**. Under an assumption that users choose the least expensive fiat on- and off-ramps, its estimate for the average **$200 transfer** is around **2%**. Yet in roughly one-third of the corridors with sufficiently granular data on traditional providers, the cheapest conventional option is still cheaper than the cheapest stablecoin route. [6]

These papers cover different amounts, samples and payment settings. Neither the $10,000 example nor the $200 estimate can be applied directly to a much larger B2B trade payment. Their transferable lesson is methodological: **compare the total cost and usability of the entire path under the same business conditions—not just the blockchain transaction fee.**

## 3. If Polygon is moving up the stack, won't it replace intermediaries?

Polygon's OMS is an important counterexample to the idea that independent payment providers must always occupy the middle. Its June 2026 technical preview already brought together capabilities including fiat funding interfaces, custodial wallets, on-chain stablecoin transfers, external-wallet routing, APIs, webhooks and access controls. But the unified OMS integration was in a **limited early-access technical preview**, with some embedded-wallet, compliance-dashboard and expanded fiat-access capabilities still on the roadmap. Available components, preview access and general commercial availability are not the same thing. [7]

On October 14, 2026, Polygon announced the completion of its acquisition of Coinme and said it was **bringing regulated US money movement into OMS**. The company disclosed coverage across **48 US states**, comprising **37 state money-transmitter licenses and 11 applicable exemptions**, along with registration as a money services business (MSB) with the US Financial Crimes Enforcement Network (FinCEN). These are specifically described US regulatory capabilities—not proof of equivalent licensing or direct payout execution in every country. [4]

Polygon had already laid out a strategy of vertical integration combined with openness and interoperability. [8] It also promotes cross-border payouts and has disclosed adoption by several enterprise customers. However, this article has not independently verified a country-by-country list of supported payout currencies, eligible business and beneficiary types, limits, live prices or service levels. **Its global payout coverage has not been verified corridor by corridor.** Marketing claims about global reach therefore cannot establish that a particular importer can execute a particular local-currency supplier payment today. [4]

Even this narrower evidence creates real competitive pressure. Providers that merely wrap an on-chain transfer API now face an upstream platform combining wallets, fiat access, routing and standardized interfaces. **The clearest verified pressure is on US funding and cash-out functions and common infrastructure components.** Displacement across other markets or the entire B2B payment journey must be assessed route by route.

SoFi is extending its own activities into adjacent payments functions too, but at different stages of maturity: card-network settlement is live, direct arrangements with large US merchants are being discussed, and cross-border payments and remittances remain prospective use cases. [9] Banks, blockchain infrastructure platforms and third-party payments firms are therefore not three permanently separate layers. They can buy from one another, partner—or compete for the same enterprise client.

## 4. Four types of value an orchestration provider must prove

For a procurement team, the question is not how many chains a provider has connected. It is what the provider improves compared with building direct connections to banks, wallets, conversion venues and local payout partners. The five operational stages map back to three purchase criteria: party checks, asset receipt and local delivery determine whether a route can operate; conversion and payout drive cost; and exceptions and reconciliation clarify responsibility. Fit with business processes spans the whole journey.

**1. Executable destination coverage.** A declaration of “global payouts” is not enough. Buyers need to establish the specific country, currency, beneficiary type, payment purpose, transaction limits, documentation and restrictions. A country highlighted on a coverage map does not mean every trade payment to that destination can be executed. Clear eligibility conditions and demonstrable delivery are what make geographic reach purchasable.

**2. Total route cost.** Compare conversion spreads, on-chain charges, banking and local payout fees, provider service fees, withdrawal costs, exception-handling costs, and any required prefunding or capital tied up. An intermediary adds a fee of its own. The enterprise benefits only if better liquidity access, route selection or process efficiency more than offsets that additional layer. This is about **customer net benefit**, not the intermediary's gross revenue.

**3. Exception handling and allocation of responsibility.** Incorrect beneficiary details, changed counterparties, bank returns, additional review requests and reconciliation breaks determine whether a payment service is operationally dependable. Buyers should know which licensed or otherwise regulated entity delivers which service, who performs the applicable AML and sanctions obligations, who responds to enquiries, who handles returns and which risks cannot be delegated. A unified API does not mean one vendor has assumed all legal responsibility.

**4. Integration with business workflows.** Trade payments relate to contracts, invoices, delivery milestones and supplier records. Platforms may require multi-merchant settlement and split payments. Service businesses may receive funds against project milestones. An identical settlement network can support very different operational workflows. A provider that links the underlying transaction to commercial records, status updates and finance processes may reduce the need for custom systems and manual coordination.

The provider's own unit economics matter as well. Higher processed volume is not automatically higher contribution profit: new markets may require costly local rails or prefunding, complex payments may raise review and exception costs, and upstream platforms may compress fees for commoditized services. The model is sustainable only if customers see verifiable improvements *and* the provider can cover liquidity, banking, compliance, operations and technology costs.

## 5. Which parts of the payments stack are most exposed?

**The first to face pressure are standardized functions with little customer-specific or operational value.** These include basic wallet creation, routine on-chain transfers, simple API forwarding and standard fiat funding or withdrawal. If an upstream provider can deliver the same result with comparable reliability and lower total cost, charging for another intermediary becomes difficult to justify. SoFi's live card-network settlement and Polygon's consolidation of US funding infrastructure show that banks and platforms are expanding into adjacent functions. Neither proves that third-party cross-border payments firms have been replaced worldwide. [4][9]

An enterprise comparing direct integrations with an orchestrated service should test both under **the same amount, currency, payment purpose, beneficiary type and time window**, then ask four questions: How much does the supplier actually receive? How long do the successive payment states take, and what happens when a transfer fails? How much engineering, finance and reconciliation effort is required each month? Which institutions investigate issues and discharge the legal obligations applicable to their roles?

If the third-party option cannot improve these results, paying for it makes little sense. If it can reliably serve trade corridors that upstream networks have yet to cover, or turn compliance handoffs, supplier payouts and reconciliation into a dependable business workflow, it may still create measurable value.

The industry structure is therefore likely to keep evolving rather than simply losing a layer. Banks may supply assets and accounts; network platforms may bundle common components; specialized payments firms may focus on particular regions and industries. They will compete in some cases and cooperate in others. Customer choice will ultimately depend on executed outcomes, full cost and accountability.

## 6. How should an enterprise evaluate a stablecoin payment solution?

Start with a representative transaction, not a feature checklist. For example, a company may receive USDC and need to pay a supplier in another country's local fiat currency. The evaluation should specify the payer and payee entities, underlying contract and invoice, starting asset, destination currency and account, quote validity, service provider at each stage, required checks, expected processing windows and failure-handling process.

Ask each candidate provider to explain the all-in cost and the succession of payment statuses under comparable conditions. In particular, identify capital requirements, withdrawal charges and costs that require a separate quote. Any legally required compliance decision must be made by the responsible party based on the actual transaction; an on-chain confirmation alone cannot establish final payment or compliance completion.

YiPex focuses on enterprise stablecoin cross-border payments. For companies looking to connect **US dollar stablecoins (with USDC as the currently displayed asset on YiPex's public website)** to real trade receipts, currency conversion and treasury workflows, the starting point is a clear map of the transaction: who receives the funds and why, when conversion is needed, who gets paid, how records reconcile, and where separate eligibility or compliance checks apply. **This is not a commitment to any specific country, currency, fee, delivery time or payment corridor.** Availability depends on the current formal offering and the outcome of relevant reviews.

Issuing a stablecoin—and even using it for real card-network settlement—does not automatically complete every cross-border business payment. It does, however, force orchestration providers to answer a stricter question: **What exactly does the customer receive in return for the extra layer?** The most credible answer is not a longer integration checklist. It is an executable payout, comparable all-in costs and clear, verifiable responsibility when something goes wrong.

If your business is evaluating cross-border stablecoin collections, conversion, supplier payouts or treasury processes, you can discuss potential routes and limitations with the YiPex team. Be prepared to share the target country, settlement currency, beneficiary requirements, transaction purpose and approximate volume. The exact service offering and externally approved descriptions must be confirmed against the current business terms before publication. [EDITORIAL HOLD: this final sentence is an internal approval instruction carried over from the approved source and must not be displayed in the public page; do not silently drop it without recording the exclusion.]

---

## References and claim boundaries (editorial source list)

[1] Decrypt, November 12, 2026, *SoFi Brings Its Bank-Issued Stablecoin to Polygon’s Payments Stack*: https://decrypt.co/383096/sofi-brings-bank-issued-stablecoin-polygon-payments-stack

[2] Polygon Labs, November 12, 2026, *SoFiUSD lands on Polygon Chain, bringing America's first bank-issued stablecoin to everyday use*: https://polygon.technology/blog/sofiusd-lands-on-polygon

[3] SoFi Technologies, December 18, 2025, *SoFi Launches Fully Reserved Stablecoin to Power Financial Infrastructure for Banks, Fintechs, and Enterprise Partners*: https://investors.sofi.com/news/news-details/2025/SoFi-Launches-Fully-Reserved-Stablecoin-to-Power-Financial-Infrastructure-for-Banks-Fintechs-and-Enterprise-Partners/default.aspx

[4] Polygon Labs, October 14, 2026, *Polygon Open Money Stack is now a U.S.-regulated payments platform with completion of Coinme acquisition*: https://polygon.technology/blog/polygon-open-money-stack-us-regulated-payments-platform

[5] BIS Working Paper No. 1385, October 19, 2026, *Competing rails for crossborder payments: banks, fintechs, and stablecoins*: https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins

[6] IMF Working Paper WP/26/230, October 2026, *Deconstructing the Stablecoin Sandwich: The Cost of Cross-Border Stablecoin Transfers*: https://www.elibrary.imf.org/view/journals/001/2026/230/001.2026.issue-230-en.xml

[7] Polygon Labs, June 4, 2026, *Polygon Open Money Stack Enters Technical Preview*: https://polygon.technology/blog/polygon-open-money-stack-enters-technical-preview

[8] Polygon Labs, March 25, 2026, *Vertical, Integrated, Open: Why Polygon Is Building the Open Money Stack*: https://polygon.technology/blog/vertical-integrated-open-why-polygon-is-building-the-open-money-stack

[9] SoFi Technologies, September 22, 2026, *SoFi Becomes First National Bank to Go Live with Stablecoin Settlement across Mastercard's Global Payments Network*: https://investors.sofi.com/news/news-details/2026/SoFi-Becomes-First-National-Bank-to-Go-Live-with-Stablecoin-Settlement-across-Mastercards-Global-Payments-Network/default.aspx