---
title: "[FDS] Payments for Fraud Teams (1) What Happens When You Pay $100 by Card"
description: "To stop fraud you need to know when the money moves and who is holding it. I follow one pair of $100 sneakers through the shop, Stripe, the acquirer, Visa and the card issuer: what each one does, how it gets paid, and who sends that text with the code."
pubDatetime: 2026-12-31T23:00:00Z
tags:
  - fds
  - fraud-detection
  - payments
  - fintech
koSlug: payments-for-fds-1-card
---

You buy a pair of \$100 sneakers online with your Chase Visa card. A few seconds later the page says "Payment complete" and your phone buzzes. It feels as if the money has gone, but the shop hasn't received a cent. You haven't paid Chase, and Chase hasn't paid anyone. All Chase has done is approve the payment and hold \$100 of your credit limit. The money itself moves over the next few days.

If you work on fraud, those days matter. You can still do something about a payment that looked fine at 2 a.m. and looks wrong at breakfast, as long as the money hasn't moved or the shoes haven't left the building. So this series starts with how payments work and leaves the models for later. Part 1 covers a card payment, part 2 what each company can see and do about fraud, part 3 mobile wallets and QR codes, and part 4 the detection system itself. I use the US and South Korea as the two main examples, because they do quite a few things differently.

## Who's involved

You'd think it only takes you and the shop. There are four more companies in between.

| Role | Example | What it does |
| --- | --- | --- |
| Shop (merchant) | an online sneaker store | sells the shoes |
| Processor, or payment service provider (PSP) | Stripe | gives the shop a checkout and sends off its payment requests |
| Acquirer | a large US bank | handles card sales for the shop and collects the money |
| Network | Visa, Mastercard | connects acquirers with issuers and writes the rules |
| Issuer | Chase | gave you the card, and decides whether to approve |

The two that get mixed up are the acquirer and the issuer. The issuer looks after the person paying and the acquirer looks after the shop being paid. The shop has no contract with Chase. It can take your card because its acquirer and Chase are both connected to Visa.

