---
title: "Fintech Trends for 2027: Agent Payments and Security"
description: "When a customer reports an AI agent's bad purchase as fraud, what does the fraud model learn from it? In a run on synthetic data, recognising the agent wasn't enough. It took separating the agent's mistakes from the fraud labels as well to block far fewer good payments. Some predictions for agent payments and security in 2027."
pubDatetime: 2026-12-25T06:30:00Z
koSlug: fintech-trends-2027
tags:
  - agentic-commerce
  - payments
  - ai-agent
  - fds
---

I watched IBM's YouTube video on AI trends for 2027, and nearly all of it was about agents. In fintech, I expect payments to change the most.

The numbers are still small. Last December Visa predicted that [millions of consumers would be buying things through AI agents by the 2026 holiday season](https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-partners-complete-secure-agentic-transactions.html). According to November data from Forter, a fraud detection company, agent orders are [about one in 10,000](https://www.forter.com/blog/agentic-transaction-data/), and that is after daily agent orders grew to 25 times their level in the first half of the year. Most people will still pay for things themselves next year. I think this small slice of transactions will cause trouble in fraud detection systems (FDS) first.

## 1. What a separate account can stop

On 17 December Robinhood let customers [place investment orders directly from Muse, ChatGPT and Grok Bot](https://robinhood.com/newsroom/robinhood-muse-chatgpt-grokbot/). The agent can only use money placed in a dedicated account, and more than 250,000 customers have already opened one. Its credit card works in a similar way: the agent gets its own virtual card, and you [either approve each purchase or set a monthly limit](https://robinhood.com/us/en/support/articles/agentic-credit-card/). Korea is being more careful. It will [begin testing next year in a regulatory sandbox](https://www.fnnews.com/news/202612011440245388), and stage one only covers transfers between your own accounts and changes to payment dates.

I expect most services launched next year to work like this, with some money set aside for the agent. But a limit of 100,000 won doesn't stop an agent from spending 80,000 won on the wrong thing, and that kind of transaction is a headache for an FDS.

## 2. When an agent's mistake gets filed as fraud

If an agent buys the wrong thing, the customer didn't want that transaction, but it isn't card fraud either. When the customer calls the card company and says "I didn't buy this", it can still be filed as fraud, and the FDS then learns from that record as if it were the right answer.

I ran this on synthetic data to see how much it matters. I set the fraud rate at 0.015%, matching [the rate for card payments in Europe](https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf), and assumed that agent payments are 1% of all transactions, that 1% of those are wrong purchases, and that half of the wrong purchases get reported as fraud. Even at that level, one in four fraud labels is really an agent's mistake.

I trained four models and had each one block the top 0.1% of transactions by score.

| Knows it's an agent payment? | Mistakes removed from fraud labels? | Good agent payments blocked, per 10,000 | Fraud caught |
|---|---|---|---|
| No | No | 320 | 51% |
| No | Yes | 215 | 51% |
| Yes | No | 165 | 54% |
| Yes | Yes | 16 | 56% |

Fixing only the labels cuts the blocked payments by a third, and only telling the model that it's an agent cuts them by about half. Doing both brings them down to a twentieth. My reading is that with only the labels fixed, an agent connecting from an unfamiliar device and IP address still looks like a case of account takeover. With only the agent flag, the mistakes mixed into the fraud labels seem to make the model suspicious of agent payments in general.

Forter says many issuers still can't tell that a transaction came from an agent. Visa has already published [a specification that lets merchants recognise agents](https://developer.visa.com/docs/trusted-agent-protocol), so this should improve if that information reaches the issuers. But I couldn't find a dispute code for "the agent bought the wrong thing" in the public rules of either Visa or Mastercard. If it stays that way, card companies will stop at around the third row of the table even once they can recognise agents.

The difference is easy to miss if you only measure the FDS across all transactions. The third and fourth rows catch a similar share of fraud, 54% and 56%. And when the number of blocked transactions is fixed, blocking more agent payments means blocking fewer human ones, so the overall false positive rate comes out about the same too. You have to measure the false positive rate for agent payments separately.

One wrong purchase in 100 may be too harsh an assumption. In the main run, the third row blocks about 10 times as many good agent payments as the fourth. At a mistake rate of 0.2% that falls to 3 times, and at 0.05% to 1.5 times. I couldn't find a published figure for how often agents actually buy the wrong thing. A Visa study cited by Forter had 22 AI models complete shopping tasks with an average success rate of 57%, but not every failure is a wrong purchase, so that number can't be used as it is.

## 3. Watch the permission change before the transfer

In May, [tokens worth 150,000 to 200,000 dollars were drained](https://oecd.ai/en/incidents/2026-05-04-4a73) from a crypto wallet linked to Grok. It was reported as a prompt injection incident, but by one analysis the attacker [first sent the wallet an NFT that unlocked its restricted transfer functions](https://www.livebitcoinnews.com/a-free-nft-a-vanishing-post-and-174k-gone-from-groks-wallet/), and only then told it to send the money.

Fraud against accounts run by people tends to follow a similar order. Stripe's documentation says that attackers who take over an account usually [change the cardholder's phone number first](https://docs.stripe.com/issuing/controls/contact-info-change-alerts), so that the verification messages come to them. For an agent, the equivalent would be raising a limit, connecting a new tool or switching off per-purchase approval.

If I could add just one feature to an FDS, it would be the time between the last increase in the agent's permissions and the current payment. Even if the payment itself looks fine, a limit that went up tenfold five minutes ago is a good enough reason to check with the customer. For that, the FDS has to be able to look up when the limit was raised, and by how much, at the moment of payment.

## 4. What I want to know about Korea's payment hub

The Korea Financial Telecommunications and Clearings Institute (KFTC) is [testing an agent payment protocol](https://zdnet.co.kr/view/?no=20261203083136) with eight banks, six card companies, Naver Financial and Kakao Pay. The mandate a customer gives to an agent is registered with a central hub, and when an order comes in, the hub checks it against the mandate.

What I want to know is how much of that check the card companies get to see. Visa also keeps a record of what the customer asked for, but it [can only be retrieved for disputes](https://developer.visa.com/docs/visa-intelligent-commerce/concepts) and isn't available for other transaction processing. That makes sense for privacy, but it means an FDS can't see it at the moment it has to block a payment. The KFTC hub does its check before the payment, so there is room to do more here.

If card companies only receive a pass or fail, all they can do is stop orders that don't match. If they also learn which condition was broken, they have something to go on when a dispute comes in and they need to work out whether it was a mistake. If they learn when and how the permissions changed, they can build the feature from section 3. This won't solve everything, of course. If the mandate just says "one pair of running shoes", the wrong size will still pass. Even so, I hope the people building the protocol settle now which fields an FDS will need.

## 5. What to check at the end of next year

1. Agent orders will still make up no more than 1% of orders in Forter's data at the end of 2027.
2. In Korea, stage two, where agents can transfer money to other people's accounts, will not open to ordinary customers by the end of 2027.
3. Neither Visa nor Mastercard will create a separate dispute reason code for agent ordering mistakes by the end of 2027.

I'd like to be wrong about the third one.

---

**Related posts:**

- [Why a Single-Use Card Gets Charged Twice: The Gaps in Expressing an AI Agent's Authority as a Virtual Card](/en/agent-virtual-card-controls/)
- [[FDS] Finding the 0.015%: Transaction Sequence Models, Anomaly Detection and Graphs](/en/fds-foundation-models-anomaly/)
- [[Notes] Security was my best investment this year](/en/security-and-fds-2026/)

## References

- [Visa and Partners Complete Secure AI Transactions (Visa, 2025-12-18)](https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-partners-complete-secure-agentic-transactions.html)
- [Agentic Transaction Data: What AI Agent Purchases Reveal (Forter, 2026-11-18)](https://www.forter.com/blog/agentic-transaction-data/)
- [Robinhood Brings Agentic Trading Directly to Muse, ChatGPT, and Grok Bot (Robinhood, 2026-12-17)](https://robinhood.com/newsroom/robinhood-muse-chatgpt-grokbot/)
- [Agentic credit card (Robinhood Support)](https://robinhood.com/us/en/support/articles/agentic-credit-card/)
- [AI 에이전트로 결제·이체 가능해진다 (Financial News, in Korean, 2026-12-01)](https://www.fnnews.com/news/202612011440245388)
- [2025 Report on Payment Fraud (EBA·ECB, 2025-12)](https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf)
- [AI Prompt Injection Exploit Drains Grok-Linked Crypto Wallet (OECD.AI)](https://oecd.ai/en/incidents/2026-05-04-4a73)
- [A Free NFT, a Vanishing Post, and $174K Gone From Grok's Wallet (Live Bitcoin News)](https://www.livebitcoinnews.com/a-free-nft-a-vanishing-post-and-174k-gone-from-groks-wallet/)
- [Trusted Agent Protocol (Visa Developer)](https://developer.visa.com/docs/trusted-agent-protocol)
- [Visa Intelligent Commerce: Concepts (Visa Developer)](https://developer.visa.com/docs/visa-intelligent-commerce/concepts)
- [Contact information change alerts (Stripe Docs)](https://docs.stripe.com/issuing/controls/contact-info-change-alerts)
- ['K-에이전트 결제' 만든다 (ZDNet Korea, in Korean, 2026-12-03)](https://zdnet.co.kr/view/?no=20261203083136)

_Written as of 25 December 2026. The table in section 2 is the average of 10 runs, each with 1.5 million synthetic transactions for training and another 1.5 million for evaluation. The runs with lower mistake rates were repeated five times each. The agent share, mistake rate and reporting rate are all assumptions. I set the chance of an agent payment appearing to come from a new device, and from an unfamiliar IP address, at 90% each. Even at 50%, it still took both changes to make a large difference. Forter sells fraud detection products and its figures are based only on its own customers. Reports on the Grok wallet incident differ on the amount lost, and some say most of it was returned._
