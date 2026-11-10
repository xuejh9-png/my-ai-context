# Why Would Banks Need a Separate Subsidiary to Issue Stablecoins? The Payment Risks Behind Canada's Proposed Rules

> English localization of the owner-approved Chinese V1.2 article, 10 November 2026. Editorial translation and claim-parity checks completed; external legal/compliance sign-off not confirmed. Status: EN_LOCALIZED / BILINGUAL_CONTENT_QA_PASSED / NOT_DEPLOYED. The approved Chinese source is 06_Approved_Article_ZH.md. Citation numbers refer to the shared Evidence Pack.

In November 2026, Canada proposed an unusual requirement: federally regulated banks and other financial institutions wishing to issue stablecoins would have to do so through non-financial institution subsidiaries supervised under the Stablecoin Act.[1]

Banks are already heavily regulated. Why would issuing a digital asset linked to a fiat currency require a separate corporate entity?

The proposal exposes a fundamental tension in stablecoins. **A stablecoin may move on a blockchain, but the promise that it is worth one dollar still depends on real-world assets, institutions and enforceable legal rights.**

An on-chain transfer may settle in minutes. Yet a blockchain continuing to function does not eliminate the consequences of a problem at a bank holding the issuer's reserves, or the inability of a holder to redeem through an eligible channel. USDC's temporary loss of its dollar peg during the Silicon Valley Bank crisis in 2023 is an example.[4][5]

To understand Canada's proposal, we need to follow the entire chain: the legal issuer, reserve assets, redemption channels, issuer controls and the beneficiary's final payment.

## 1. Why put stablecoin issuance in a subsidiary?

The legislative timeline matters.

Canada's Stablecoin Act received royal assent on March 26, 2026. In the Department of Justice's consolidated version current to October 19, its provisions were still marked as not in force, with commencement dates to be set separately. On October 24, the Canada Gazette published draft regulations covering issuer registration, reserves, redemption and risk management, opening a consultation period of approximately 60 days, through December 23. Then, on November 5, Budget 2026 proposed amendments that would require federally regulated financial institutions to issue stablecoins through non-financial institution subsidiaries regulated under the Act, while extending the framework to foreign financial institutions not subject to prudential regulation in Canada.[1][2][3]

**This is a proposed legislative change, not a new prohibition that came into force on November 5.** The current draft regulations are intended to take effect in fall 2027, but that target date must not automatically be treated as the commencement date for the additional budget proposal.[2]

Why a subsidiary? Start with the scope of the legislation. Section 12 of the Stablecoin Act generally excludes financial institutions as issuers from the Act's application, subject to its qualifications, whereas non-financial institution issuers would fall under registration and supervision by the Bank of Canada.[2][3] The budget's proposed approach would bring issuance by a federally regulated financial group into the stablecoin-issuer regime through a qualifying non-financial subsidiary. **The point is to make the activity subject to the applicable reserve, redemption and oversight requirements, rather than treating a bank's existing status as a substitute for the rules governing stablecoin issuance.**[1]

This remains a proposal. A separate subsidiary does not automatically prove that the banking group is fully insulated from risk, or that reserves would be protected under every form of insolvency or market stress.

The harder questions are practical. When an issuer promises redemption at par, where are the funds? What happens to a holder's rights if the issuer or the institution safeguarding the reserves fails?

Budget 2026 also says the government will continue discussing consumer protections in the insolvency of a stablecoin issuer or custodian. Such protection is still a subject of policy development, not a reason to assume those risks have already been eliminated.[1]

Treating a stablecoin as if it were a bank deposit obscures the difference. The two need not confer the same rights, be subject to the same rules, or benefit from the same deposit insurance. Canada's proposed regulations would also prohibit issuers from advertising a stablecoin as a deposit protected by public deposit insurance or guaranteed by the government.[2]

**A bank's involvement does not automatically give stablecoin holders the legal protections of depositors.** Canada's proposal is about which regulatory framework governs the issuance activity and who is accountable when something goes wrong.

## 2. Why might 1:1 reserves still be insufficient?

