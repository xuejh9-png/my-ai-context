# AI Can Replicate the Code, But Not the Trust: What Makes Stablecoin Payments Defensible?

> YiPex Industry Insights | English localization V1 | November 11, 2026
>
> Status: EN_LOCALIZED / BILINGUAL_QA_REQUIRED / NOT_DEPLOYED. This is an industry analysis, not a promise concerning any payment service, return or risk outcome. References [1]–[5] appear at the end.

Imagine two companies preparing to offer stablecoin-based payments to businesses engaged in international trade.

The first has used AI to build a payment system. A customer can log in, enter a payment instruction, initiate an onchain transfer and monitor its status. During a demonstration, the transaction shows up in a block explorer within minutes.

The second has a similar interface. What distinguishes it is the time spent building local payout relationships, establishing risk-review procedures, arranging conversion liquidity and dealing with payments that were delayed, returned or held pending additional documentation.

If the comparison is limited to software development speed, the first company may look more impressive. But an importer trying to pay an overseas supplier may well prefer the second. The customer is not buying a screen that can initiate a transfer. It is buying **a reliable outcome: money leaving its account and reaching the counterparty in the agreed form**.

That distinction matters as AI changes financial software. Applications can be built faster and more cheaply, but many of the resources required to complete a financial transaction remain difficult to obtain.

On November 10, 2026, Multicoin Capital investor Spencer Applebaum published *DeFi Moats in an AI World and the Implications for Value Capture*. His argument was that AI can generate much of the code for a lending protocol, but it cannot conjure up a customer base, committed capital or proprietary information. He identifies distribution, capital and proprietary data as three central sources of defensibility in decentralized finance, or DeFi.[1] TechFlow published a Chinese adaptation on November 11.[2]

Applebaum illustrates the shift with a comparison: in his account, building a minimum viable decentralized exchange or lending protocol five years earlier might have involved raising $3 million, employing five engineers and spending six months on development. Today, a founder might use AI coding tools to build much of that software over a weekend.[1][2] **These are the author's illustrative estimates, not a controlled measurement of software-development productivity.**

The headline shorthand about building a protocol “in an afternoon” should be read in the same spirit. It does not establish that an AI-built system has passed security audits, met regulatory requirements or operated safely with real customer funds. Just as importantly, **a DeFi investment framework is not automatically a theory of enterprise cross-border payments**.

Still, applying the three scarce resources to a business payment reveals a useful question: when writing the software becomes easier, what gives a financial services provider the ability to earn a customer's trust?

## If the payment software works, why might the payment still fail?

An enterprise stablecoin payment has at least two different definitions of completion.

The first is technical completion: a transaction is broadcast, confirmed by the blockchain and the onchain asset transfer succeeds. The second is business completion: the recipient receives usable funds in the agreed form, and the transaction can be reconciled with the underlying order and the applicable compliance documentation.

When a recipient accepts a stablecoin and does not need to convert it, the gap between these milestones may be relatively small. In many trade scenarios, however, a supplier wants local currency in a bank account. The onchain transfer is then just one part of a longer chain: receiving the stablecoin, screening transaction risk, converting into fiat currency, executing the local payout, obtaining bank credit confirmation and reconciling the transaction.

Any one of those stages can prevent the business outcome from being completed.

Consider a **hypothetical** $100,000-equivalent supplier payment. Suppose a payment system can transfer USDC quickly onchain. That does not guarantee sufficient liquidity in the required local currency at the time of conversion. Nor does it guarantee that a receiving bank will process the payout without checking the beneficiary, payment purpose or source of funds. If the downstream payment fails, the business needs to know where the money is, whether it can be returned, who is responsible for investigating and when a meaningful update can be expected.

Software can connect these stages and reduce manual intervention. It cannot make liquidity constraints disappear or force an external financial institution to accept every transaction.

An October 19, 2026 working paper from the Bank for International Settlements (BIS) compares banks, fintech remittance providers and stablecoins as cross-border payment rails. Its findings are more nuanced than a claim that stablecoins are inherently cheaper. Trading, conversion and fiat cash-out can add substantially to end-to-end costs, while liquidity between US dollar stablecoins and non-US currencies is **generally very thin**.[3]

The study also finds that stablecoins may offer more favorable foreign-exchange pricing for transfers from developed markets to **some** emerging-market economies. Crucially, it attributes that advantage to **distortions associated with capital controls, rather than to the underlying technology**. Limited market depth and volatile pricing further constrain the scale at which such transfers can be executed.[3] A temporary pricing advantage in a particular corridor should therefore not be confused with a permanent technological cost advantage.

