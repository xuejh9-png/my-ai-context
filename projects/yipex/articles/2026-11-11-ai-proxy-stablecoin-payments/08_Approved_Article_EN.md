# Why Are Underground AI Model Proxy Services Accepting Stablecoins?

<!-- English localization of approved Chinese V1.1, 2026-11-11. Source: 07_Approved_Article_ZH.md. Do not publish this comment. This is not a legal opinion. -->

Someone who wants to use an overseas AI model but cannot register for or access the service through its normal channels may turn to an intermediary. These businesses, often called *AI proxy services*, provide a consolidated API or account: users add funds, send requests and pay according to usage. The model processing the requests may still belong to an upstream provider, while the customer deals only with the reseller.

The business model is not new. What has brought it back to the attention of the payments industry is the way some operators collect money.

On November 10, 2026, blockchain analytics firm Chainalysis published research on 100 services reselling access to overseas frontier AI models. Forty accepted cryptocurrency payments, predominantly in stablecoins. Among those accepting crypto, most used custodial third-party cryptocurrency payment processors rather than managing all customer payments directly.[1]

The distinction matters. **Forty percent refers to the share of surveyed services offering crypto as a payment option.** It does not mean 40% of customers paid in stablecoins, or that 40% of transaction value was settled that way. The survey is also a study of a particular group of providers, not a census of the global AI API market. It establishes that the option exists in this sample; it does not establish how quickly adoption is growing. This article examines why the option may be attractive, not whether its adoption rate is rising.

Some of these proxy services already accept conventional payments through services such as WeChat Pay or Alipay. Why offer a stablecoin route as well?

The answer goes beyond settlement speed. It starts with understanding what these businesses actually sell.

## 1. Most proxies sell access to models, not models of their own

An AI proxy operator generally has not developed the frontier model its customers want to use. Instead, it provides a route through which requests can reach an upstream model service and responses can flow back. Customers see the proxy's account system, API, prepaid balance and invoices. The upstream model provider may not see or approve the resale relationship in the same way.

Chainalysis describes the market it examined as a “shadow market.” Its report explicitly characterizes the services as helping Chinese users **sidestep U.S. AI export controls**, and links the ecosystem to **unauthorized access** to U.S. frontier models.[1] Those are the research firm's characterizations. Reporting them faithfully does not amount to a legal finding that any particular operator has violated export-control law.

The report also describes upstream access obtained through practices such as *account farming* and *model swapping*, with intermediaries then packaging access, request routing or subscriptions for resale. It does not follow that every proxy uses those practices, or that every advertised model is the one ultimately responding to requests.

There are two distinct commercial transactions.

**First, the customer purchases usage credit from the proxy.** A developer might prepay to test a feature, use an API or keep an internal application running. The proxy collects payment and credits the developer's account. Where stablecoins are accepted, they usually enter the story as one possible way to fund that account.

**Second, the proxy obtains access to its upstream model supply.** That may involve different accounts, suppliers and payment methods. A customer paying a proxy in stablecoins does not establish that the proxy pays the underlying model company in stablecoins. Nor does one on-chain transfer reveal where the model inference ultimately took place.

Conflating these two transactions would make model usage, payment collection and blockchain settlement appear to be one and the same activity.

In business terms, the proxy repackages access to a digital service into a prepaid, metered product. A central operational requirement is **reliably collecting payments and matching each receipt to the correct account balance**.

## 2. Stablecoins offer an additional payment route alongside fiat

Cross-border payment efficiency is the obvious explanation. Stablecoins can move over supported blockchain networks without each on-chain transfer passing through a chain of conventional correspondent banks. A customer who already holds the relevant asset may be able to make a payment with one blockchain transfer.

But a network fee is only one element of the total cost. Buying the asset, conversion spreads, payment-processing charges and withdrawals may all matter. A fuller comparison, with research findings, appears in Section 6.

It would therefore be premature to conclude that AI proxy operators accept stablecoins because they have the lowest transaction fee. The Chainalysis study does not provide complete cost accounts for these businesses or a representative ranking of their motivations.

**Payment-route optionality** may be more consequential.

When a business depends on a specific merchant-acquiring provider, bank account or regional payment channel, its ability to collect money depends on that provider's eligibility rules, risk controls and continued availability. A crypto option gives customers who can lawfully hold and use the relevant assets another way to pay. For a reseller ecosystem operating amid access restrictions, having an alternative route may matter more than saving a few dollars on an individual transfer.