The basic promise of many fiat-backed stablecoins sounds straightforward: each token in circulation is supported by assets of equivalent value.

But having assets, being able to liquidate them and being able to redeem tokens are three different things.

Imagine an issuer with one billion dollar-referenced tokens outstanding and reserves valued at USD 1 billion. If the value of its assets fluctuates, or a large part of the portfolio cannot be sold quickly, the issuer may still face liquidity pressure.

That is why regulators look beyond reserve quantity to asset quality and how the reserve is managed.

Canada's October draft would require the market value of the reserve at the end of each day to be at least equal to the par value of outstanding stablecoins. Eligible assets are restricted to categories including demand deposits and cash; government debt securities with no more than three months remaining to maturity; qualifying reverse repurchase agreements with a one-business-day term; and money market funds composed of eligible reserve assets.[2]

These restrictions are designed to reduce the risk that reserves cannot be converted into cash during a rush to redeem. They do not guarantee that losses or delays can never occur.

The next questions concern custody and legal separation. Who holds the reserves? Are they separate from the issuer's own assets and from reserves backing its other stablecoins? In insolvency, will the relevant ownership interests and creditor priorities be legally recognized?

A single reserve-ratio chart cannot answer those questions.

Core statutory requirements on segregation and the duties of qualified custodians are addressed in the Stablecoin Act. The accompanying draft regulations would further limit qualified custodians to financial institutions constituted under Canadian federal or provincial law, generally excluding entities established only outside Canada from that statutory role.[2][3] This applies to custody arrangements within the proposed Canadian regime; it is not a general ban on foreign custodians around the world.

The budget's continuing work on issuer and custodian insolvency protections illustrates the point.[1] The adequacy of reserves depends on how asset quality, liquidity, enforceable separation and insolvency procedures fit together.

## 3. The blockchain kept running. Why did USDC fall to around USD 0.88?

On March 10, 2023, US regulators closed Silicon Valley Bank. Circle subsequently disclosed that approximately USD 3.3 billion of USDC reserves were held there, representing around 8% of its total USDC reserves at the time.[4]

Markets reacted quickly. Reuters, citing contemporaneous CoinGecko pricing, reported that USDC fell to approximately USD 0.88 on March 11. That figure reflects a particular source and observation point, not a universal low across every trading venue.[5]

The underlying blockchains had not stopped processing transactions because the bank failed. The risk was off-chain: uncertainty over whether the issuer could recover bank deposits supporting the reserve, and therefore whether redemption requests could be met on time.

The episode highlights two different prices for a stablecoin.

One is the par redemption value the issuer offers under its applicable terms. The other is the price determined by buyers and sellers on secondary trading venues.

Under normal conditions, eligible participants may buy discounted tokens and redeem them through the issuer, helping the market price move back toward one dollar. But that mechanism relies on direct redemption access, eligible account holders, operating banking rails and sufficient working capital.

When those conditions are disrupted and holders rush to sell, the secondary-market price can diverge from par.

On March 12, 2023, the US Treasury, Federal Reserve and FDIC announced a systemic-risk-exception response to Silicon Valley Bank, protecting all depositors. The agencies stated that losses associated with the protection of uninsured deposits would be recovered through a special assessment on banks rather than borne by taxpayers. Circle subsequently said that its USD 3.3 billion deposit would be fully available, and USDC's price moved back toward its peg.[4][6]

**That response is not a standing government guarantee for future stablecoin losses.** It depended on the circumstances and decisions surrounding that particular US bank failure.

Consider a hypothetical importer holding 100,000 USDC to pay a supplier in dollars. If the available immediate market quote were USD 0.90 per USDC, converting the full balance at that price would yield approximately USD 90,000 before fees. The business could wait or explore another compliant conversion channel, but its contractual payment deadline might not allow it to wait.

This does not mean every business would incur a 10% loss during a depeg. It means **even when the reserves ultimately avoid a permanent loss, a temporary price dislocation or inability to redeem promptly can create real operating costs.**

