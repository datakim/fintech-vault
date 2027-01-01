---
title: "[FDS] Payments for Fraud Teams (4) The Detection System"
description: "At the same 10% chance of fraud, approving the sneakers makes money and approving the gift card loses it. From an online shop's side: when to decide, how to turn a score into a decision, and how to deal with fraud reports that arrive months late."
pubDatetime: 2026-12-31T23:03:00Z
tags:
  - fds
  - fraud-detection
  - payments
  - machine-learning
koSlug: payments-for-fds-4-system
---

An order for \$100 sneakers comes in at the online shop from part 1, and the fraud model gives it a 10% chance of being fraud. The people running the shop want to know whether to send the shoes. The model's score can't answer that alone, because it also depends on what the shop makes on a pair and how long it can still stop the parcel.

This last part looks at how that shop might run its fraud system. I've written about models elsewhere ([Stripe Radar](/en/fds-stripe-radar/), [transaction sequence models](/en/fds-foundation-models-anomaly/)), so here I'll stick to what happens before the score and after it.

## Five chances to decide

People tend to picture fraud detection as one decision when the customer presses pay. A single order gives you about five. When I say the shop approves an order here, I mean it doesn't block it and sends it on to the issuer. As in part 1, the issuer can still say no.

![What to look at and what you can still do, from login to after delivery](/pay4-timeline-en.svg)

At login you don't know whether they'll buy sneakers or a gift card, but if the phone is new you can ask for one more check. You learn more as the order moves along. By the time a fraud report arrives, though, the shoes are gone.

So you don't have to settle a doubtful order on the spot. Send it for approval, hold the parcel for two hours, and you'll see whether more orders turn up for the same address. A person can take a look too. Digital gift cards that are delivered the moment they're paid for don't give you that time, so the check at payment has to be stricter.

If a shop sells both, I'd draw the order process separately for each. There's time for someone to look at the sneakers. With a digital gift card, you have to decide almost as soon as the customer pays.

## While the customer waits

