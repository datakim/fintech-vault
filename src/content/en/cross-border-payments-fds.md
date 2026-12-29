---
title: "[FDS] Six Ways to Send Money Abroad, and Where Fraud Checks Should Look"
description: "Cards, bank wires, closed loops, money transfer firms, stablecoins and linked instant payments. What happens to S$1,000 on its way from Singapore to the Philippines, what a fraud team can check along the way, and where graph analysis helps."
pubDatetime: 2026-12-29T19:00:00Z
tags:
  - fds
  - fraud-detection
  - payments
  - fintech
koSlug: cross-border-payments-fds
---

Neobankster recently published a neat chart that sorts cross-border payments into six models. It shows how the money travels. I work on fraud, so I redrew the chart to show how late you can still stop a payment and what to check before then.

![Six ways to send money abroad, with the step where fraud checks matter most](/xborder-six-en.svg)

I made one swap. The original had multi-rail platforms, which mostly pick between the other models, so I dropped them and added linked instant payment systems.

To compare the six, I follow S\$1,000 from Singapore to someone in the Philippines, who gets PHP 45,000. The exchange rate is made up and fees are ignored. I've made up the detection thresholds too, unless there's a link to a source. You'll want to work those out from your own data.

## Cards

Someone in Singapore books a hotel in the Philippines for PHP 45,000 on a credit card. The hotel asks for approval and the card issuer answers within seconds. No money has moved at that point. The issuer has only set aside part of the credit limit, and the hotel is paid some days later, after the transaction settles. If the cardholder says the payment wasn't theirs, a dispute can pull the money back.

