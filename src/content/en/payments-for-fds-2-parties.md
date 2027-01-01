---
title: "[FDS] Payments for Fraud Teams (2) What Each Company Can See"
description: "A shop sees the delivery address and an issuer sees where the card was used yesterday, so they catch different fraud. I follow 1,000 stolen cards past each company, then compare who pays for fraud in the US and South Korea."
pubDatetime: 2026-12-31T23:01:00Z
tags:
  - fds
  - fraud-detection
  - payments
  - fintech
koSlug: payments-for-fds-2-parties
---

[Part 1](/en/payments-for-fds-1-card/) introduced the companies behind a card payment: the shop, the processor, the acquirer, the network and the issuer. Each of them runs its own fraud checks. They're looking at the same payment, but with different information, so they're good at catching different things.

That affects which features you can build. A feature is one of the inputs a fraud model uses to decide. An issuer can easily count how many shops a card has been used at in the last 30 days. A single shop has no way of knowing that. The shop can time how long someone took between filling the basket and paying, and the issuer can't see that. So features copied from another company's write-up often don't fit.

![What the shop, processor, acquirer, network and issuer can see in the same payment](/pay2-view-en.svg)

## Following 1,000 stolen cards

Say a criminal buys 1,000 leaked card numbers (all the figures here are made up). Some will have been blocked already, so the first job is to find out which ones work. They try each card for a dollar on a small charity's donation page. 900 are declined and 100 go through. They use those 100 to buy sneakers and gift cards they can resell.

- **The charity** normally gets 50 donations a day. It suddenly gets 1,000 in an hour, almost all declined.
- **The processor** can see cards that passed the \$1 test at the charity turn up at a sneaker shop an hour later, provided both are its customers.
- **The network** sees runs of similar card numbers tried at one merchant, across many banks.
- **An issuer** sees only its own cards. One customer gave a dollar to a charity they've never used. That's hardly suspicious.
- **The sneaker shop** hasn't seen these cards before, but the payments look ordinary. On the other hand, the shop is best placed to see that ten new accounts are all sending shoes to the same address.

The charity has had twenty days' worth of payments in an hour. A single issuer has a few customers who each spent a dollar.

## The shop

The shop knows what happened before the payment: when the account was opened, what the customer searched for, when the address changed. That puts it in the best place to catch **account takeover**, where someone gets into a real customer's account.

Take a customer of three years. Last night someone logged in from a phone you've never seen. Ten minutes later they changed the password and the delivery address and bought a \$900 laptop with the saved card. The issuer sees the usual card at the usual shop, while the shop has seen the whole sequence.

Some features I'd build for this:

- whether the device is new to this account, and how many minutes ago it first appeared
- time from an address or password change to the payment
- number of accounts sharing this address or device
- whether the item is easy to resell, such as gift cards, limited-edition shoes or new phones

You don't have to block the order either. You can ask for the saved card to be verified again, hold the parcel for a few hours, or refuse to sell gift cards to an account whose address has just changed. A real customer is mildly annoyed. A fraudster is often stuck, so I'd think about these before declining anyone.

## The processor

A processor knows little about browsing but sees payments from thousands of shops. Trying stolen cards with small payments, as in the example, is called **card testing**. A processor is well placed to catch it, because it can count how many shops a card has been tried at in the past hour, or how many cards one device has used.

For the charity, I'd watch the decline rate for the whole shop. If it goes from 5% to 90% in ten minutes, add an extra check to that checkout, even though every card is different. A rule that counts attempts per card would miss it, because each card was only tried once.

Processors also have to worry about **the shop being the fraudster**. If a shop signed up yesterday, took twenty \$2,000 payments today and wants its money at once, the shop is the one to check. As part 1 showed, there are usually a few days between a sale and the shop getting its money, so delaying the payout works better here than declining the shop's customers.

## The acquirer

A sudden tenfold jump in a shop's sales can worry its acquirer. If the shop goes under like the travel agency in part 1, the acquirer pays. So it looks at each shop over time: why sales are growing, whether the shop is really selling what it said it would, and whether disputes are creeping up.

The networks push acquirers as well. Visa has a programme called [VAMP](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf) that adds up fraud reports and disputes on payments where the card wasn't present, and divides them by the number of settled payments. An acquirer is judged on all its shops together, so it can't ignore one with a high ratio. Say a shop has 100,000 of these payments settled in a month, and 900 fraud reports and 700 disputes are counted against it (some, such as disputes settled early, are left out):

> (900 + 700) ÷ 100,000 = 1.6%