There is an important scope limitation: the paper examines specified payment paths, currency pairs and transaction sizes. Its findings should not be used as a universal fee estimate for large business-to-business trade payments. But the operating lesson holds: **the cost of the onchain transfer is not the cost of the entire international payment, and technical availability does not equal reliable end-to-end execution**.

That provides a practical context for considering Multicoin's three moats.

## The first moat: why a business keeps trusting the same payment provider

Multicoin uses *distribution* to mean the ability to direct order flow or decide where customer balances move. An institution with a direct customer relationship may influence which underlying services get used, how orders are routed and who captures economic value.[1]

This is tangible in crypto markets, where exchanges, wallet interfaces, trading venues and stablecoin-related services compete for control over customers and transaction flows. Applebaum points to Robinhood's approximately **28 million funded accounts** as an illustration of distribution at scale.[1] That figure shows the potential value of customer access; it does not mean Robinhood itself built or operates every underlying protocol.

Enterprise payments operate differently. A finance team will not move a recurring international payment program simply because an alternative wallet has a more attractive interface.

The questions tend to be operational. Does the provider understand the destination countries and beneficiary types? Can it explain documentation requirements? How are fees and conversion rates established? Can payment records be matched to purchase orders? When something goes wrong, is the division of responsibility clear?

Two providers may support similar chains or connect to similar conversion partners yet produce very different answers.

Multicoin notes that switching a bank or financial services provider may involve opening a new account, repeating identification checks, moving funds through existing rails and reconnecting related services.[1] For a corporate payment program, the transition can also mean repeating business verification, testing receiving accounts, adjusting approval and reconciliation processes, and tolerating a period of uncertainty. Those additional considerations are **this article's application to enterprise workflows**, not evidence from a separate Multicoin study of B2B payment customers.

There are also two forms of retention worth separating. One comes from service quality and a provider's fit with the customer's workflows. The other comes from opaque charges, difficult data exports or deliberately imposed obstacles to leaving. **Our editorial assessment** is that the second may raise short-term switching costs without producing a sustainable trust advantage.

For enterprise payments, the meaningful distribution advantage is not the number of marketing pages or advertising clicks a company can buy. It is the ability to become a provider that businesses with real payment obligations choose to use repeatedly.

## The second moat: available liquidity and the ability to absorb losses are not the same thing

For Multicoin, *capital* is not simply trading volume or a temporary pool of user deposits. The author emphasizes balance-sheet capacity: funds that can support financing, absorb losses and bear risk. AI can produce risk-management code, but it cannot manufacture capital that is prepared to take a loss.[1]

For cross-border payments, the distinction needs to be taken further. There are at least three separate problems.

**Execution liquidity.** If a customer wants to convert a dollar stablecoin into local currency, the provider needs an executable quote and access to funds in the relevant market at the required time. It may arrange that through its own resources, liquidity providers, banks or other financial institutions. Access to partner liquidity is not proof that all the funds sit on the provider's own balance sheet.

**Working-capital requirements.** Settlement schedules, bank operating hours and the timing of different payment networks may not align. Some payout arrangements require funds to be prefunded. Excessive prefunding creates financing costs; insufficient prefunding can prevent or delay execution. This is primarily a treasury and operational funding problem, not a generic claim about financial strength.

**Loss absorption and liability.** If a transaction fails, a counterparty defaults, liquidity contracts abruptly or an operational incident occurs, which entity bears the loss? What do the contracts, safeguards and recovery arrangements actually require? Answering those questions is different from showing that an ordinary conversion can be performed.

A recent security incident illustrates why this distinction matters. Following a serious incident on October 29, 2026, Binance stated in a November 3 update that approximately **$6.34 billion** in digital assets had been affected. According to that same update, the company had set aside funds exceeding the reported loss and had replenished approximately **98%** of affected token assets, with purchases of the remainder still under way.[5] **These are the company's statements at a particular point in time, not independently audited findings.** Replenishment does not mean that all stolen assets were recovered, nor does it establish that the incident had been fully resolved.

The narrower lesson is that responding to major financial losses requires funds that can actually be deployed, along with transparent ongoing communication. A security interface alone cannot perform that function.

