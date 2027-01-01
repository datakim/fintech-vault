---
title: "[FDS] Payments for Fraud Teams (3) Mobile Wallets and QR Codes"
description: "Pay by phone and you might be using a saved card, a stored balance or a card built into the phone. In South Korea you can even pay with your face. Each takes a different route and gets attacked in a different place. With examples from the US, South Korea, Singapore and China."
pubDatetime: 2026-12-31T23:02:00Z
tags:
  - fds
  - fraud-detection
  - payments
  - fintech
koSlug: payments-for-fds-3-wallets-qr
---

Paying by phone looks the same every time. You glance at the screen, or type a six-digit code, and you're done. Behind that, one payment may have gone to your card issuer, another may have come out of a balance you topped up last week, and a third may have used a card number that exists only in your phone.

For the customer the difference hardly matters. For a fraud team, it decides who can still stop the payment and when. If you haven't read [part 1](/en/payments-for-fds-1-card/), it helps to know how an ordinary card payment travels first.

![How a payment moves with a saved card, a stored balance, a card in the phone and a face](/pay3-routes-en.svg)

## A saved card

You add your card to PayPal, or to Kakao Pay in South Korea, and confirm each payment in the app. It's still a card payment. The issuer approves it, and Kakao Pay's [developer documents](https://developers.kakaopay.com/docs/payment/online/single-payment) show an approval number from the card company coming back.

What can change is the shop's name. Korea's Toss Pay notes that a card statement [may show the name of the company behind Toss](https://docs-pay.toss.im/llms-full.txt) and not the shop. That alone doesn't mean the issuer has no idea which shop it was. But if the authorisation request also carries only the wallet's name, the issuer can't easily tell whether this is somewhere the customer normally goes. Visa's rules depend on the type of wallet. If the wallet tops itself up from your card for each purchase and then pays the shop, the record shows [both the wallet's name and the seller's](https://usa.visa.com/content/dam/VCOM/global/support-legal/documents/digital-wallet-guide-october-2024.pdf). If it only passes your card details along, the record shows just the seller's.

It also means a criminal may not need a card number. Someone who takes over a wallet account and gets past its payment password can pay with the cards saved in it. In November 2025, around 60 customers of the Korean marketplace Gmarket [found mobile gift cards bought with their saved cards](https://www.khan.co.kr/article/202512031339001/), for roughly 30,000 to 200,000 won each (about \$20 to \$140).

An issuer would see a few small payments on different cards, perhaps without knowing they were for gift cards. The wallet company is better placed. If a lot of accounts that had never bought a gift card all bought the same one within an hour, it could spot that. (I don't know whether that's how this case went.) So besides limits on each account, I'd track **how many accounts bought their first gift card in the past hour** across the whole service.

## A stored balance

If you pay from a balance in Venmo or Toss, no card company is involved. Leaving fees aside, the wallet company lowers your balance and owes the shop that much more.

Some "bank account" payments work this way underneath. Toss Pay doesn't move money from your bank to the shop. It [tops up your Toss balance first and pays from that](https://docs-pay.toss.im/llms-full.txt). One tap creates two records, a top-up and a purchase. If you count them as two separate actions, an ordinary purchase looks like a burst of activity.

With no issuer behind it, the wallet company is the last one who can stop the payment, and it's the one customers turn to when something goes wrong. When 8 Toss customers lost [9.38 million won](https://m.boannews.com/html/detail.html?idx=88808) (around \$7,800 at the time) in 2020 through payments they hadn't made, Toss refunded all of it. It said it hadn't been hacked and that personal details leaked elsewhere had been used.

Here you need to watch money coming in as well as going out. Plenty of people log in from a new phone, top up \$400 or buy a gift card. If someone does all three within five minutes, I'd want to look. When separate teams keep the login, top-up and payment records, putting them in order for each customer is a fair bit of work in itself.

## A card in the phone

Apple Pay is different again. When you add a card, you get a new number that only works on that phone. When you tap, the terminal receives that number and [a code that changes every time](https://support.apple.com/en-us/101554). The network matches it to your real card and asks the issuer to approve. If a shop is hacked, the stolen number is little use without the next code.

Criminals go around the code. They **add someone else's card to their own phone**. Police and regulators in Singapore counted [at least 656 reports in the last three months of 2024](https://www.mas.gov.sg/news/media-releases/2025/joint-news-release-by-spf-csa-and-mas), with losses of at least S\$1.2 million. It works like this:

1. The victim types their card details into a fake shop.
2. The criminal adds that card to Apple Pay on their own phone.
3. The issuer texts the victim a code.
4. The fake shop says "enter the code to confirm your payment", and the victim does.
5. The criminal links a local accomplice's phone to that Apple wallet, and the accomplice taps to pay for electronics or luxury goods in real shops. To the issuer, the card was added with the right code.

By step 5 it's hard to catch, so the issuer has to look closely at step 2. Apple [passes on details](https://support.apple.com/guide/security/adding-credit-or-debit-cards-to-apple-pay-secdc2567239/1/web/1) such as the phone number, the device and account activity, and the issuer decides whether to allow the card. Google describes [three outcomes](https://developers.google.com/pay/issuers/tsp-integration/tsp-config): add it, ask for more proof, or refuse. If the phone number doesn't match the one on file, or cards in several names are going into one phone, a text message isn't enough. Ask the customer to confirm in the bank's own app.

The wording of the text matters more than you'd think. If you're in the middle of buying something, "Your code is 1234" looks like part of the purchase. "Someone is adding your card to Apple Pay on another phone" gives you a reason to stop. Google [tells issuers](https://developers.google.com/pay/issuers/guides/overview/best-practices) to say what the code is for, and I'd check that message before spending more time on the model.

## Paying with your face

In South Korea you can leave the phone in your pocket. With Toss FacePay you look at a camera on the shop's terminal and the payment goes through. You set it up in the Toss app by checking your ID, registering your face and [linking a card or bank account](https://toss.im/tossfeed/article/facepay-faq). Once the terminal recognises you, the money comes from whatever you linked. With a linked card, the rest works much like the saved card above.

Apple Pay may check your face too, but it's doing a different job. Your own phone checks that you're its owner, and [your face data never leaves it](https://support.apple.com/en-us/102381). FacePay sends the picture to Toss, which works out [which registered person you are](https://zdnet.co.kr/view/?no=20260902101653). By September 2026 more than 7 million people had signed up. So besides fraud, Toss has to worry about taking you for someone else.

Toss screens out fake faces made from photos or video. If someone else looks very like you, a twin for example, it asks for something more, such as the last digits of a phone number. It also [promises a full refund](https://toss.im/tossfeed/article/facepay-qna) if a fraudulent payment gets through. If I ran fraud for a service like this, I'd watch the moment a face is registered as closely as a card being added to Apple Pay. A large payment right after a face was added or changed deserves a second check.

## Who shows the QR code

QR payments look alike, but a lot depends on who is showing the code.

![The steps and weak spots when the shop shows a QR code and when the customer does](/pay3-qr-en.svg)

**When the shop shows it**, the code tells your app who to pay. You scan it, the shop's name appears, and if it's a printed sticker you type the amount yourself. A code generated on the till for each sale has the amount in it already.

**When the customer shows it**, the code says whose wallet to charge. The shop scans it and sends a payment request, and for small amounts that may be approved without the customer doing anything else. Anyone who photographs the screen could use it, so these codes don't last long. WeChat Pay's is valid for [one minute](https://pay.weixin.qq.com/doc/global/v2/zh/4013637942), and South Korea's 2018 standard for QR payments set [three](https://www.fsc.go.kr/no010101/73398) for codes that change.

Where the money comes from after the scan depends on the service. South Korea's ZeroPay takes it [from a bank account or a prepaid balance](https://www.zeropay.or.kr/UI_HP_010_01_02.act), and other apps can charge a saved card. If your records only say "QR", you won't know whether to call the bank or the card company when something goes wrong.

## How QR payments are attacked

Printed codes can be **covered with a sticker**. It takes no technical skill. New York investigators found [64 fake QR stickers](https://www.nyc.gov/assets/doi/press-releases/2026/September/Enescu.DANY.09.30.2026.pdf) on parking meters in Manhattan. According to prosecutors, they led to a site that asked for card details. In South Korea, stickers have turned up [on shared scooters](https://www.korea.kr/news/policyNewsView.do?newsId=148935455).

Payment QR codes often include a check value, but it's there to catch damaged data. It doesn't tell you who made the code, and a forger can produce a valid one. So the app has to do the checking after the scan. At the least I'd want it to show the shop's name in large letters and warn me if the code doesn't belong to a registered shop.

It also helps to know how many QR payments each shop normally gets. If a noodle shop's code goes from 40 payments a day to none, while a personal account opened nearby last week starts receiving 40 small payments a day, someone should take a look.

Codes shown by customers can be **captured from the screen**. In January 2026 a restaurant owner in Hangzhou, China, took an order over a video call from someone who asked to see the restaurant's payment code. The owner opened Alipay to show the code for receiving money. While they were switching screens, the code for paying appeared for a moment. The caller captured it and [charged them 999 yuan](https://m.gmw.cn/2026-01/14/content_1304303309.htm). The police notice explains that, unless you change the setting, Alipay's code for paying doesn't ask for a password up to 1,000 yuan inside China.

If I had this payment data, I'd first check how common payments of around 999 yuan normally are. A limit for asking for a password gives criminals a reason to stay just under it. I'd also compare locations. If the customer's phone is in Hangzhou and the terminal is in another city, it's worth asking again even though the code is valid. You need consent to use location and it's sometimes wrong, so I wouldn't block a payment on that alone.

## The US and South Korea

In South Korea, one app often handles saved cards, a balance and QR codes. The central bank counted [38.2 million wallet payments a day](https://www.bok.or.kr/portal/bbs/B0000502/view.do?nttId=11064870&menuNo=201265) in the first half of 2026, worth 1.23 trillion won. At payment companies such as Kakao Pay and Naver Pay, 58.1% of the value came from cards and 34.9% from stored balances. So the same company handles payments an issuer will check again and payments where it's on its own. Even if one model scores them all, I'd set the limits separately.

In the US, [14% of in-person payments](https://www.atlantafed.org/-/media/Project/Atlanta/FRBA/Documents/research-and-data/surveys/consumer-payments/survey-diary-consumer-payment-choice/2025/2025-SDCPC-results-report.pdf) were made with a phone or other mobile device in 2025, up from 11% a year earlier. Venmo lets you pay [from a balance or a linked card](https://venmo.com/legal/us-payment-method-rights). For a US team I'd begin with cards being added to phones and with saved cards. In South Korea I'd add stored balances from the first day.

Apple Pay is newer there. It arrived in 2023 with a single issuer, Hyundai Card, and [two banks joined](https://support.apple.com/ko-kr/102897) in November and December 2026. If I were at an issuer launching it now, I'd start with how to check that the person adding a card is the cardholder.

## What to watch for each route

| Route | Last one who can stop it | What criminals want | First thing to look for |
| --- | --- | --- | --- |
| Saved card | the issuer | the wallet account | new phone, then a first gift card purchase |
| Stored balance | the wallet company | the account and its linked bank | login, top-up and payment within minutes |
| Card in the phone | the issuer, above all when the card is added | the texted code | cards in several names on one phone |
| Face | the issuer, if a card is linked | face registration, lookalikes | a large payment right after a face is added or changed |
| QR shown by the shop | the wallet company for a balance, the bank for an account, the issuer for a card | the spot where the code is displayed | a busy shop's payments suddenly stopping |
| QR shown by the customer | the same as above | the screen | amounts just under the password limit, distant terminals |

If someone hands you wallet data, open the payment method column first. If it only says "wallet", ask for the detail behind it. If the customer paid with a saved card, the issuer had another chance to spot fraud. If they paid from a balance, the wallet company was on its own.

Part 4 goes back to the online sneaker shop. Its model says an order has a 10% chance of being fraud, and we'll work out whether to accept it.

---

**In this series:**

- [[FDS] Payments for Fraud Teams (1) What Happens When You Pay \$100 by Card](/en/payments-for-fds-1-card/)
- [[FDS] Payments for Fraud Teams (2) What Each Company Can See](/en/payments-for-fds-2-parties/)
- [[FDS] Payments for Fraud Teams (4) The Detection System](/en/payments-for-fds-4-system/)

## Sources

- [Digital Wallet Guide (Visa, October 2024)](https://usa.visa.com/content/dam/VCOM/global/support-legal/documents/digital-wallet-guide-october-2024.pdf)
- [Apple Pay security and privacy (Apple)](https://support.apple.com/en-us/101554)
- [Adding cards to Apple Pay (Apple Platform Security)](https://support.apple.com/guide/security/adding-credit-or-debit-cards-to-apple-pay-secdc2567239/1/web/1)
- [Issuer best practices (Google Pay)](https://developers.google.com/pay/issuers/guides/overview/best-practices)
- [Joint release on phished cards in mobile wallets (Singapore Police, CSA and MAS, 17 February 2025)](https://www.mas.gov.sg/news/media-releases/2025/joint-news-release-by-spf-csa-and-mas)
- [Toss FacePay Q&A (Toss, April 2025, in Korean)](https://toss.im/tossfeed/article/facepay-qna)
- [Interview with the FacePay team (ZDNet Korea, 2 September 2026, in Korean)](https://zdnet.co.kr/view/?no=20260902101653)
- [Face ID (Apple)](https://support.apple.com/en-us/102381)
- [EMV QR Codes (EMVCo)](https://www.emvco.com/emv-technologies/qr-codes/)
- [Manhattan parking meter case (NYC Department of Investigation, 30 September 2026)](https://www.nyc.gov/assets/doi/press-releases/2026/September/Enescu.DANY.09.30.2026.pdf)
- [2025 Survey and Diary of Consumer Payment Choice (Atlanta Fed)](https://www.atlantafed.org/-/media/Project/Atlanta/FRBA/Documents/research-and-data/surveys/consumer-payments/survey-diary-consumer-payment-choice/2025/2025-SDCPC-results-report.pdf)
- [Electronic payment services, first half of 2026 (Bank of Korea, in Korean)](https://www.bok.or.kr/portal/bbs/B0000502/view.do?nttId=11064870&menuNo=201265)
- [QR payment standard (Financial Services Commission, South Korea, 2018, in Korean)](https://www.fsc.go.kr/no010101/73398)
- [Single payment API (Kakao Pay, in Korean)](https://developers.kakaopay.com/docs/payment/online/single-payment)
- [Toss Pay developer documents (in Korean)](https://docs-pay.toss.im/llms-full.txt)

_Written on 1 January 2027. The noodle shop and top-up examples are made up. The New York case is an indictment, not a conviction. Payment methods and time limits vary by service and change often. Won to dollar figures are rough._