The processor and the acquirer can also look alike, since both work for the shop. The processor builds the checkout and passes on the requests. The acquirer is a member of the card network, so it's the one that can claim the money. These are roles, though, and one company can play several. Adyen, for example, is both a processor and an acquirer. American Express goes further. If you pay with a card it issued at a shop it signed up itself, it's the issuer, the network and the acquirer, so it [sees both ends of the payment](https://s26.q4cdn.com/747928648/files/doc_financials/2025/ar/American-Express-Annual-Report-2025.pdf).

## Approval first, money later

![The approval request when you press pay, and the money moving over the following days](/pay1-flow-en.svg)

When you press pay, the request goes from the shop to the processor, the acquirer, Visa and finally Chase. Chase checks your limit, whether the card has been blocked, and whether this looks like fraud. Its answer travels back the same way. That step is **authorisation**. If you had \$1,000 left to spend on the card, you now have \$900, but the shop hasn't been paid.

To get paid, the shop has to send a second request that claims the \$100, which is called **capture**. Some shops capture straight away and others wait until they ship. The banks then work out what they owe each other and settle up, and the processor pays the shop.

With Stripe in the US, the shop can normally withdraw the money [after two business days](https://docs.stripe.com/payouts), and the day it reaches the bank depends on the shop's payout schedule. A new shop typically waits 7 to 14 days after its first sale. You pay Chase when your card bill is due.

A shop can't put off capture for ever. For an ordinary online purchase, Visa gives the acquirer [10 days](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf) from approval to process the payment, and shops using Stripe normally have [seven](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method) to capture it. After that the hold on your limit is released.

This also explains why some charges disappear as soon as you cancel an order, while for others you wait a week for the money. Before capture, the shop only has to release the hold. After capture it normally has to send a refund, which takes [about 5 to 10 business days](https://docs.stripe.com/refunds) to show up on your statement. If the refund comes very soon after the payment, the original charge may simply disappear.

It makes a difference to fraud losses as well. If you spot a bad order before capture, you cancel it and that's the end of it. After capture you have to refund it, and Stripe normally [keeps its original fee](https://stripe.com/pricing). After shipping, you've lost the shoes too.

## What the acquirer is paid for

The acquirer can look like a bank that just adds up numbers, but it takes on a fair amount of risk.

Say a travel agency sells \$10 million of holidays that depart in three months. The acquirer passes the money on, and a month later the agency goes bust. The customers never got their trip, so they ask their card issuers for the money back. When an issuer takes a payment back like this, it's called a **chargeback**. The agency should cover it, but it no longer exists, so the bill goes to the acquirer. The US bank regulator's [handbook](https://www.occ.treas.gov/publications-and-resources/publications/comptrollers-handbook/files/merchant-processing/pub-ch-merchant-processing.pdf) says the same: if the merchant can't pay its chargebacks, the acquiring bank must.

So acquirers vet the shops they sign, and they delay or hold back part of the money when a shop looks shaky. It's a bit like a bank checking whether you can pay your card bill before it gives you a card, except that the acquirer is checking the shop. Part of the fee it takes from each sale pays for that risk.

## Where the fee goes

![How $100 is split between the shop, the issuer and everyone else](/pay1-fees-en.svg)

Stripe's standard US price is [2.9% plus 30 cents](https://stripe.com/pricing), so on \$100 the shop gets \$96.80 and pays \$3.20. Most of that doesn't stay with Stripe. If the card is a basic US Visa rewards card (Visa calls it Traditional Rewards), \$2.14 goes to the issuer. That part is called interchange, and [Visa publishes the rates](https://usa.visa.com/content/dam/VCOM/download/merchants/visa-usa-interchange-reimbursement-fees.pdf): 2.04% plus 10 cents for this card online, and different figures for other cards and types of shop. Visa, the acquirer and Stripe share the remaining \$1.06.

The issuer gets the biggest slice because it has a lot to cover. It has to pay for your shoes even if you never pay your bill, it covers a good part of the fraud, and it funds your points.

Visa doesn't issue cards or lend money. It sets the default interchange rates, but its annual report says [that money isn't its revenue](https://s29.q4cdn.com/385744025/files/doc_downloads/2026/AR/V_AR_2027_WO84_WR-85.pdf). It charges banks fees based on how much is spent and how many payments it processes, and it sells other services such as fraud detection. All of that came to \$45.9 billion of net revenue in its 2026 financial year.

South Korea sets lower card fees for small shops. If a shop's annual sales are 300 million won or less (very roughly \$200,000), it pays [0.4%](https://www.fsc.go.kr/no010101/87498) on credit cards. Online shops may also pay a separate fee to their payment company.

## Why Stripe exists when there's already Visa

Imagine opening an online shop. You don't just want Visa. You want Mastercard, Apple Pay and whatever people use in each country you sell to. Signing contracts and building each one would take months, and if you store card numbers yourself you have to meet a security standard. With a processor, your developers connect once, through its API, and customers can pay with any of these at the same checkout. Many processors add refunds, disputes and fraud checks.

Visa and Mastercard do sell services to shops. But Visa's traditional customers are banks, and a processor's customers are shops, which probably explains who built the shop-friendly version first.

For fraud, the useful thing about a processor is that it sees many shops at once. A card that is new to your shop may have been declined ten times somewhere else yesterday. More on that in part 2.

## Who sends the text with the code

Sometimes a page from your bank pops up at checkout and asks you to confirm in its app, or to type in a code it has texted you. That's 3-D Secure, or 3DS. It checks that the person typing the card number is the cardholder.

The 3D doesn't mean three checks. It stands for three domains: the shop's side, the network and the issuer's side.

![3DS checks who you are, and authorisation decides on the payment](/pay1-3ds-en.svg)

A **3DS Server** on the shop's side collects the card number, the amount and details of your device. Visa's **Directory Server** works out which issuer the card belongs to. The issuer's **ACS** (Access Control Server) decides whether it believes it's you. A developer at the shop doesn't have to call all three. One call to the processor or a 3DS provider sets the rest off.

So the code comes from your bank's side, and [the issuer decides](https://www.visa.fr/dam/VCOM/regional/ve/france/PDF/SCA/fr-visa-psd2-sca-implementation-guide-v4-0-28-02-23.pdf) whether to check you at all and how. If you have two Visa cards from different banks, one may text you while the other opens an app.

Often you see nothing. If you're on your usual phone and spending a normal amount, the issuer can let you through without asking, and that still counts as 3DS. So a rule such as "we run 3DS on every foreign card" doesn't mean every customer types a code. Out of 100 requests, 70 might go straight through, 25 might get a challenge and 5 might fail outright (my numbers, not real ones). When you look at the data, keep three rates apart: how often you asked, how often there was a challenge, and how often it ended in success.

You can also run 3DS when a customer saves a card without buying anything. That tells you it was the cardholder on that day. It says nothing about a purchase a month later, when someone else may have got into the account.

The result usually reaches you as a single letter. These are the [ones you'll meet most](https://docs.adyen.com/online-payments/3d-secure/api-reference):

| Value | Meaning | Watch out for |
| --- | --- | --- |
| Y | Authenticated | includes people who were never asked anything |
| C | Challenge needed | not a final result, so look up what happened next |
| A | Attempted, not verified | for example, the issuer doesn't support 3DS. Don't count it as success |
| N, R | Failed, or rejected by the issuer | you'd normally stop here |
| U | Couldn't be carried out | there are several possible causes, including technical ones, so check the reason code. Decide in advance whether to let these through |

## Passing 3DS isn't approval

Authentication asks whether this is the cardholder. Authorisation asks whether the payment should go through. You can prove you're you and still be declined because you've hit your limit. And a payment that skipped 3DS can be approved if the issuer is happy with it. If your 3DS success rate is high but sales are down, look at the step after it.

## When a payment is disputed

If you find \$100 on your statement for sneakers you never bought, you call your bank and say it wasn't you. That's a **dispute**, and it can end in a chargeback. The shop can argue, using its order and delivery records. If it loses, it has to give back the \$100, the shoes are gone, and there may be a dispute fee as well.

When a stolen card is used online in the US, the shop normally takes that loss, and it's a big reason to use 3DS. Under Visa's rules, if the cardholder is authenticated and the shop sends the 3DS result properly with the authorisation request, [the loss from this kind of dispute moves to the issuer](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf). A success that never made it into the authorisation request may not protect you, so don't just count the Ys. Check that the proof of authentication (for Visa, ECI 05 and a value called the CAVV) is in the request too. None of this covers "my parcel never came", and some US businesses, such as money transfer and gambling, are excluded.

Using 3DS on everything has a price. Some customers give up, and issuers can turn down more payments too. When some US businesses on Stripe tried 3DS for two weeks, their usual approval rate of 87% [dropped to 82%](https://stripe.com/blog/surprising-findings-from-our-analysis-of-3ds-transactions-in-the-us) on payments that went straight through without a challenge. Payments that passed a challenge stayed at 87%. Choosing which payments to send there is a job for the fraud system, and part 4 works through the numbers.

## Where you can still stop it

| When | What the shop can do | What it has lost if it's fraud |
| --- | --- | --- |
| Before approval | ask for 3DS, or block | nothing yet |
| Approved, not captured | cancel | next to nothing |
| Captured, not shipped | refund and stop the parcel | usually the processing fee |
| Shipped | respond to the dispute | the shoes, the processing fee and a dispute fee |

When people take over a fraud system, they tend to look at the model's scores first. I'd start by asking when we capture. If the shop captures on shipping, someone can take another look at an order and simply cancel the approval. If it captures straight away, the same model and the same review end in a refund every time.

Part 2 looks at the same payment through the eyes of the shop, the processor, the acquirer, Visa and the issuer, and compares who pays for fraud in the US and South Korea.

---

**In this series:**

- [[FDS] Payments for Fraud Teams (2) What Each Company Can See](/en/payments-for-fds-2-parties/)
- [[FDS] Payments for Fraud Teams (3) Mobile Wallets and QR Codes](/en/payments-for-fds-3-wallets-qr/)
- [[FDS] Payments for Fraud Teams (4) The Detection System](/en/payments-for-fds-4-system/)

## Sources

- [Visa Core Rules and Product and Service Rules (24 October 2026)](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf)
- [Visa USA Interchange Reimbursement Fees (24 October 2026)](https://usa.visa.com/content/dam/VCOM/download/merchants/visa-usa-interchange-reimbursement-fees.pdf)
- [Visa Annual Report, financial year 2026](https://s29.q4cdn.com/385744025/files/doc_downloads/2026/AR/V_AR_2027_WO84_WR-85.pdf)
- [Visa PSD2 SCA Implementation Guide v4.0](https://www.visa.fr/dam/VCOM/regional/ve/france/PDF/SCA/fr-visa-psd2-sca-implementation-guide-v4-0-28-02-23.pdf)
- [Comptroller's Handbook: Merchant Processing (OCC)](https://www.occ.treas.gov/publications-and-resources/publications/comptrollers-handbook/files/merchant-processing/pub-ch-merchant-processing.pdf)
- [Pricing (Stripe, US)](https://stripe.com/pricing)
- [Place a hold on a payment method (Stripe Docs)](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method)
- [3D Secure API reference (Adyen Docs)](https://docs.adyen.com/online-payments/3d-secure/api-reference)
- [Findings from our analysis of 3DS transactions in the US (Stripe)](https://stripe.com/blog/surprising-findings-from-our-analysis-of-3ds-transactions-in-the-us)
- [Preferential card fee rates for small merchants (Financial Services Commission, South Korea, in Korean)](https://www.fsc.go.kr/no010101/87498)

_Written on 1 January 2027. The mix of companies and the travel agency are examples. Fees and time limits depend on the contract and the country. Logos and trademarks belong to their owners._