## 4. If an issuer promises 1:1 redemption, why can't every holder exchange tokens directly for dollars?

One easily overlooked question is who qualifies to redeem.

Circle's USDC Terms, updated October 15, 2026, apply to USDC holders outside the European Economic Area. They distinguish between users with an eligible Circle Mint account and those who merely hold USDC. Direct dollar redemption with Circle requires an eligible Circle Mint account in good standing. Simply holding USDC in a wallet does not grant every person direct access to that service.[7]

A holder without direct access may still be able to sell USDC in the market. But selling on a secondary market is not the same transaction as redeeming directly with the issuer.

The first depends on the price and service offered at that moment by trading venues, payment providers or liquidity providers. The second depends on the issuer's terms, account eligibility, jurisdiction and compliance checks.

Canada's proposed regulations set out a more detailed statutory redemption framework. Under draft section 15(1), an issuer would generally be required to redeem at the reference currency's par value regardless of the amount, charge no more than 1% in redemption fees, and complete redemption within three business days of a request. The accompanying regulatory impact analysis describes this period in terms of liquidating reserve assets and initiating a fiat transfer. That explanation should not be read as a guarantee that the final beneficiary of a cross-border payment would receive funds in their bank account within three days.[2]

**The proposed deadline has a specific exception.** Draft section 15(2) would allow an issuer to limit daily redemption amounts when a shortfall of liquidity in the markets for reserve assets prevents it from satisfying all redemption requests. Section 16 would require the issuer's redemption policy to disclose the circumstances in which limits could apply.[2] This is a conditional exception, not a general permission to suspend redemptions at will.

The Canadian proposal and Circle's terms in other jurisdictions do not automatically govern one another. They are useful to compare because they illustrate the same distinction: **a one-dollar reference value and a particular holder's ability to obtain one dollar can be separated by eligibility, process, pricing and time.**

## 5. Is an issuer's ability to freeze stablecoins a safeguard or another risk?

Another difficult question is the power to restrict token transfers.

Some centrally issued stablecoins provide mechanisms, through their token contracts and service terms, to restrict transfers involving specified addresses. Circle's USDC Terms state that it may block transfers involving certain addresses under applicable policies or legal requirements and take freezing or other actions in relevant circumstances.[7]

This differs from native assets such as bitcoin, which do not have a token issuer contract that can freeze all address balances under an issuer's policy. Nevertheless, miners, exchanges and custodians may apply screening or restrictions in the parts of the process they control. Native assets should not be described as entirely beyond all constraints.

There are at least four important limitations to the concept of freezing.

First, **freezing does not reverse a confirmed on-chain transaction**. Circle's terms also explain that USDC sent to a third-party address generally cannot simply be recalled by Circle.[7]

Second, **a freeze is not the same as restitution**. Identifying suspicious funds, preventing further movement, establishing legal ownership and returning assets to a victim are separate steps.

Third, control powers carry compliance implications for legitimate businesses. Restrictions may help prevent suspected illicit proceeds from moving further, but related reviews can also delay the availability or use of funds in ordinary commercial transactions.

Fourth, consequences may be more serious in specific circumstances. Circle's terms state that holders associated with activity it considers unlawful or in breach of its terms could, in some cases, lose rights associated with USDC, including redemption rights. Valid government legal orders can also require freezing or surrender of related reserve dollars.[7] **This does not mean every reviewed transaction results in confiscation or a permanent loss of redemption rights.**

In its March 2026 report, FATF discussed the risk of stablecoins being exploited for illicit finance and identified risk-based freezing, list controls and redemption due diligence among potential mitigation measures.[8]

For a business, the useful question is not whether freezing is inherently good or bad. It is: **what triggers a restriction, who can impose it, what review or challenge process exists, and how should the company handle a disrupted payment obligation?**

A payment arrangement that can explain these issues is more useful than a blanket assertion that funds are “safe.”

## 6. After an on-chain transfer succeeds, what can still go wrong with a cross-border payment?

Suppose a trading company needs to pay an overseas supplier USD 100,000 and plans to send USDC through an appropriate service channel for conversion into fiat currency and final delivery.

