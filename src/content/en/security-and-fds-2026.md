---
title: "[Notes] Security was my best investment this year"
description: "In my own account this year it wasn't Nvidia or Google that did best. It was security stocks. A bit about stocks, and some rambling about how security and fraud detection fit together."
pubDatetime: 2026-12-20T13:48:00Z
koSlug: security-and-fds-2026
tags:
  - fds
  - fraud-detection
  - financial-ai
  - machine-learning
---

Of the stocks I invested in this year, the security-related ones did best.

On the AI side, Nvidia fell a lot. Google went up, but not by a huge amount (and if you had held it since January you'd actually be down). Physical AI didn't keep up with security either. That's purely my own account, though the market looked fairly similar. By 18 December, Palo Alto was up 165% for the year and CrowdStrike 118%, while Nvidia was down 24%.

The funny part is that back in February, security stocks crashed because of AI. Anthropic released a tool that finds vulnerabilities in code, [people sold because they wondered what would be left for security companies to do](https://www.bloomberg.com/news/articles/2026-02-20/cyber-stocks-slide-as-anthropic-unveils-claude-code-security), and CrowdStrike lost 17% in two trading days. Then [more hacking started to involve AI](https://io-fund.com/ai-stocks/ai-trends-2026-cybersecurity-stocks-rally), and the same stocks went back up because now we'd need more security. The reason was AI both times and the reading of it flipped within months, so I don't claim to understand share prices.

## Security and fraud detection

I work in fintech, so when people talk about security being hot, my mind goes to the FDS, the fraud detection system. Very roughly, security tries to keep people out of accounts that aren't theirs, and the FDS tries to catch them when they're already in and moving money out. It's never that tidy in practice. An FDS also looks at logins, devices and IP addresses, so the two share quite a lot of data.

An incident at SC First Bank in Korea a few days ago seems to sit right between the two. Someone got into an add-on service for its internet banking, and the user numbers and account numbers of 236 customers leaked. [There were attempts to transfer money, but thankfully they all failed](https://www.ddaily.co.kr/page/view/2026121713391443628). The bank took the service down, blocked the IPs, and then [registered the affected accounts in its FDS](https://www.etnews.com/20261217000392) so it could watch them. Those customers also have to pass a face check before they can make a transfer on mobile. Even once the security team has stopped the attack, nobody knows when a leaked account number will be used, so the FDS has to keep an eye on it from then on.

In India, money really did go out. In October a lender in Hyderabad [lost around ₹33 million (about US$0.35 million) in 87 minutes](https://the420.in/hyderabad-nbfc-api-cyberattack-3-crore-fraud/), sent in 183 transfers to 52 accounts. That's about ₹180,000 each, and at a company that pays out loans every day, I doubt any single one would have looked odd. It's a different story if you know someone is inside the system, and the people likely to know that first are the security team.

## Using leaked accounts as a feature

This next bit is me being a data scientist about it.

Whether an account has been leaked is a good feature for a fraud model. It's also easy to get wrong when you build the training data. SC First Bank was breached on the evening of the 13th and found out on the 14th. If you pull the data later and mark those accounts as leaked from the evening of the 13th, the model gets to answer with something nobody at the bank knew that night. It scores well in testing and then does worse in production. This is ordinary data leakage.

Marking them from the moment the security team found out isn't quite right either. Say the team knew at 9 a.m. but the list of accounts only reached the FDS at 11. A transfer at 10 went through with the FDS none the wiser. So the flag should start when the list arrived in the FDS.

Writing this, I'm starting to think that shortening those two hours comes before building a better model. The Indian lender lost that money in 87 minutes. If it takes two hours to hand over a list, a good model doesn't help much.

## Next year

I don't know if security stocks will go up again next year. An article from early December had [Palo Alto on a P/E of 810 and CrowdStrike on 2,263](https://www.cnbc.com/2026/12/08/cybersecurity-stocks-post-quantum-upgrades.html), which does look a bit expensive. They could also drop hard on a single piece of news, like they did in February.

Still, I don't see AI reducing the amount of security work. People on the fraud side will probably need to know more about security too. It was good to my account this year, so I should put in some study next year.

---

**Related posts:**

- [[FDS] Finding the 0.015%: Transaction Sequence Models, Anomaly Detection and Graphs](/en/fds-foundation-models-anomaly/)
- [[FDS] How Does Stripe Judge Payment Fraud in 100ms?](/en/fds-stripe-radar/)

## References

- [Cyber Stocks Slide as Anthropic Unveils 'Claude Code Security' (Bloomberg)](https://www.bloomberg.com/news/articles/2026-02-20/cyber-stocks-slide-as-anthropic-unveils-claude-code-security)
- [3 AI Trends Driving the 2026 Cybersecurity Stocks Rally (I/O Fund)](https://io-fund.com/ai-stocks/ai-trends-2026-cybersecurity-stocks-rally)
- [Where to invest in cybersecurity beyond CrowdStrike and Palo Alto Networks (CNBC)](https://www.cnbc.com/2026/12/08/cybersecurity-stocks-post-quantum-upgrades.html)
- [SC First Bank leaks data of 236 customers, transfer attempts reported (Digital Daily, Korean)](https://www.ddaily.co.kr/page/view/2026121713391443628)
- [Personal data also leaked at Woori Bank and SC First Bank (ETNews, Korean)](https://www.etnews.com/20261217000392)
- [₹3.3 Crore Siphoned in 183 Transfers After API Breach at Hyderabad NBFC (The420)](https://the420.in/hyderabad-nbfc-api-cyberattack-3-crore-fraud/)

_Written as of 20 December 2026. Share prices compare Yahoo Finance closes on 18 December with the last trading day of last year. None of this is investment advice. The Indian case is based on what the company reported to police, and both incidents are still under investigation._