There is also a straightforward product fit. A proxy sells prepaid digital credit. Once its payment system can link a confirmed incoming payment to a specific user and top-up order, the platform can update that user's balance. Stablecoin payment infrastructure can be connected to such a prepaid workflow.

The integration is not automatic. A transaction hash may establish that an on-chain movement occurred without identifying which customer account should be credited. The wrong network, recipient address, amount or order reference can create reconciliation and exception-handling problems. Different assets, networks and payment processors also change the cost and risk profile.

The more defensible conclusion is that **stablecoins give internet services an alternative to existing fiat acquiring channels, with potential value in payment accessibility, prepaid-account operations and third-party processing support**. Speed alone is an incomplete explanation.

Nor can the mere acceptance of crypto establish an operator's subjective intent to avoid payment scrutiny or conceal identities. Those claims require separate evidence.

## 3. How custodial payment processors change visibility into who paid whom

An especially relevant finding for payment professionals is that, **among surveyed proxy services accepting crypto, most used custodial third-party cryptocurrency payment processors**.[1]

Consider an illustrative $100 top-up for AI model access. The proxy can show a payment destination generated by a processor. The customer pays; the processor detects the incoming transfer, associates it with an order and reports the payment status back to the platform. The proxy then adds the corresponding usage credit.

This example explains the division of responsibilities. It is **not** a reconstruction of an individual Chainalysis transaction. Whether the processor continues to hold the funds, when it settles with the proxy and whether any later transfer or fiat conversion occurs all depend on the actual service arrangement.

The legitimate operational benefit is clear. The reseller does not need to build and maintain every wallet integration, blockchain monitor, asset-handling process and reconciliation function. Conventional digital businesses can also choose third-party payment providers for efficiency. **Using a third-party collector is not, by itself, evidence of illegality.**

Chainalysis offers a stronger account of why these arrangements may be attractive in the market it studied. It identifies three possible effects: placing distance between the end user and proxy operator, helping bypass certain state capital controls, and maintaining access outside ordinary channels for sensitive users.[1] These are the research firm's conclusions about the ecosystem, not transaction-by-transaction findings of wrongdoing against every provider. They are reported here to explain the risk assessment, not as instructions for circumventing controls.

The compliance challenge emerges when records held by different parties cannot be connected.

To an on-chain observer, an incoming payment may appear to reach a wallet controlled by the processor. In the reseller's internal ledger, the same event may appear as “customer top-up successful.” The processor's customer identifiers, the proxy's account information and publicly visible blockchain addresses do not automatically exist in a single, unified record.

If funds subsequently pass through additional custodians, exchanges or conversion providers, a single on-chain transfer may reveal little about the underlying service, the actual business operator or the relevant customer order.

Chainalysis says this layered arrangement creates **risk exposure** for regulated exchanges and other crypto companies. Funds related to proxy services can reach a regulated platform without that relationship being evident from the immediate counterparty alone.[1]

From an investigator's perspective, one practical difficulty is the cost of connecting the records. The funds have not become invisible simply because an intermediary exists; blockchain analysts can still examine transfers and address relationships. But the underlying commercial context needs additional evidence.

## 4. If blockchains are public, why can't we identify the payer?

A public blockchain can ordinarily show transaction time, token, addresses, amount and confirmation status. When an address belongs to a custodian, however, the blockchain does not automatically reveal the identity of the custodian's underlying customer. Neither does it attach contracts, invoices, service descriptions or the business purpose of a payment.

**Evidence of money moving is not the same as evidence of who is paying and why.**

Take a trade payment unrelated to AI services. An exporter receives stablecoins from an address that shows no obvious warning signs, and the amount matches the invoice. The finance team still needs to know whether the money came from the contractual buyer. If a third party paid, is that relationship documented and permissible? Can the order, invoice and payment be reconciled? Are the parties and delivery arrangements permissible under the applicable rules?

Confirmation on a block explorer does not resolve these questions.

Blockchain analytics can connect fragmented payment clues and support investigations, but a wallet's geographic attribution, beneficial controller and commercial purpose require additional evidence.