Stripe says it judges a payment in [under a tenth of a second](https://stripe.com/blog/how-we-built-it-stripe-radar). In that time you have to gather the information, run the rules and the model, and decide.

![A payment going through lookup, scoring and a decision, then coming back as training data](/pay4-system-en.svg)

**Fetching the features** often takes longer than running the model. Counting "cards used on this device in the past hour" from the full history would be too slow to do for every payment. You keep a running count for each device, update it as payments arrive, and just read it when you need it. Something that changes slowly, such as average spend over 90 days, can be worked out overnight.

| Feature | When to update it | If it's late |
| --- | --- | --- |
| Declines in the past 10 minutes | with every payment | you find out after the card testing is over |
| Cards used on this device | with every payment | you miss someone working through a list |
| Minutes since the address changed | save the time of the change, work out the minutes at payment | you miss account takeovers |
| Average spend over 90 days | once a day | not much harm done |

**Rules and models** work together. You don't need a model for a card that's been reported stolen or a device with 20 declines in ten minutes. A rule can block those, customer service can explain why, and you can add one the same day a new trick appears. The model is for payments where several things are each slightly odd. Once you have a hundred rules, they overlap and nobody remembers why half of them exist, so give each one an owner and an end date.

Decide in advance what happens when the lookup fails. If you block everything, sales stop. If you allow everything, someone will take advantage of it. I'd probably let small orders through and send gift cards to 3DS.

## From a probability to a decision

Whether to accept an order with a 10% chance of fraud depends on what you make if it's genuine and what you lose if it isn't.

Say the \$100 sneakers cost you \$70 and processing costs \$3.20. A good sale leaves you \$26.80. If it's fraud, you lose the shoes, the processing fee and the dispute fee your processor charges (I've used \$15), which is \$88.20. (I'm assuming every fraud ends in a dispute that the shop loses.) At 10%, approving earns on average:

> 0.9 × \$26.80 − 0.1 × \$88.20 = \$15.30

If you block that order, you give up \$15 on average. Now take a \$100 gift card that costs you \$95. A good sale makes \$1.80 and a bad one loses \$113.20.

> 0.9 × \$1.80 − 0.1 × \$113.20 = −\$9.70

Both sell for \$100, but the shop makes so little on a gift card that it takes 63 good sales to pay for one fraud. With the sneakers it takes four.

You can also work out the chance of fraud at which you break even. Divide what you make on a good sale by that amount plus what you lose on a bad one.

> Sneakers: \$26.80 ÷ (\$26.80 + \$88.20) = 23.3%
>
> Gift card: \$1.80 ÷ (\$1.80 + \$113.20) = 1.6%

With one cut-off for everything, say 10%, you'd turn away good sneaker customers and still let through gift card orders you should have stopped.

There's a third option, 3DS. Suppose one in ten of the good customers you send to 3DS gives up along the way. For fraud attempts sent to 3DS, I've assumed the shop neither gains nor loses. If the check stops them there's no sale, and if they get through and the issuer takes the loss, the shop doesn't have to pay. In that second case it might even keep its profit, but I've left it at zero to keep things simple.

Out of 100 sneaker orders, 90 are genuine and 81 of those customers stay. At \$26.80 a pair that's \$2,170.80, or \$21.71 per order. The gift card works the same way.

![Expected profit on sneakers and gift cards as the chance of fraud rises](/pay4-cost-en.svg)

| At a 10% chance of fraud | Just approve | Ask for 3DS | Block |
| --- | --- | --- | --- |
| Sneakers | \$15.30 | **\$21.71** | \$0 |
| Gift card | −\$9.70 | **\$1.46** | \$0 |

The dotted line at 10% gives you the amounts in the table. The solid red dot marks where approving everything breaks even. When the chance of fraud is higher than at the solid blue dot, asking for 3DS earns more. The blue dot is at about 2.9% for sneakers and 0.16% for the gift card, so a gift card order only has to look slightly suspicious. How many of your orders that covers depends on your own scores.

There's a catch for payments within the US. Some types of business don't get the liability shift even when 3DS succeeds, and shops whose business is selling or loading stored-value cards (category code 6540) [are on that list](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf). If you sell gift cards, check your category code before you rely on these numbers.

Going by profit alone, you'd never block anyone. But a payment the issuer covers can still be reported as fraud, and that moves you towards Visa's limit from part 2 (fraud reports and disputes together at 1.5%, and at least 1,500 of them in a month). So I'd also set a level above which orders are blocked whatever the profit calculation says.

The calculation only works if about 10 out of 100 payments scored at 10% really are fraud. Some models are good at putting the riskiest orders first, but when you collect the ones they scored at 10%, only 2% turn out to be fraud. Bringing the scores into line with reality is called calibration, and I wrote about it [here](/en/decision-model-calibration/).

## Answers that arrive late

To train a model you need to know which payments were fraud, and you find out slowly. Sometimes the cardholder notices weeks later, and sometimes the issuer spots it first. Under Visa's rules, a dispute over online fraud can be raised [up to 120 days](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf) after the payment was processed.

Say 100 of your 100,000 September payments were fraud (made-up numbers). In early October you've heard about 30, so fraud looks like 0.03%. By early November it's 70, and you're close to 100 only at the end of January. If you train in early October, 70 fraudulent payments go into the model labelled as genuine. And if you report that fraud fell in September, you'll have to take it back in the new year.

I'd handle it like this:

- **Train** on months where most reports are in. Plot how many arrive after 10, 30 and 90 days in your own data, and you'll see how long to wait.
- **Monitor** with signals that come sooner. Issuers' fraud reports to the network [can arrive before a dispute](https://docs.stripe.com/disputes/how-disputes-work), and you can see declines and customer complaints the same day.
- **Compare** over the same period. For September against August, count only the reports that arrived within 30 days of each payment.

The reports aren't always right either. Someone may not recognise a purchase their child made, or may claim they never bought something they did. If you label every dispute as fraud, the model learns to spot people who ask for refunds. Use the dispute reason and the delivery record to separate them.

## The payments you blocked

Approved payments collect fraud reports and disputes over time. A payment with no report isn't always genuine, but you do learn something. A blocked payment never happened. Unless the customer complains, you may never hear that it was genuine, and you can't see what would have come of it. If you keep training on what you approved, the model never learns about the good customers it's turning away. Stripe says the outcome of blocked payments [has to be estimated](https://stripe.com/guides/primer-on-machine-learning-for-fraud-protection) for the same reason.

One way to learn more is to treat a small random share differently. You might send 1% of would-be blocks to 3DS and record what happens, leaving out gift cards and large orders. If 2,000 a day remain after that, you get 20 a day, or 600 in a month. Follow those through authentication, approval and any later reports, and you'll have a rough idea of how many blocked orders 3DS could have saved. It won't tell you about the orders you left out, or what would have happened if you'd simply approved them.

A 3DS result isn't proof either. Some people who give up are fraudsters, and some couldn't find their phone. Keep the A (attempted, not verified) and U (couldn't be carried out) results from part 1 as separate values.

## What to save and how to release

If you look back at a payment you blocked a month ago, it can be surprisingly hard to find out what the model saw. The count of cards in the past hour was 3 when you decided. Recalculate it now and you may get 5, because some records arrived late or someone changed the logic. If you train on the 5, you're using information you didn't have, and the model may look better than it is. So at the moment of the decision, save the features, the score, the model version, the rules that fired and the decision in one record.

Don't switch to a new model straight away. Let it score live payments for a few weeks without acting on them. Pull out the ones the new model would have decided differently and read about 100 by hand, which can turn up problems the metrics didn't show. If it looks good, move to 5% of payments, then 20%.

After that, a short daily list is enough:

| Number | If it changes suddenly, suspect |
| --- | --- |
| Approval rate | a broken feature, a rule that's too broad, trouble at an issuer |
| 3DS request and success rates | an issuer's 3DS being down, a wrong threshold |
| Block rate by product and payment method | a new bestseller mistaken for fraud |
| Declines per 10 minutes | card testing |
| Share of payments reported as fraud within 30 days | a new trick, a model going stale |

Don't look only at the average. Overall approvals may be down 0.2 points because one issuer has dropped from 90% to 40%, so break them down by issuer and payment method.

## Changes between the US and South Korea

If you took a system that works for a US shop and ran it at a Korean one, you'd have to redo the profit calculation for the sneakers, and a couple of other things.

- **The extra check.** A US shop can choose which payments to request 3DS for, and the issuer decides whether the customer sees a prompt. In South Korea domestic payments are normally confirmed already, so another prompt at checkout adds little. I'd put the effort into logins from new phones and adding cards.
- **The cost of being wrong.** The calculation above is for payments where the shop takes the fraud loss, which is common in the US. In South Korea the law often keeps that loss away from the shop, so you'd need a new figure in place of the \$88.20. Losing customers, or helping them unlock frozen accounts, will weigh more.
- **How you find out.** US shops usually get disputes through their processor. In South Korea the card company may settle a case without telling the shop, so you have to gather reports from card companies, the PG and customer service yourself.

## If you're starting from nothing

With a small team, I'd go in this order.

1. Draw when your service approves, captures and ships, and mark the last moment you can stop each one.
2. Start saving what you saw and what you decided, from the first day, even without a model.
3. Add about ten rules for card testing and account takeover.
4. Set up a way for fraud reports to reach you, and plot how quickly they arrive.
5. Once you have a few hundred confirmed cases, train a model based on decision trees and set the limits by product, using your own profit and loss.

I've put the model fifth because if you built it first, it would be hard to tell whether it caught more fraud than what you had before. Without a record of what you blocked and why, or of which approved orders turned out to be fraud, I wouldn't know how to measure it.

---

**In this series:**

- [[FDS] Payments for Fraud Teams (1) What Happens When You Pay \$100 by Card](/en/payments-for-fds-1-card/)
- [[FDS] Payments for Fraud Teams (2) What Each Company Can See](/en/payments-for-fds-2-parties/)
- [[FDS] Payments for Fraud Teams (3) Mobile Wallets and QR Codes](/en/payments-for-fds-3-wallets-qr/)

## Sources

- [How we built it: Stripe Radar (Stripe)](https://stripe.com/blog/how-we-built-it-stripe-radar)
- [A primer on machine learning for fraud detection (Stripe)](https://stripe.com/guides/primer-on-machine-learning-for-fraud-protection)
- [How disputes work (Stripe Docs)](https://docs.stripe.com/disputes/how-disputes-work)
- [Visa Core Rules and Product and Service Rules (24 October 2026)](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf)
- [Visa Acquirer Monitoring Program Fact Sheet (2025)](https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf)

_Written on 1 January 2027. Costs, drop-off rates and report counts are chosen for illustration and don't describe any particular company's system._