A useful stress test for a payment provider is therefore not how it performs on an ordinary day. It is what happens when local-currency liquidity suddenly deteriorates or a payout channel stops processing instructions. Can the provider explain the available alternatives, likely delay, contractual responsibilities and risks to the customer's funds?

The words *smart routing* on a product screen tell us little about the underlying liquidity, partner commitments, exposure limits or incident-response procedures. Technology can detect problems and compare routes faster. It cannot substitute for the institutions and resources that ultimately bear financial risk.

Capital may be a competitive advantage, but **liquidity depth, payment-channel reach and loss-absorption capacity must be evidenced separately**. One should never be used as proof of another.

## The third moat: if blockchain data is public, why does proprietary information matter?

A defining characteristic of public blockchains is that large volumes of transaction history can be independently examined. If anyone can inspect that information, and AI can analyze it efficiently, will differentiated risk models also become easy to copy?

Multicoin draws a more useful line. Public prices, collateral ratios and liquidation records are available to many competitors. What may be more defensible is information that others cannot readily access, together with an ability to use that information to underwrite and manage risk.[1]

The original essay offers a pricing comparison. The DeFi risk curators it discusses charged an average of around **19 basis points**, or **0.19%**, of assets under management. OnRe, whose work involves offchain reinsurance contracts, claims experience and underwriting judgments, used a fee structure of **75 basis points plus a 20% share of returns**.[1][2] These are different products with different risks and revenue structures. Their fee gap cannot be attributed entirely to proprietary data. The comparison does, however, underscore that using generally accessible blockchain information and underwriting risks with legally obtained nonpublic evidence are materially different activities.

That distinction applies to enterprise payments.

A public blockchain record may show when assets moved, which addresses participated and what relationships can be inferred from observable transactions. It will rarely establish on its own which company controls an address, what business activity generated the payment, whether an invoice represents actual delivery or whether a specific transaction complies with the rules applicable to the parties.

Financial institutions may need to combine business due diligence, trade documents, counterparty information, prior incident records and human review before reaching a decision. Some of that information is confidential commercial data or personal information. Its potential value does not create a right to collect, share or train models on it without authorization.

The relevant question is not which company stores the largest customer database. It is whether a provider can use legitimately obtained information to improve decisions and reduce avoidable errors. Can recurring false positives be reviewed through an auditable process? Are controls updated when a new risk pattern emerges? Can failed-payment reasons be fed back into the workflow, rather than disappearing into an uninformative “failed” status?

If such capabilities improve through repeated operation, they may become difficult to replicate. But that remains **a potential advantage to be demonstrated through outcomes**, not an automatic moat conferred by database ownership.

## Trust is not a fourth moat. It is something the first three must earn.

The headline invites a question: is “trust” the fourth moat in Multicoin's framework?

No. The original essay names distribution, capital and proprietary data. It treats risk tolerance as an opening that can help a startup enter a market, not as a fourth permanent moat.[1]

But the essay explicitly says that building a loyal customer base, accumulating balance-sheet resources and developing proprietary data or underwriting expertise require years of relationships, track records and **earning trust**.[1][2] Trust is therefore not an invented fourth category; it is part of the difficult process through which the three moats are built.

The BIS paper makes a related point from a different perspective. Its conclusion places **trust in intermediaries** alongside market liquidity, reliable fiat access and regulatory compliance as factors affecting stablecoins' competitiveness as cross-border payment rails.[3] What this article adds is an enterprise procurement lens: how can a customer test that trust through observable service outcomes?

A business does not directly buy a balance sheet or proprietary data. It sees what those capabilities produce. Is the quote clear? Can the transaction be tracked and reconciled? Are exceptions explained? Are documentation requirements known in advance? Is accountability defined?

Trust is not something a safety slogan can guarantee. It is earned through repeated delivery and can be damaged by a serious failure. Even experienced institutions face cyberattacks, operational errors, channel disruptions and liquidity shocks. Scale, age and registration status alone cannot guarantee that a particular payment will complete without problems.

Nor can regulatory obligations be satisfied simply by writing compliant-looking code. The Financial Action Task Force (FATF), in its July 2026 update on implementation of virtual-asset standards, identifies continuing gaps in translating risk assessments into effective mitigation, making licensing or registration frameworks operational, identifying people or entities conducting virtual-asset service activities, and applying effective risk-based supervision and enforcement.[4]

That report concerns virtual assets and virtual-asset service providers across different jurisdictions. It does **not** mean that every cross-border payments business is subject to the same licensing regime, and it does not establish any particular provider's regulatory status.

The broader lesson is that **compliance is an ongoing operating system of people, controls and review—not a checkbox marked when software goes live**.

A provider seeking to compete on trust should be able to identify the legal entity behind its services, explain the scope of those services, clarify when transactions require screening, document what happens during an exception and tell customers what information they can obtain. Evidence suitable for public release should be made available; sensitive details may require contracts, audits or customer due diligence rather than a marketing page.

## Can new payment providers still compete in the AI era?

If customer relationships, capital and information take years to accumulate, is there any room for new financial businesses?

There is, but a cheaper interface is unlikely to be enough.

AI may lower some development, integration, support and operating costs, enabling smaller teams to pursue narrowly defined problems. Yet copying the interface, connecting to the same partners and competing only on price provides little lasting protection.

Multicoin offers examples of companies entering markets that larger institutions are reluctant or poorly equipped to serve. Project 0 focuses on financing DeFi collateral that conventional prime brokers would generally avoid. USD.ai attempts to underwrite loans backed by GPU hardware, an asset class on which traditional banks have relatively little experience.[1][2]

These examples illustrate an entry strategy: start with unmet or difficult-to-serve needs, then build capabilities around them. They do **not** prove that a specific B2B payment market is underserved.

In cross-border trade, hypotheses worth testing might include an especially complex payout corridor, the need for order-level reconciliation or clearer procedures for documentation and payment exceptions. Those are **commercial hypotheses requiring customer interviews, transaction evidence and sales feedback**—not verified opportunities, and certainly not evidence that any company already has a durable moat.

A new provider must then turn individual solutions into repeatable performance. It needs lasting customer relationships, demonstrable access to funding and payment channels, lawful and useful operational knowledge, and consistent execution. Only through that process can lower software costs become an enduring business advantage.

Multicoin also warns that willingness to take risks is not a sustainable moat by itself. Regulators catch up, and established institutions enter once a market is proven.[1] For payment services, recognizing a market opening cannot be interpreted as permission to bypass applicable rules.

## What businesses should ask their payment providers instead of “What AI do you use?”

Return to the two companies in the opening example. If you are choosing a stablecoin payment provider for international trade, the practical questions have little to do with how quickly its software was written.

Are your destination countries, currencies, counterparties and business activities within the provider's confirmed scope? Does the quoted cost include conversion, payout and any other applicable charges rather than just blockchain fees? Which entity is responsible for each stage between initiating payment and the beneficiary receiving usable funds? What happens if a payment is delayed, rejected, frozen for review or otherwise fails? Can your finance team obtain the records needed for approvals and reconciliation?

These questions lack the excitement of an AI-built lending protocol. They are closer to what a business will actually pay to solve.

Software development is changing, and the distribution of value in financial infrastructure may change with it. But as long as a real international payment depends on liquidity, risk management, compliance judgment and accountable delivery, financial services will not become merely a collection of easily copied code.

**AI can make the entry point to a transaction cheaper and faster. Whether a financial services provider earns trust must still be determined by the outcomes of real transactions.**

---

**References and further reading**

[1] Spencer Applebaum, Multicoin Capital, November 10, 2026, *DeFi Moats in an AI World and the Implications for Value Capture*: https://multicoin.capital/zh/2026/11/10/defi-moats-in-an-ai-world-and-the-implications-for-value-capture/

[2] TechFlow, November 11, 2026, Chinese adaptation of Applebaum's essay: https://www.techflowpost.com/article/35279

[3] Wenxin Du, Catherine Huang and David Scharfstein, BIS Working Paper No. 1385, October 19, 2026, *Competing Rails for Cross-border Payments: Banks, Fintechs, and Stablecoins*: https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins

[4] FATF, July 16, 2026, *Seventh Targeted Update on Implementation of the FATF Standards on Virtual Assets/VASPs*: https://www.fatf-gafi.org/en/publications/Fatfrecommendations/targeted-updated-virtualassets-vasps-2026.html

[5] Binance, November 3, 2026, *Binance October 29 Security Incident: Preliminary Findings and Response Update*. A dated statement from the company, not an independent audit: https://www.binance.com/en/square/post/384328127385979

> Editorial note: This article analyzes industry mechanisms. The hypothetical payment example does not describe a YiPex customer or its transaction performance. Availability of any particular service depends on the relevant business circumstances and compliance review.