The first thing to look for is card testing, where a criminal tries stolen numbers to see which ones still work. Say one device attempts 20 cards in ten minutes for a dollar each, and 17 are declined. Look at each card and you see a single small payment. Count by device, IP address or email and the pattern is obvious. Stripe [warns](https://docs.stripe.com/disputes/prevention/card-testing) that one signal such as IP is usually not enough, so decline rates and nonsense names or emails belong in the mix too.

Country mismatch is trickier. In Stripe you can block it with one line, [`Block if :card_country: != :ip_country:`](https://docs.stripe.com/radar/rules/reference), but you'll catch quite a few people on holiday abroad as well. If you haven't seen the card before or the amount is unusually large, you can request 3D Secure instead. The issuer may then ask the cardholder to confirm the payment. Once a payment is authenticated this way, liability for fraud disputes [typically moves from the seller to the issuer](https://docs.stripe.com/radar/rules).

## Bank wires

A wire is a chain of ledger entries. The sending bank takes S\$1,000 from the customer's account and sends a payment message over Swift. A correspondent bank that holds accounts for both sides debits one and credits the other. The receiving bank then puts PHP 45,000 in the recipient's account.

For business payments, a big problem is business email compromise, or BEC, where the fraudster typically poses as a supplier or an executive. The FBI received [24,768 BEC complaints in 2025, with losses above \$3 billion](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf). Picture a supplier you have paid all year. An email says they have changed banks and asks for this month's S\$50,000 to go to the new account. The person making the payment is a real employee on their usual laptop, and the amount is normal. A model that only looks at logins and amounts will probably let it through.

What's odd is the combination of supplier and account number. You've paid this supplier twelve times, but you've never sent money to that account, and that's reason enough to check. FinCEN's [list of red flags](https://www.fincen.gov/resources/statutes-regulations/guidance/advisory-financial-institutions-e-mail-compromise-fraud/) includes exactly that case, along with a first payment as large as those to established suppliers, and a request for another payment straight after a transfer to a new account goes through. Hold the wire and call the supplier on a number you already had, not the one in the email.

Getting money back afterwards is hard. [Wise's guide to recalls](https://docs.wise.com/guides/product/partner/amend-trace-recall) says that even in fraud cases you need the recipient or their bank to cooperate, that it can take weeks and that you may only get part of it back. Speed does help. In 2025 the FBI's recovery team worked on 3,900 fraud cases with banks and froze 58% of the money at stake, though most of those were domestic US payments.

## Closed loop

PayPal, Revolut and Wise all let their users pay each other. If the sender pays from an existing balance, nothing has to move between banks at that moment. The company lowers one balance by S\$1,000 and raises the other by PHP 45,000. The money only leaves when the recipient withdraws or spends it.

The useful thing about running both accounts is that you can see what happens at either end. You know when the receiving account was opened, which device it uses and what it does with the money.

That helps with mule accounts, which are used to collect stolen money and pass it on. Imagine an account opened five days ago that receives money from eight unrelated people within half an hour, then tries to withdraw 90% of it ten minutes after the last payment. Each sender looks ordinary. At the moment of withdrawal, two numbers make the account stand out: how many different people paid it in the past hour, and how long ago the last payment arrived. The FDIC's inspector general [lists a similar pattern](https://www.fdicoig.gov/public-service-alert-money-mules), with deposits from seemingly unrelated people followed by a quick exit.

I'd hold the withdrawal at this point. The money is still on your ledger, so you have time to check, as far as your terms and local law allow. It's also worth looking at which other accounts share that device.

## Money transfer firms

Pay S\$1,000 to Western Union or MoneyGram and those dollars don't travel to Manila. The firm collects in Singapore, pays out PHP 45,000 from local funds or through a partner, and settles the difference later. Wise does much the same on routes where it can use local payment systems. In its own words, ["money doesn't really cross borders"](https://wise.com/gb/blog/our-infrastructure-is-our-competitive-advantage).

Cash is very hard to recover once someone has picked it up, so the decision has to come before the payout is released. The trouble is that a single S\$1,000 transfer looks just like a family remittance. You have to look at groups of transfers.

Splitting is the classic example. In the US, a firm must [record details such as the sender's name and address](https://www.law.cornell.edu/cfr/text/31/1010.410) for transfers of \$3,000 or more, so someone avoiding that sends \$2,900 three times. They may also use three different senders, and totals per sender will miss it. Add up by recipient, phone number and device over 24 hours and seven days, and three transfers of \$2,900 show up as \$8,700 going to one person.

Three siblings supporting a parent look the same on that measure, so it helps to know whether the three have been sending money every month for years or have all turned up this week.

## Stablecoin sandwich

The name comes from having ordinary money on both ends and a coin in the middle. A provider takes S\$1,000, turns it into 780 USDC and sends that over a blockchain. A partner in the Philippines sells the coins and pays out PHP 45,000. Neither person needs to know a coin was involved.

Once the blockchain confirms the transfer, you can't reverse it. Bridge, which Stripe owns, only lets you cancel a transfer [while it is still waiting for the customer's funds](https://apidocs.bridge.xyz/platform/orchestration/transfers/transfer-states). Circle can block a USDC address, but its [policy](https://6778953.fs1.hubspotusercontent-na1.net/hubfs/6778953/Blog%20Posts/Circle%20Stablecoin%20Access%20Denial%20Policy_pdf.pdf) limits that to cases such as legal and court orders, and certain urgent requests from law enforcement. A call from a victim is unlikely to be enough.

So the receiving wallet needs checking before any coins go out. You can compare the address with sanctions lists, and because blockchain records are public, you can also see whether it has dealt with wallets known to be tied to crime. Circle sells [a screening tool](https://developers.circle.com/wallets/compliance-engine/tx-screening) that can block a transaction or pass it to a person for review.

Swapped addresses are the other risk. Addresses are long, so people check the first and last few characters. Attackers create one that matches at both ends and slip it into the victim's transaction history, hoping it gets copied next time. Researchers at Carnegie Mellon found [about 270 million attempts and at least \$83.8 million in confirmed losses](https://cylab.cmu.edu/news/2026/01/07-blockchain-address-poisoning.html) over two years. You can start without a model here. If a new address shares its first and last four characters with one used recently but differs in between, pause the transfer and ask the sender to check the whole address.

## Linked instant payments

Many countries have their own instant payment system, and this model connects them. The best-known project is Nexus, whose members include India, Malaysia, the Philippines, Singapore and Thailand. It isn't live yet and is [aiming for 2027](https://d1io3yog0oux5.cloudfront.net/_d6fbf26b963f5e655ac15e37a7812489/endava/news/2026-02-09_Nexus_Global_Payments_Appoints_Technical_115.pdf). You would type a phone number into your bank app, see a name and an exchange rate, and approve. S\$1,000 leaves through Singapore's system and PHP 45,000 arrives through the Philippine one.

According to the Nexus documents, the sending bank [cannot stop a payment once it has been submitted](https://docs.nexusglobalpayments.org/payment-processing/unsuccessful-payments-exceptions/recall-requests). Once the money has been credited, all it can do is ask the other bank to send it back. So the sending bank has to finish its fraud checks before it submits the payment to Nexus.

The hard cases are people who have been tricked into paying. They are on their usual phone and they pass every login check, so looking for an intruder often won't help. But if someone with S\$80,000 in their account suddenly tries to send S\$45,000 to a new payee, I'd want to know why.

Singapore's major retail banks have a rule for this. If a personal account holds at least S\$50,000 and [more than half of it leaves through digital payments within 24 hours](https://www.abs.org.sg/docs/library/banks-to-launch-enhanced-safeguards-from-15-oct-2025-to-better-protect-accounts_.pdf), the bank either holds the payment that crosses the line, and any that follow, for 24 hours or rejects them. Some payments, such as recurring standing instructions, are exempt. Suppose the S\$80,000 customer sends S\$30,000 in the morning. That is 37.5%, so this rule leaves it alone. Another S\$15,000 in the afternoon takes the total past half, and that one is stopped. I like this rule. A day is long enough to mention the payment to someone at home, or to ring the bank. The UK has something similar for domestic sterling payments that customers send themselves: if a bank finds reasonable grounds by the end of the next business day to suspect that someone has tricked the payer, it can delay the payment while it looks into it, [up to the end of the fourth business day](https://www.legislation.gov.uk/uksi/2024/1013/made) after receiving the order.

## Graph analysis

Most of the checks so far look at one account at a time. Fraudsters can get round them by spreading payments across several accounts, so that none of them looks busy. With graph analysis you treat each account as a point and each payment as a link, then follow how the money moves between them.

![Money from eight victims passing through A, B, C and D and ending up in E](/xborder-graph-en.svg)

Say eight victims send S\$1,000 each to A. A sends S\$2,600 each to B, C and D, and those three each send S\$2,500 on to E. No payment is above 3,000 dollars, and B, C and D have each been paid by one account and paid one account, so nothing looks wrong with them on their own. IBM researchers modelled [eight laundering patterns like this](https://arxiv.org/abs/2306.16424) in a simulated dataset. In some, money from several accounts is pooled or split between others. In another, it passes through a few accounts and comes back to where it started.

I simulated normal activity for another 195 accounts, added the payments above and ran a few algorithms. Account A stood out immediately, with money from eight people inside an hour. E, where the money ends up, didn't. It had been paid by three accounts, and some of the normal ones had too. Here's what three graph methods picked up:

| Method | What it does | Result here | Watch out for |
| --- | --- | --- | --- |
| Connected components | Groups accounts linked by a shared phone or number | A, B and C form one group | Count public Wi-Fi as a link and D joins, along with 40 unrelated accounts |
| Tracing in time order | Follows only payments made within an hour of money arriving | Leads from A through B, C and D to E | Ignore the order and you follow unrelated payments |
| Personalised PageRank | Gives a score to accounts paid by a known mule, and passes part of it on to the accounts they pay | Starting from A, E scores highest of the other accounts | Ignore direction and the victims' scores go up too |

They find different things, so it makes sense to use them together. D doesn't share a phone with the others, so the first method misses it, but the money trail picks it up. If you already have a fraud model, the easiest way in is to add a few features, such as how many accounts are linked by the same phone, or how many payments separate an account from a known mule.

You might expect a graph neural network (GNN), which learns from the links themselves, to do better. On one of the IBM datasets (HI-Small), though, XGBoost with graph features [reached an F1 score of 63.2 for laundering payments, against 56.8 for the best standard GNN](https://arxiv.org/abs/2306.16424). [A follow-up paper](https://arxiv.org/abs/2306.11586) adapted GNNs to handle payment direction and repeated payments between the same accounts, and to update what the model knows about each payment as well as each account. That version reached 68.2 on the same data. This was all simulated, so your own results may differ. I'd try the features first and move to a GNN if they weren't enough.

There is some evidence from real transactions too. Researchers from Elliptic, MIT and IBM used a model trained on Bitcoin transactions to pick out suspicious flows, then [asked an exchange about 52 customer accounts](https://arxiv.org/abs/2404.19109) that had received the money. Fourteen showed potential links to illicit activity, and eight of those had already been tied to money laundering or fraud. Across all the exchange's customers, the share tied to laundering or fraud is below 0.1%, so that's a good hit rate. The exchange had nothing on the other 38, which is why I'd use a score like this to decide what a person looks at first, and not to block accounts automatically.

How useful this is depends on how much of the payment history you can see. The company running a closed loop sees every transfer inside it, and stablecoin transfers are recorded in public. A bank usually can't tell what happens to money once it reaches another bank. The BIS and the Bank of England tested a way round this on simulated payments. When banks trained their models with risk scores calculated across the whole payment system, they [found 12% more illicit accounts than with their own data alone](https://www.bis.org/publ/othp96.htm), and the gain was 26% for patterns the models hadn't seen before.

In a live service you can rarely recalculate every link for each payment. A common approach is to work out the values for each account in advance, look them up when a payment comes in and add only what has just happened. Dates matter in training data as well. If you train on a payment from March and feed in, as a feature, the fact that the account was exposed as a mule in May, the model is using something nobody knew at the time, and your test scores will look better than anything you see in production.

## The six side by side

I doubt one model would cover all of these. Suppose yours scores payments from 0 to 100 and gives an 80. For a card, you can ask the customer to authenticate again. For a wire that looks like supplier fraud, that won't help however often you do it, because the person paying really is an employee. Someone has to ring the supplier. And in a closed loop, if you missed the transfer, you still have the withdrawal.

Training data differs as well. Card teams can learn from disputes filed as fraud, although not every one turns out to be fraud. They also arrive late, [usually within 120 days of payment](https://docs.stripe.com/disputes/how-disputes-work). Train on last month's payments as if they were all clean and you teach the model that unreported fraud is normal. For transfers, you often find out only if the victim tells you, and some of what you missed never appears in the data.

If I were adding a new payment route, I'd start with how late we can still stop the money, before choosing any model. Knowing how many people paid an account in the past hour is no use if we can't see that at the moment we have to decide. I'd also want to know whether anyone would tell us about a fraud. If the victim only reports it to the other bank, our model will go on learning that the payment was fine.

---

**Related posts:**

- [[FDS] How Does Stripe Judge Payment Fraud in 100ms?](/en/fds-stripe-radar/)
- [[FDS] Finding the 0.015%: Transaction Sequence Models, Anomaly Detection and Graphs](/en/fds-foundation-models-anomaly/)

## Sources

- [Card testing (Stripe Docs)](https://docs.stripe.com/disputes/prevention/card-testing)
- [Radar rules (Stripe Docs)](https://docs.stripe.com/radar/rules)
- [2025 Internet Crime Report (FBI IC3)](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)
- [Advisory on E-Mail Compromise Fraud Schemes (FinCEN)](https://www.fincen.gov/resources/statutes-regulations/guidance/advisory-financial-institutions-e-mail-compromise-fraud/)
- [Amendments, traces, and recalls (Wise)](https://docs.wise.com/guides/product/partner/amend-trace-recall)
- [Public Service Alert: Money Mules (FDIC OIG)](https://www.fdicoig.gov/public-service-alert-money-mules)
- [31 CFR § 1010.410 (Cornell LII)](https://www.law.cornell.edu/cfr/text/31/1010.410)
- [Transfer states (Bridge)](https://apidocs.bridge.xyz/platform/orchestration/transfers/transfer-states)
- [Transaction screening (Circle)](https://developers.circle.com/wallets/compliance-engine/tx-screening)
- [Blockchain address poisoning study (CMU CyLab)](https://cylab.cmu.edu/news/2026/01/07-blockchain-address-poisoning.html)
- [Recall requests (Nexus)](https://docs.nexusglobalpayments.org/payment-processing/unsuccessful-payments-exceptions/recall-requests)
- [Banks to launch enhanced safeguards (ABS)](https://www.abs.org.sg/docs/library/banks-to-launch-enhanced-safeguards-from-15-oct-2025-to-better-protect-accounts_.pdf)
- [Realistic Synthetic Financial Transactions for Anti-Money Laundering Models (IBM, NeurIPS 2023)](https://arxiv.org/abs/2306.16424)
- [Provably Powerful Graph Neural Networks for Directed Multigraphs (AAAI 2024)](https://arxiv.org/abs/2306.11586)
- [The Shape of Money Laundering: Elliptic2 (KDD MLF 2024)](https://arxiv.org/abs/2404.19109)
- [Project Hertha (BIS and Bank of England)](https://www.bis.org/publ/othp96.htm)
- [The Payment Services (Amendment) Regulations 2024 (legislation.gov.uk)](https://www.legislation.gov.uk/uksi/2024/1013/made)

_Written on 30 December 2026. The six-way grouping starts from neobankster's chart, with changes. Logos and trademarks belong to their owners. Cancellation and recall terms vary by country and provider._