The opposite claim—that stablecoin payments are entirely anonymous and untraceable—is also misleading. Transfers and address relationships on public networks can be recorded and analyzed over time. Custodial providers may maintain identity records that can be obtained through applicable legal procedures. What can be identified depends on the network, asset, account structure, provider records and investigatory authority.

For a regulated payment business, blockchain address screening, transaction monitoring and customer due diligence can complement one another; none substitutes for all the others. In March 2026, the Financial Action Task Force (FATF) published a targeted report on stablecoins and unhosted wallets, focusing on the money-laundering risks of peer-to-peer transfers and the use of complex payment paths. It urged **countries** to implement effective, proportionate safeguards and address the obligations of relevant issuers, virtual asset service providers and financial institutions.[2]

Payment providers cannot be expected to attribute every wallet with absolute certainty. The practical requirement is to identify anomalies, retain evidence, investigate according to risk and handle transactions under applicable rules.

## 5. Does the evidence prove stablecoins are being used to distil U.S. AI models?

**Not directly.**

Chainalysis connects the market to unauthorized access to U.S. frontier models and to what it describes as circumvention of U.S. AI export controls. It also argues that some of this access may be used for model distillation.[1]

*Model distillation* refers to techniques that use one model's outputs to train or improve another model. Such techniques have legitimate applications. Whether a particular activity infringes rights or breaches restrictions depends on the data, contracts, actions and law involved.

The report relies on more than blockchain activity. It cites a **public allegation by a U.S. AI model provider** that three China-based AI laboratories used approximately **24,000 allegedly fraudulent accounts** routed through proxy services to extract model capabilities.[1] That figure comes from a provider's allegation and investigation, not a court finding. It also says nothing by itself about whether all those accounts paid in stablecoins. The allegation nevertheless introduces platform-side account evidence into the report's argument.

Separately, Chainalysis observed that payments from wallets it associated with possible Chinese users rose above normal levels in the days after some U.S. frontier-model launches.[1] This pattern is consistent with an effort to gain early access to new models, but the report itself acknowledges that the aggregated blockchain data **cannot confirm what caused the increase**. Wallet attribution is an analytical classification, not verified identification of each payer.

These strands of evidence must remain separate. Platform allegations concern accounts and model access. Blockchain analysis describes fund movements. The figure “40 of 100 services accepted crypto” measures an available payment option. Together, they do not prove that 40% of proxies used stablecoins for model distillation, or establish every customer's identity or intent.

A further distinction concerns policy characterization versus legal proof. Chainalysis explicitly speaks of “sidestepping U.S. AI export controls.” That is its characterization and is presented as such. Whether a specific operator's breach of platform terms also constitutes an export-control violation depends on the rules, covered parties and conduct at issue. This article makes no independent legal determination.

For payments businesses, the broader lesson is about **identifying the actual counterparties and purposes behind funds moving through multiple intermediaries**.

A payment instrument alone cannot establish whether the underlying activity is lawful. Fiat currency can be used for prohibited conduct; stablecoins also support ordinary trade, business treasury activity and digital-service payments. Risk depends on the parties, purpose, path and applicable obligations.

## 6. The full cost of stablecoin payments extends beyond on-chain fees

A stablecoin transfer can look inexpensive if the analysis stops at the blockchain transaction fee. The total expense borne by a company may be distributed across several steps.

A payer acquiring tokens with bank funds may pay entry and exchange costs. A merchant using a custodial processor may pay a service fee. A recipient converting the assets to local currency may incur a spread, withdrawal charge and bank processing cost. Larger or less liquid conversions can change both pricing and settlement timing.

An October 19, 2026 BIS working paper, *Competing Rails for Cross-border Payments*, compares traditional bank wires, fintech money transfer operators (MTOs) and stablecoin-based transfers.[3] In its **small sample of bank wires**, FX markups were about **2%–4.7%**, even in liquid currencies and before explicit wire fees. By comparison, for **$10,000 transfers from the United States** into developed-market currencies, the median total cost through fintech MTOs was around **$40–$60**, although some destinations cost considerably more. **These figures refer to two different payment channels; neither is a stablecoin tariff or a YiPex quote.**

For stablecoins, the paper notes that liquidity between U.S. dollar-linked stablecoins and non-U.S. currencies is generally very thin, while intermediary trading, conversion and withdrawal fees can materially increase total cost. It finds that stablecoins can offer attractive FX pricing from developed markets to certain emerging markets. Crucially, however, the authors argue that the advantage **reflects distortions associated with capital controls, rather than an inherent technological advantage**. Thin market depth and volatile pricing further constrain scale.[3]