To the treasury team, a wallet status reading “successful” establishes only that the blockchain leg has reached its relevant confirmation state. The commercial objective is for the supplier to receive the agreed currency and amount under the contract, and for the business to reconcile the payment against the correct obligation.

The company therefore needs to examine four distinct layers.

**Issuance and redemption.** Who issues the USDC and where are reserves held? Can the company redeem directly, or does it need an eligible conversion provider? It should confirm exposure to price dislocations, eligibility requirements and when funds will actually be available.

**Wallets and on-chain execution.** Have the token, network and destination address been verified? Who can authorize and execute a large transfer? If an address is wrong or a key is compromised, which mitigations remain possible and which transfers cannot be reversed?

**Compliance and source of funds.** Who is the counterparty, and which genuine contract or order does the payment represent? On-chain risk signals need to be assessed alongside identity and transaction context. A risk score is not itself a legal finding of wrongdoing.

**Conversion and final settlement.** Is the exchange quote clear, including its validity period? What happens if liquidity is constrained or a bank requires additional review? Completion should be checked against the currency, amount, timing and underlying order recorded by the supplier, not just a transaction hash.

Different parties carry different responsibilities along this route. An issuer does not automatically perform every downstream payment function; neither can a payment service provider guarantee every aspect of an issuer's reserves or redemption performance. A company should assess the actors in its specific payment chain separately.

This is why enterprise stablecoin payments cannot be reduced to a claim about transfer speed.

For repeat business use, what matters more is whether usable funds reach the intended recipient on acceptable terms, whether exceptions can be detected and resolved, whether records can be traced, and whether every service operates within its contractual and regulatory limits.

## 7. As stablecoins enter ordinary business payments, traditional finance matters more, not less

Canada's proposal alone cannot predict short-term market prices or determine how stablecoin liquidity as a whole will change.

What it does reveal is a regulatory logic: even if value moves over a blockchain, issuance, reserves, custody, redemption and holder protections still require institutions and enforceable rules.

The USDC depeg in 2023 showed how an off-chain bank failure could affect the price of a stablecoin. Circle's terms show why direct redemption should not be assumed to be available to every holder. Issuer control powers demonstrate that mechanisms useful in financial-crime risk management also create responsibilities and constraints.

Together, they point to a practical conclusion:

**Stablecoins can change the technical route by which money moves across borders. They do not automatically remove credit, liquidity, operational or compliance risk.**

An enterprise is not choosing a piece of blockchain code in isolation. It is choosing an end-to-end payment path. The better test is not how quickly one transaction is confirmed, but whether funds can reliably reach the right destination within an acceptable range of risk, cost and time.

---

**Sources**

[1] Canada, Budget 2026, Chapter 1: https://budget.canada.ca/2026/report-rapport/chap1-en.html  
[2] Canada Gazette, proposed Stablecoin Regulations, October 24, 2026: https://gazette.gc.ca/rp-pr/p1/2026/2026-10-24/html/reg1-eng.html  
[3] Department of Justice Canada, Stablecoin Act: https://laws.justice.gc.ca/eng/acts/s-15.9/FullText.html  
[4] Circle, statement on SVB reserves, March 12, 2023: https://www.circle.com/pressroom/3-3-billion-of-usdc-reserve-risk-removed-dollar-de-peg-closes  
[5] Reuters report on USDC's depeg, March 11, 2023 (via Kitco): https://www.kitco.com/news/off-the-wire/2023-03-11/stablecoin-usdc-breaks-dollar-peg-after-revealing-33-bln-silicon  
[6] FDIC, joint agency statement, March 12, 2023: https://www.fdic.gov/news/press-releases/2023/pr23017.html  
[7] Circle, USDC Terms (updated October 15, 2026): https://www.circle.com/legal/usdc-terms  
[8] FATF, report on stablecoins and unhosted wallets, March 3, 2026: https://www.fatf-gafi.org/en/publications/Virtualassets/targeted-report-stablecoins-unhosted-wallets.html