Since April 2026, a shop in the US, Canada, the EU or Asia Pacific is flagged at 1.5% if it also has at least 1,500 cases, so this one is over. (That applies when its acquirer isn't already over a limit of its own.) The same payment can be [counted twice](https://docs.stripe.com/disputes/monitoring-programs), once as a fraud report and once as a dispute. A team that watches only its disputes would see 0.7% and think it was fine.

## The network

Visa mostly doesn't block payments itself. It sends the issuer a score with the authorisation request, [from 0 for very safe to 99 for high risk](https://www.visa.com/en-us/thought-leadership/risk-fraud/what-is-fraud-scoring), and the issuer decides what to do with it.

Its strength is seeing every payment that crosses its own network, whichever bank or shop is involved. Someone guessing card numbers one digit at a time may show up as a handful of attempts at each bank and as an obvious run at the network. It usually knows very little about the customer or what's in the basket.

## The issuer

The issuer knows when, where and for how much the card has been used, though not usually what was bought. It also holds the limit, any missed payments and the lost-card reports. A shop may only learn that a card was reported lost from the [decline code](https://docs.stripe.com/declines/codes). If you tap your card at a café in Chicago at 1 p.m. and the same card is tapped at an electronics shop in São Paulo twenty minutes later, one of those isn't you. Neither shop could know that.

Distance only works for payments in person, though. You can buy from a Brazilian website without leaving Chicago. So I'd first split in-person payments from online ones. For online ones, I'd ask whether this customer has bought from abroad before, and whether other cards used at this shop have been reported lately.

An issuer can also just ask. "Was this you?" in the app settles it in seconds, and if the answer is no it can block the card. A shop rarely has anything that direct.

## How South Korea is set up

Everything so far assumes the US layout, with a network in the middle. A domestic payment in South Korea looks different.

![Online card payments in the US and in South Korea](/pay2-us-korea-en.svg)

South Korea's big card companies issue the cards and also sign up the shops, so they're issuer and acquirer at once. With one company on both sides, there's no need for a network to join them. If you know American Express from part 1, it's a similar idea. Online shops usually connect through a payment company known as a PG (payment gateway), and there may be [another firm called a **VAN**](https://docs.tosspayments.com/resources/glossary/card-payment) (value-added network) between the PG and the card company. In physical shops, it's also a VAN that carries the request from the card terminal to the card company and collects the sales records.

People sometimes describe a VAN as a Korean Visa. Both pass on authorisation requests, but a VAN doesn't write rules for banks around the world or run a card brand. It installs terminals, relays messages and collects sales records, and it's [paid mainly by the card companies](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260316001148).

For fraud work this matters a lot. A Korean card company can often see both the cardholder and the shop on a domestic payment, which in the US is split between two companies. There are exceptions, such as issuers that [use BC Card for acquiring](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260327001174).

## How people prove who they are

At many US shops, the card number, expiry date and the three digits on the back are enough. In the EU, online payments [need two independent kinds of proof](https://eur-lex.europa.eu/eli/dir/2015/2366/oj/eng) as a rule, such as a password and a phone, with exemptions for some small or low-risk payments. The US [has no such requirement](https://stripe.com/blog/surprising-findings-from-our-analysis-of-3ds-transactions-in-the-us).

In South Korea, customers normally [confirm each online payment](https://docs.tosspayments.com/guides/v2/billing) in the card company's app or with a payment password. Paying with nothing more than the card details is the exception, though subscriptions check once and then run automatically.

So a leaked Korean card number is hard to use at home, unless someone finds a shop that skips the check. When the card company Lotte Card was breached in 2025, the government said misuse was unlikely even for the 280,000 people whose security codes had leaked, but it named [some merchants that key in card details by hand](https://www.korea.kr/briefing/policyBriefingView.do?newsId=156721863) as a weak spot.

I think this changes what criminals go after. In the US, stolen card details alone may be enough to buy something. Where every payment has to be confirmed, as at most Korean shops, they'd also need the customer's phone or wallet account. Part 3 looks at both.

## Who pays for it

How hard a company works on fraud depends a lot on whether it's the one losing money. Here's a \$100 online payment with a stolen card.

| | US | South Korea |
| --- | --- | --- |
| Cardholder | At most [\$50](https://www.ecfr.gov/current/title-12/section-1026.12) by law on a credit card, and [nothing](https://www.govinfo.gov/content/pkg/CFR-2026-title12-vol9/xhtml/CFR-2026-title12-vol9-part1026.html) when only the card details were used online, as here | In principle [the card company is liable](https://www.law.go.kr/법령/여신전문금융업법) if the details were stolen by hacking or similar. The customer can be charged only if a contract allows it and the company proves intent, or gross negligence of a kind listed in the contract |
| Shop | Usually pays if it didn't use 3DS | The law stops card companies passing the loss to the shop, except under the same conditions |
| If 3DS was done properly | Usually moves to the issuer | Domestic payments are normally confirmed by the card company already |

There are numbers for the US. The Federal Reserve found that merchants absorbed [65.1% of the losses](https://www.federalreserve.gov/paymentsystems/files/debitfees_costs_2023.pdf) from debit card fraud in 2023 where the card wasn't present, which is mostly online. That's a good reason for a US shop to build or buy its own fraud detection.

Korean shops still have reasons to care. If a shop takes card numbers without confirming the customer, it [may have to pay](https://docs.tosspayments.com/resources/glossary/non-auth-payment) when one turns out to be stolen. And when an account is taken over, customers blame the shop whoever covers the loss.

Who pays also changes the data. When a US payment is disputed as fraud, the money leaves the shop's account, so the shop hears about it. A dispute isn't proof of fraud, but it tells you where to look. In South Korea, a card company may absorb the loss without the shop ever being told, and the payment stays in the shop's data as a good one. If I ran fraud at a Korean shop, I'd set up a way to get confirmed cases from the card companies and the PG before I touched a model.

## A starting point for each company

| | Best placed to catch | First feature to build | What it can do |
| --- | --- | --- | --- |
| Shop | account takeover | time from a new device logging in to payment | re-verify, hold the parcel |
| Processor | card testing, fraudulent shops | decline rate per shop over 10 minutes, cards per device | extra checks, slower payouts |
| Acquirer | shops failing or hiding what they sell | sales growth, fraud reports and disputes as a share of payments | hold back part of the money |
| Network | number guessing across banks | runs of attempts per merchant | send a score to the issuer |
| Issuer | lost and stolen cards | how far this is from usual spending, reports per shop | decline, ask the customer, block the card |

A shop can't see what happens at other shops, and a better model won't change that. It can borrow, though. Your processor's risk score, which is based on many shops, can go into your own model as a feature. And if you send full device details with your 3DS requests, the issuer can make a better decision for you.

Part 3 is about mobile wallets. Some of those payments are really card payments and some never touch a card company, which changes who gets the last chance to stop them.

---

**In this series:**

- [[FDS] Payments for Fraud Teams (1) What Happens When You Pay \$100 by Card](/en/payments-for-fds-1-card/)
- [[FDS] Payments for Fraud Teams (3) Mobile Wallets and QR Codes](/en/payments-for-fds-3-wallets-qr/)
- [[FDS] Payments for Fraud Teams (4) The Detection System](/en/payments-for-fds-4-system/)

## Sources

- [Visa Acquirer Monitoring Program Fact Sheet (2025)](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf)
- [Monitoring programs (Stripe Docs)](https://docs.stripe.com/disputes/monitoring-programs)
- [What is fraud scoring? (Visa)](https://www.visa.com/en-us/thought-leadership/risk-fraud/what-is-fraud-scoring)
- [2023 Interchange Fee Revenue, Covered Issuer Costs, and Fraud Losses (Federal Reserve)](https://www.federalreserve.gov/paymentsystems/files/debitfees_costs_2023.pdf)
- [12 CFR 1026.12 (eCFR)](https://www.ecfr.gov/current/title-12/section-1026.12)
- [12 CFR 1026, official interpretation 12(b)(2)(iii)-3 (govinfo)](https://www.govinfo.gov/content/pkg/CFR-2026-title12-vol9/xhtml/CFR-2026-title12-vol9-part1026.html)
- [Specialized Credit Finance Business Act, Articles 16 and 17 (South Korea, in Korean)](https://www.law.go.kr/법령/여신전문금융업법)
- [Payments without authentication (Toss Payments, in Korean)](https://docs.tosspayments.com/resources/glossary/non-auth-payment)
- [NICE Information & Telecommunication annual report (16 March 2026, in Korean)](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260316001148)
- [BC Card annual report (27 March 2026, in Korean)](https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20260327001174)
- [Government briefing on the Lotte Card breach (September 2025, in Korean)](https://www.korea.kr/briefing/policyBriefingView.do?newsId=156721863)

_Written on 1 January 2027. The stolen cards and shop examples are made up. Liability is described for typical cases and depends on the contract and what happened._