The BIS research concerns selected cross-border payment corridors, not the cost accounts of the AI proxy businesses in the Chainalysis sample. It cannot tell us which of those proxies are more profitable, what fees they actually pay or why any one operator chose a particular method.

It does establish an important limit to simplistic claims: **merchant acceptance of stablecoins is not evidence that the route is always the cheapest**.

A digital-service business may consider whether customers can access a payment method, whether conventional acquiring is available, how balances are reconciled, fraud and chargeback exposure, access to funds and which processors will serve it. In some circumstances, commercial continuity and payment reach matter more than a small per-transaction saving.

Public research does not yet provide enough interviews, prices, payment distribution data or contractual terms to rank these factors for the proxy-services sector.

## 7. What does this mean for legitimate cross-border businesses?

Most exporters and importers do not operate in the AI proxy market. Reading an investigation into AI model resale does not suddenly create a need for stablecoin payment infrastructure. Nor would it be reasonable to suggest that every trading business faces the same risks.

The useful connection is narrower. AI proxy top-ups and trade receivables are commercially different, yet both prompt a fundamental question: **can the address visible on the blockchain be matched to the real person or company identified in the contract?**

Imagine an exporter whose overseas buyer proposes paying in stablecoins, or asks a payment institution to pay on its behalf. Receiving tokens is a technical event. The exporter still needs to establish whether the payer is the contractual buyer, whether the payment path is explainable, whether the counterparties and locations fall within permitted business scope, and whether the funds can be converted and used as expected.

Where the buyer first pays an intermediary and that intermediary later transfers funds from a pooled or centrally managed wallet, the address visible to the exporter may belong to the payment processor rather than the buyer. An address-risk score alone is not enough. The finance and compliance teams need a reviewable connection between commercial documents, payer confirmation, transaction records and the final receipt.

Third-party payments are not inherently non-compliant. Banks, payment institutions, marketplaces and appointed agents routinely act in payment chains. The relevant questions concern the legitimacy of the commercial relationship, the applicable due-diligence obligations and whether the arrangement meets regulatory and company-specific boundaries.

Businesses evaluating stablecoin pay-ins or payouts should therefore ask: Which legal entity provides the service? Who checks customers and counterparties? How are payments originating from custodians or third parties identified? What happens when high-risk addresses, unusual paths or mismatched documentation appear? Can each receipt be reconciled to the corresponding order?

These are less eye-catching questions than a promise of instant settlement. Yet they are central to whether finance, risk and audit teams can rely on a payment arrangement.

If your company is considering **USDC pay-in or payout services** in an applicable jurisdiction, you can share the countries involved, paying entity, transaction documents, intended **receiving currency (currently USDC)** and expected funds flow with the YiPex team to discuss service availability and the required compliance review. Actual availability remains subject to business assessment and payment-channel confirmation. This article does not promise universal eligibility, fees or settlement times.

## Conclusion: New payment rails, familiar questions

Chainalysis brings proxy resale, prepaid access and custodial collection into the same picture. A top-up that appears simple to the end user may involve several layers of business relationships.

Stablecoins offer another payment option. Third-party processors can make that option easier to integrate. Public blockchains preserve transaction clues that analysts can examine. But connecting a payment to its real customer, service provider and purpose still requires matching on-chain and off-chain evidence.

**Stablecoins can change how money moves. They do not eliminate the need to establish who is paying whom, and why.**

That principle matters whether the transaction concerns an AI API reseller or an ordinary cross-border business payment.

---

## Sources

[1] Chainalysis (November 10, 2026), *The Shadow Market Behind China’s AI Model Distillation Boom*: https://www.chainalysis.com/ja/blog/chinese-ai-proxy-services/

[2] FATF (March 3, 2026), *Targeted Report on Stablecoins and Unhosted Wallets — Peer-to-Peer Transactions*: https://www.fatf-gafi.org/en/publications/Virtualassets/targeted-report-stablecoins-unhosted-wallets.html

[3] BIS (October 19, 2026), *Competing Rails for Cross-border Payments: Banks, Fintechs, and Stablecoins*, Working Paper No. 1385: https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins
