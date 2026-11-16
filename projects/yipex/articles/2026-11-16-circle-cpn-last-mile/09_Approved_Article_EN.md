# Circle's Payments Network Exceeds $58 Billion in Annualized Volume. Who Delivers the Last Mile of Stablecoin Cross-Border Payments?

> English localization V1.0 | Source: approved Chinese V1.1, November 16, 2026 | Editorial source version, not authorization to publish
>
> Information cutoff: November 16, 2026. References [1]–[7] are listed below. Statements about potential changes in the competitive landscape are analysis, not established outcomes.

Moving money from one blockchain address to another is not the same as ensuring that an overseas supplier receives usable funds in a local bank account.

During its third-quarter earnings call on November 4, 2026, Circle reported that the **Circle Payments Network (CPN) had exceeded $58 billion in annualized total payment volume (TPV) as of October 30**. The comparable figure had been approximately $23 billion on July 31 and $41.3 billion on September 30.[1] For an institutional payments network introduced in 2025, that represents rapid expansion.

The measurement matters as much as the headline. **The $58 billion is not cumulative payment volume and does not mean Circle has already processed $58 billion in payments over the full year 2026.** It annualizes the volume processed over the most recent 30 days, making it a snapshot of the network's recent run rate. Circle also reported that 205 financial institutions had enrolled in CPN-related products as of September 30, 2026. Enrollment is not the same as quarterly activity, and it does not establish that all 205 institutions were regularly processing cross-border transactions.[1]

The strategic developments are arguably as important as the growth figures. In 2026, Circle introduced CPN Managed Payments and announced an agreement to acquire Tazapay, a cross-border payments infrastructure company. The former aims to spare eligible payment providers from managing every component of stablecoin infrastructure themselves. The latter would add local banking relationships, collection capabilities and fiat payout infrastructure, subject to the transaction actually closing.[3][4]

These developments bring a longstanding question into focus: **If stablecoins can move value quickly onchain, who performs the offchain foreign-exchange conversion, compliance checks and final local payout? And as an issuer moves to integrate these capabilities, what value remains for independent cross-border payment providers?**

## 1. What Does $58 Billion Mean? From Issuing Stablecoins to Operating a Payments Network

To understand CPN, we first need to separate the volume of stablecoins moving on public blockchains from the volume of payments handled by a network for its customers.

Stablecoins can circulate through exchange trading, onchain lending, asset management, internal institutional transfers and payments. The same token can change hands repeatedly and generate substantial onchain transaction activity. Consequently, even very large aggregate USDC onchain volume does not demonstrate that an equivalent amount of trade payments has been delivered through Circle's payments network.

CPN reports a different metric: annualized total payment volume, or **annualized TPV**, associated with the payments network. Circle's figures were approximately $23 billion as of July 31, $41.3 billion as of September 30 and more than $58 billion as of October 30, 2026.[1] They are run-rate snapshots from different dates—not additive flows—and they cannot be combined with overall USDC onchain transaction volume.

Circle also said it had launched CPN on the Arc mainnet and designated Arc as CPN's **preferred settlement layer**.[1] Preferred does not mean that every existing payment has moved to Arc. Nor does it eliminate the need for local fiat delivery, which remains the focus of this article.

The 205 enrolled institutions likewise indicate progress in network adoption, not the number of institutions actively transacting. A footnote on page 7 of Circle's third-quarter earnings presentation defines the figure across five CPN-related product categories: Stablecoin Payins, Stablecoin Payouts, Managed Payments, Treasury Management and Fiat Payouts, enrolled since CPN's launch and counted as of September 30, 2026.[1] It would therefore be incorrect to say that “205 banks are already sending payments through the same cross-border route” or to infer an active-customer ratio from that number.

What would distinguish a functioning commercial payments network from a technical demonstration? At least three forms of evidence are relevant.

**First, meaningful payment flow.** Annualizing the latest 30 days provides evidence of recent network throughput. But the public figure does not reveal complete corridor-level transaction counts, the number of active institutions or actual beneficiary payout performance.

**Second, evidence of real customer usage.** In a case study published by Circle, HIFI had processed more than $100 million in payments through CPN as of March 2026, using the network to reach local payment rails including Mexico's SPEI and Brazil's PIX.[5] This is more concrete than a membership count. However, it is a Circle-published customer example, not an independent measure of average network performance.

**Third, a route from payment flow to commercial revenue.** During the third-quarter earnings call, Circle's management discussed monetizing CPN payment flows and future revenue opportunities.[1] This should not be interpreted as meaning that the network had previously been free and only then began charging. Circle's 2025 participant guide already described country-group-based network fees expressed in basis points, alongside beneficiary financial institution (BFI) payout and foreign-exchange charges and onchain gas costs.[2] Management's commercial expectations do not establish that CPN is profitable or reveal its net margin.

Taken together, these signals suggest that **CPN has moved beyond a proof of concept toward a network with real payment activity and a developing revenue model**. Payment volume, profitability, active institution counts and transaction-level economics nevertheless remain different measures.

## 2. How a Cross-Border Payment Moves Through CPN: Onchain Settlement Is Only One Step

Consider an importer that needs to pay a supplier in Brazil. The importer wants to know how much it will pay, how many Brazilian reais the supplier will ultimately receive, when the money becomes available and who will resolve problems if the payment fails. It generally does not want its finance team to maintain wallets, source liquidity and integrate separately with a blockchain network and Brazilian banks.

Circle's CPN participant guide describes a typical institution-to-institution payment arrangement.[2] Two key participants are the **originating financial institution (OFI)** and the **beneficiary financial institution (BFI)**.

The corporate payer first instructs the OFI to make a payment. The OFI is responsible for understanding its customer, checking the payment requirements and requesting a quote for the destination. Potential local payout institutions may differ in exchange rates, fees and supported delivery methods. CPN helps coordinate available options based on participating institutions' operating preferences. The OFI then presents a quote to its corporate customer that includes the OFI's own charges.

Once the business accepts the quote, the OFI communicates the required payment and beneficiary details to the receiving side. Where applicable, participating institutions must address customer identification, counterparty checks and Travel Rule obligations. Circle describes the coordination of sensitive customer information through **encrypted offchain messaging**—not the publication of all identity records, contracts and compliance data on a public blockchain.[2]

Under the selected settlement arrangement, the originating institution then settles using stablecoins. The BFI receives the stablecoins, performs the necessary conversion into local currency and uses supported local banking or payment channels to deliver the funds to the final beneficiary. Status and confirmation messages help the participating institutions reconcile the transaction.[2]

The blockchain can improve **parts of the value-transfer and inter-institution settlement process**. It does not automatically conduct customer due diligence, supply local fiat liquidity or credit a beneficiary's bank account. Even after onchain confirmation, the receiving institution may still need to perform conversion, local payment processing, risk checks or exception handling.

This separation of responsibilities is also why CPN should not simply be described as replacing every payment provider. In the illustrative institution-to-institution model, the OFI and BFI retain customer relationships and their respective responsibilities for quoting, payment execution and compliance. CPN provides network connectivity and coordination. The legal disclosures accompanying Circle's HIFI case study also distinguish the network services provided by Circle Technology Services from transactions between participating financial institutions.[5]

That description, however, does **not** mean Circle never handles funds under any product. CPN Managed Payments, introduced in April 2026, offers a different integration model. Eligible institutions can operate at the fiat endpoints while Circle handles elements of stablecoin minting and redemption, wallets, payment orchestration and associated compliance and onchain infrastructure.[3] Institution-to-institution networking and managed payments are different service arrangements; they should not be depicted as one universal custody or funds-flow model.

For the corporate customer, this product differentiation points to a broader change: stablecoin settlement could increasingly become a back-end component of business payments. The decisive questions then become **who accepts the payment instruction, who is accountable for delivery, who quotes the final amount and who owns the resolution process if something goes wrong**.

## 3. If Onchain Settlement Is Fast, Why Can Cross-Border Payments Still Be Slow, Expensive or Uncertain?

A common claim about stablecoin payments is that a transfer can settle in seconds. A business, however, is not purchasing an onchain confirmation time in isolation. It is buying an **end-to-end outcome**, from payment initiation to funds that the beneficiary can actually use.

**Start with the full cost.** Blockchain gas fees are only one possible component of a cross-border payment. The total can also include funding costs, FX spreads, the beneficiary's withdrawal or payout fees, local clearing charges and account or operational service fees. Low onchain fees establish a cheaper customer outcome only when the other components are measured on a comparable basis. The benchmark should not be limited to an expensive bank wire; it should also include quotations actually available from fintech money-transfer operators and other providers serving the same corridor.

A Bank for International Settlements (BIS) working paper published on October 19, 2026, *Competing rails for cross-border payments: banks, fintechs, and stablecoins*, compares costs across bank, fintech transfer and stablecoin pathways.[6] It finds that converting stablecoins into fiat currency continues to depend on exchanges and other intermediaries. Trading, conversion and off-ramp charges can raise the total cost, while insufficient market depth between dollar stablecoins and some local currencies can constrain transaction size and quote quality.

The same study also finds that fintech money-transfer operators have substantially reduced costs relative to retail bank wires. In its sample, the median cost of a $10,000 transfer originating in the United States to certain developed-market currency groups was approximately **$40–$60**. That finding is based primarily on remittance-market data and its tested transfer sizes. **It must not be presented as the prevailing price of a large business-to-business trade payment.**[6]

None of this rules out stablecoins being competitively priced in specific corridors. The BIS paper identifies potentially favorable FX pricing on some transfers from developed markets to emerging-market economies. It also makes an important causal distinction: **those pricing advantages can reflect distortions created by capital controls, rather than lower conversion costs inherently produced by blockchain technology**. Limited market depth and price volatility further constrain scalability. The findings therefore cannot support a general claim that stablecoins beat established payment providers in every country or at every transaction size.[6]

**Next, distinguish settlement time from funds availability.** An onchain transfer being confirmed does not mean that the supplier's bank account has been credited immediately. The receiving institution needs sufficient local-currency liquidity, an operational payout channel and valid beneficiary details. Banking arrangements, local payment-system rules, account verification and risk controls can all affect the time at which money becomes available. Performance may vary substantially by destination, currency and payout method.

**Finally, account for failed payments and exceptions.** A corporate transfer may encounter incorrect beneficiary information, a risk-control hold, a rejection from the receiving bank, an expired FX quote or a request for additional trade documentation. An onchain transfer can succeed while the end-to-end payment still fails. Where the original blockchain transfer cannot simply be reversed, tracking the funds, investigating the problem and arranging a return or replacement transaction become particularly important.

For that reason, businesses evaluating payment solutions should ask at least four questions, rather than focusing only on gas fees or blockchain confirmation speed:

1. **What amount will the beneficiary actually receive?** Does the quote cover funding, conversion, network and local payout costs? Under what conditions does the quote remain valid?
2. **When will the funds actually be usable?** Does a provider's claim of “real time” refer to onchain confirmation, receipt by the BFI or funds available in the supplier's bank account?
3. **What happens if the payment fails?** Which legal or operating entity investigates, requests supporting information, arranges a refund or resubmits a payment? Can the customer track the payment through the whole process?
4. **Can the provider legally and reliably serve the target corridor?** A headline country-coverage number is not enough. The actual transaction purpose, currency, payout method and relevant locally authorized entity matter.

The commercial value of a payment provider should not stop at moving a stablecoin into another wallet. It lies in turning cost, timing, accountability and exception handling into a payment service the customer can understand, verify and manage.

## 4. Why Circle Wants Tazapay: The Last Mile and a Changing Division of Labor

On September 8, 2026, Circle announced that it had entered into a definitive agreement to acquire Tazapay, a Singapore-based provider of B2B cross-border payment infrastructure. Circle described Tazapay as having more than **$25 billion in annualized payment volume**, more than **60 banking and fintech partners** and local payout coverage across **more than 100 markets**. The disclosed payment-volume and network-scale figures were measured as of July 31, 2026. Circle also stated that approximately **60% of Tazapay's transaction volume involved stablecoins**.[4]

In its third-quarter earnings call and earnings presentation, Circle disclosed a proposed transaction consideration benchmark of approximately **$400 million in Circle Class A common stock**, subject to the transaction's contractual terms and closing conditions.[1]

Two limitations are essential. **First**, these are Tazapay's disclosed metrics, not additional completed CPN transactions. They cannot simply be added to CPN's $58 billion annualized TPV to produce a consolidated “Circle payment volume.” **Second**, the acquisition was expected to close in 2027, subject to regulatory approvals and other closing conditions. As of this article's November 16, 2026 information cutoff, it was an announced agreement—not an acquisition that had already closed.[4]

Why would a stablecoin issuer want to acquire this sort of company?

Stablecoin issuance addresses the creation, redemption and core liquidity of digital dollars. A payment network addresses how financial institutions find counterparties, coordinate information and settle obligations. **Local payment infrastructure solves a different set of problems:** which local partners can be relied upon, where local-currency liquidity comes from, how domestic clearing networks are accessed and how operational and compliance requirements differ across markets.

A global payment network cannot therefore be evaluated solely by the number of blockchains it supports. Delivering a usable payment still depends on local banking connectivity and operational execution. Tazapay's potential value to Circle is not just a set of APIs; it includes local financial relationships, payment rails and experience serving payment institutions.

If the transaction closes and the businesses are successfully integrated, Circle **could** reduce its dependence on external last-mile partners and expand the range of services it can provide directly, including to users of Managed Payments. This is an interpretation of the acquisition's strategic rationale, **not** evidence of achieved integration benefits.

For existing cross-border payment fintechs, the signal cuts both ways. A unified network can make it easier to reach new corridors without building every local integration independently. Circle's HIFI case illustrates the appeal of accessing multiple domestic payment systems through a coordinated network.[5] At the same time, if the operator of that network expands into local clearing, pricing and customer-facing services, providers whose economics depend mainly on connecting and reselling those capabilities may face stronger competition.

As a result, “who delivers the last mile?” is increasingly a question about **who controls local payment capability, who owns the customer relationship, who is accountable for delivery and who can sustain a viable margin**.

## 5. Will Payment Providers Be Displaced? The Differentiator Is Not Simply Having a Blockchain Connection

It is premature to conclude that stablecoin issuers will replace payment service providers across the board. Cross-border payments are not a market that can be unified by blockchain throughput alone. Businesses have different payment structures, documentation requirements, acceptable risks and preferred beneficiary methods. The qualifications and operational capabilities of local institutions also vary.

The opposite assumption is risky as well: owning one or two local payment connections does not necessarily provide permanent protection from platform consolidation. Networks such as CPN may standardize connections that previously demanded extensive bilateral integrations, manual coordination and several intermediaries.

**Owning a local payment rail and being able to deliver reliably are not competing explanations of value.** Reliable execution often depends precisely on access to that rail, local funding arrangements and an appropriate regulated entity. As larger platforms integrate these assets, independent providers may need to demonstrate incremental value in poorly served corridors, complex trade scenarios, exception handling and the customer's operating workflow.

It is useful to distinguish three levels of capability.

**Level one: access.** An institution can connect to a chain or API and initiate a payment. This is necessary, but not necessarily a durable competitive advantage. In standardized corridors, customers are likely to compare fees, coverage and integration effort.

**Level two: dependable execution.** What happens when local liquidity becomes scarce, a bank channel is temporarily unavailable, a transaction is flagged for review or a large batch of payments must be processed at once? Can the provider offer a workable alternative quote, manage failed transfers and returns, and give the customer an auditable status trail? Such outcomes are often closer to what enterprises need than the speed of an isolated onchain transaction.

**Level three: solving operating problems for the business.** How can a company link trade orders to movements of funds, split and reconcile multiple payments, control approval authority and verify that the correct supplier received the correct amount? Some of these capabilities can be supplied by a payment provider; others may come from the enterprise software platform or partnerships between payment networks and application providers. Their value ultimately has to be tested through customer use and transaction outcomes.

The resulting market need not divide neatly into companies that compete with Circle and companies that cooperate with it. A payment provider may use one network to reach new corridors while supplying local execution services to other networks in the markets it knows best. It may also compete directly with a vertically integrated platform for the same enterprise accounts.

The decisive questions are measurable: **Is the total cost competitive on the customer's target route? Can the provider demonstrate payment success and effective exception handling? And will customers continue to pay for a more complete operating workflow?**

For a corporate buyer, this argues against comparing headline fees alone. A better evaluation tests providers under equivalent conditions—same payment size, destination, payout method and observation period—and records the amount actually delivered, time to usable receipt, failure rate, causes of exceptions and quality of support.

## 6. From Settlement Networks to Business Payments: Who Will Own the Last Mile?

**Who delivers the last mile in a stablecoin cross-border payment?** In CPN's typical institution-to-institution model today, it is primarily the **beneficiary financial institution (BFI)**, with the relevant local qualifications, funding and clearing connections, that converts funds and executes the final local payout. The **originating financial institution (OFI)** handles the customer-facing payment initiation and quotation, while CPN coordinates and connects the institutions.[2]

That division of labor may evolve. Circle's proposed acquisition of Tazapay, with a consideration benchmark of roughly **$400 million in stock**, indicates an intention to integrate more local delivery capacity into its own payments infrastructure. **At the November 16, 2026 cutoff, this remained a proposed transaction, not an achieved integration.**[1][4]

The proposed price is evidence of a capital-allocation decision and strategic intent. It is **not** a valuation of the entire last-mile payments market, and it cannot establish the future margin of these services. CPN's $58 billion annualized run rate shows meaningful network activity, but does not prove that CPN is cheaper than fintech alternatives in every corridor. The BIS study likewise underscores that conversion, funding, local compliance and exception handling continue to shape the end-to-end customer experience.[1][6]

For businesses engaged in cross-border trade, the central question is not how many blockchains a provider lists in its marketing material. It is whether a particular payment can be delivered in a legally supported corridor at a comparable all-in cost, with clear accountability and traceable exception handling.

YiPex's existing external product materials describe capabilities in business USDC collection, conversion, off-ramping, local payouts and split payments. That description identifies categories covered in those materials; **it is not a commitment to provide any particular country corridor, currency pair, fee or delivery time**.[7]

**The next phase of payments infrastructure competition may increasingly be decided by who can turn onchain settlement into a local payout that an enterprise can actually verify.**

---

## References and Source-Scope Notes

[1] Circle, *Q3 2026 Earnings Call Transcript*, November 4, 2026: https://s206.q4cdn.com/265218871/files/doc_earnings/2026/q3/transcript/Q326-Earnings-Transcript.pdf . Q3 2026 earnings release (September 30 annualized TPV): https://www.sec.gov/Archives/edgar/data/1876042/000187604226000309/finalq3epr-110326.htm . Q3 earnings presentation (page 7: 205 institutions, product-category footnote and Arc; page 8: proposed Tazapay consideration and reporting dates): https://s206.q4cdn.com/265218871/files/doc_earnings/2026/q3/presentation/3Q26-Earnings-Presentation.pdf .

[2] Circle, *Circle Payments Network: A Concise Field Guide for Prospective Network Participants*, November 7, 2025: https://www.circle.com/blog/circle-payments-network-cpn-a-concise-field-guide-for-prospective-network-participants .

[3] Circle, *Circle Launches CPN Managed Payments*, April 8, 2026: https://www.circle.com/pressroom/circle-launches-cpn-managed-payments-a-full-stack-platform-for-seamless-stablecoin-settlement .

[4] Circle, *Agreement to Acquire Tazapay*, September 8, 2026: https://investor.circle.com/news/news-details/2026/Circle-Expands-Global-Payments-Infrastructure-with-Agreement-to-Acquire-Singapore-Based-Cross-Border-Payments-Platform-Tazapay/ .

[5] Circle, *HIFI Scales Stablecoin Developer Infrastructure with CPN*, case figures reported through March 2026: https://www.circle.com/pt-br/case-studies/hifi .

[6] Bank for International Settlements, *Competing Rails for Cross-Border Payments: Banks, Fintechs, and Stablecoins*, Working Paper 1385, October 19, 2026: https://www.bis.org/publications/working-paper-1385-competing-rails-crossborder-payments-banks-fintechs-and-stablecoins .

[7] YiPex, *Company and Product Introduction (2026)*, external-facing corporate deck, retained as an **internal editorial source**. Product descriptions require a fresh check against approved public claims before implementation. **Do not publish this internal-source annotation or imply any unverified relationship with Circle or Tazapay.**

Original story lead, retained for provenance only: TechFlow, November 16, 2026, https://www.techflowpost.com/article/35384 . This article does not rely on unverified figures from that secondary report.