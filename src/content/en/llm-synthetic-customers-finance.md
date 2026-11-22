---
title: "Synthetic Customers in Finance: What a 9,300-Response Survey Experiment Means for Service, Risk and Market Simulation"
description: "Ask an LLM for purchase intent on a 1 to 5 scale and it mostly answers 3. Let it answer in words, map those words to a score distribution by similarity to anchor statements, and it recovers human product rankings at 90% of the human test-retest ceiling. What the PyMC Labs and Colgate-Palmolive experiment actually showed, and how far the method carries into customer service, app screens, risk and market simulation."
pubDatetime: 2026-11-22T02:20:00Z
koSlug: llm-synthetic-customers-finance
tags:
  - financial-ai
  - llm
  - machine-learning
---

Show GPT-4o a concept for a new toothpaste, ask how likely it is to buy on a scale from 1 to 5, and it picks 3 almost every time. Real consumers who saw the same concept mostly answered 4 or 5, and the model hardly ever used 1 or 5.

That is where a paper posted to arXiv in October 2025 starts. Its authors are from PyMC Labs, a consultancy founded by developers of the probabilistic programming library PyMC, and from Colgate-Palmolive. The data come from 57 concept surveys that "a leading corporation" in personal care ran in the United States, with 9,300 respondents in all, and the researchers measured how well LLM synthetic consumers reproduced those people's answers. When they stopped asking for a number and instead let the model answer in words, then converted the words into a score distribution (a method they call SSR, semantic similarity rating), the results changed a great deal.

Financial firms run plenty of surveys too. They ask for satisfaction after a support chat, test demand before launching a product and check usability whenever the app changes. If synthetic customers could take over some of that, cost and speed would change, and a close reading of the paper shows fairly clearly which parts carry over to finance and which do not. The same test applies to investor simulations such as MiroFish and TwinMarket, which take the idea up to the scale of a whole market.

## 1. Ask for a number and you get a 3

The setup is simple. For each real respondent the researchers built a synthetic consumer with the same attributes (age, gender, region, income and so on), showed it the same concept image the person had seen and asked about purchase intent. They used GPT-4o and Gemini 2.0 Flash.

When the models could only reply with an integer from 1 to 5, the answers piled up at 3. Measured by KS similarity (one minus the largest gap between the two cumulative distributions), their resemblance to the human distribution was 0.26 for GPT-4o and 0.39 for Gemini. The researchers also tried rewriting the system prompt to push the models towards the ends of the scale, and the distributions looked a little more human while the models got worse at ranking the products.

So they changed the question. The synthetic consumer states its purchase intent in a short free-text reply, and an embedding model (OpenAI's text-embedding-3-small) turns that reply into a vector. The method then measures cosine similarity between that vector and five anchor statements running from "I'd definitely buy it" to "I definitely won't buy it". The similarities are not used as probabilities directly: the lowest of the five is subtracted and the rest are scaled to sum to one. In embedding space "definitely buy" and "definitely won't buy" are both sentences about buying, so their similarities differ only slightly, and without the subtraction the distribution comes out almost flat.

Each reply therefore becomes a probability for every point from 1 to 5 rather than a single score. A reply like "looks like it cleans well, but if it costs more I won't bother switching" could be a 2 or a 3 even to a human reader, and that ambiguity survives in the distribution. The researchers wrote six anchor sets and averaged the distributions they produced.

![Asked for a number, synthetic consumers mostly pick 3. SSR turns a synthetic customer's free-text reply into a 1 to 5 distribution using its similarity to five anchor statements](/synth-ssr-en.svg)

_Figure 1. Asking for a number versus SSR. The reply and similarity values are made up to illustrate the method. (Method: Maier et al., 2025)_

## 2. The 90% is measured against people re-surveyed

The headline number is "90% of human test-retest reliability". Human surveys also come out a little differently when you repeat them with new respondents, so the authors first set a ceiling on what a synthetic panel could be expected to reach. For each survey they split respondents at random into two halves, measured how closely the two halves' mean purchase intent moved together across concepts, and averaged that over 2,000 splits. The correlation between synthetic and human results divided by this ceiling is what they call correlation attainment.

SSR reached about 90% correlation attainment with both GPT-4o and Gemini. The Pearson correlation itself is around 0.72 for GPT-4o. Because the human means for the 57 surveys sit mostly near 4, even two halves of the same human sample correlate only at about 0.8, and the 90% is measured against that ceiling. Distributional similarity rose to 0.88 for GPT-4o and 0.80 for Gemini, far better than with direct scores. Showing the concept as text instead of an image lowered correlation attainment to 82% for GPT-4o and 73% for Gemini.

On ranking alone, SSR was not far ahead. Direct scores already reached about 80% correlation attainment, and having the same model turn its own free text into a 1 to 5 score scored 85% with GPT-4o and 92% with Gemini, close to SSR. Where SSR clearly won was the shape of the distribution. A LightGBM baseline trained on five demographic and three product features, fitted on half the surveys and tested on the other half, reached only 64.6%.

Some demographic patterns came through. Among people, middle-aged respondents showed higher purchase intent than younger and older ones, and GPT-4o's synthetic consumers showed the same shape. Synthetic consumers told they were on a tight budget lowered their purchase intent. Differences by gender and region were not reproduced well, though those attributes did not move the human results much either.

The free-text replies come as a bonus. Human answers to the open questions were often as short as "it's good". The synthetic consumers gave reasons: one said a product seemed too high-end for its budget, another that it did not trust the "microbiome" talk. They also scored weaker concepts lower than people did, so they showed less of the generosity common in human surveys.

The result most worth remembering comes from a run without demographics. Shown only the concept, the synthetic consumers gave nearly every product a 4 or 5. Distributional similarity actually rose to 0.91, and even the mean and standard deviation matched the human data. Correlation attainment, though, fell to around 50%. The overall distribution looked just like the human one, yet the panel could not tell better products from worse.

The authors also list limitations. The six anchor sets were tuned by hand on these same 57 surveys, so nobody yet knows whether they work on other surveys. They suggest the method worked for personal care because the models saw plenty of discussion of those products in forums and reviews during training, and warn that in domains where that background is thin the model can invent plausible-sounding preferences. Their conclusion is not that synthetic panels replace people, but that companies can screen concepts synthetically first and save human panels for the most promising candidates.

## 3. The synthetic respondent and the score mapping come apart

SSR has two parts. In one, an LLM given a persona plays the customer and answers in words. In the other, that text is compared with anchor statements and turned into a score distribution. The paper validates the two together, but the second part can be applied just as well to text written by people.

Financial firms already hold a lot of text written by people: support chats, call transcripts, app reviews and complaint records, some of it labelled with outcomes such as a satisfaction score or whether a complaint followed. The paper only validated the mapping on LLM replies, though, and human text is shorter and far less uniform, so there is no guarantee it carries over. Every idea below is a hypothesis to test on your own data.

Figure 2 sorts the possible uses by area. Under each column is the data that would serve as ground truth for checking the results, and the places that have ground truth and do little harm when wrong are the ones to try first.

![Where synthetic customers fit in finance, across customer service, screens and documents, risk and market simulation, marked as worth trying now, usable with conditions, or not to be done](/synth-map-en.svg)

_Figure 2. Where synthetic customers and SSR could be used in finance. Under each column is the data to use as ground truth._

## 4. Turning support chats into satisfaction distributions

Post-chat satisfaction surveys have low response rates, and the customers who answer tend to be either delighted or angry. If you could estimate satisfaction from the transcripts of chats nobody rated, agent reviews and decisions about which query types to fix first could rest on far more data.

The validation design can copy the paper. Treat chats that do have a CSAT response as ground truth and, for each agent or query type, measure with KS similarity how closely the estimated distribution matches the real one. For ranking, check how closely group-level mean satisfaction moves with the real figures, but first compute the human ceiling by splitting respondents in half. When groups have few responses that ceiling comes out lower than you might expect, and no method will beat it.

Korean support chats have a trap. Customers close almost every chat with a polite "thank you" whatever they felt, and "괜찮아요" (literally "it's fine") often means "no thanks", so embedding the raw transcript and comparing it with the anchors gets pulled around by these phrases. I think it works better to have an LLM read the transcript, write one or two sentences on how the customer probably feels after the chat, from the customer's side, and then map those sentences. The real customer's transcript takes the place of the persona, which also keeps the design close to the paper's.

The anchor statements need to be rewritten in the register customers actually use, and, as in the paper, several sets averaged together. Since the paper's anchors were tuned on its evaluation data, keep the chats used to choose anchors strictly separate from the chats used to measure performance.

The same approach can measure the risk of a complaint escalating. With five anchors running from "everything I wanted to know is sorted" to "I'm taking this to the Financial Supervisory Service", every chat gets a probability for each level. You can set a rule such as handing a chat to a senior agent once the probability of level 5 passes a threshold. Actual complaint filings provide the ground truth, so where to put that threshold can also be decided from data.

Another use is to let synthetic customers read new FAQ entries or chatbot answers before release. Show an answer to personas such as a first-time app user, an older customer and someone already annoyed, and ask in words whether they feel their problem is solved. Follow-up questions like "so when do I actually get my refund?" turn out to be more useful than any score. As I noted in [the post on LLM judges](/en/llm-judge-financial-chatbot/), customers played by a model are more cooperative than real ones, so this step only filters problems before launch. When an LLM judge scores answers 0 to 2 directly, it is also worth checking whether its scores bunch in the middle, and if they do, an anchor-based mapping makes a useful comparison.

## 5. App screens and product documents

App copy and concepts for new features can also be screened by a synthetic panel when there are many candidates. A fintech that runs its own app, however, can A/B test with real users cheaply and quickly, so replacing surveys means less to it than to a consumer goods company. The value shows up when the number of experiments you can run at once is fixed and the candidate list has to shrink, or when you are polishing the screen for a new product that has no traffic yet.

It cannot replace usability testing. In the paper the synthetic consumers saw a single concept image, and a model never feels the friction of a badly placed button or a third identity check.

Product disclosures and terms raise a different question. You can have personas with low financial literacy, or older customers, read a disclosure and explain in their own words what the product is. That way you find, in advance, wording that leads people to think their capital is guaranteed or to miss an early-exit fee. The paper's finding that age and income effects were reproduced well gives this some support, but an LLM reads the whole document carefully and so understands it better than real customers do. It can surface candidate wording that might mislead, but it is not evidence that customers understood, and it should not be cited as proof of meeting the duty to explain under Korea's Financial Consumer Protection Act.

## 6. In risk, use it only to protect customers

Support chats contain signals from customers who are struggling to repay. Capturing phrases like "I don't think I can pay my card bill this month" on a repayment-stress scale lets you offer help such as information on debt restructuring before things get worse. Under Korea's Individual Debtor Protection Act, in force since October 2024, a borrower in arrears can ask the lender to restructure the debt, and the lender must reply within 10 business days. Using the signal to tell the customers who need it about this option costs little for either side.

Using the same signal to cut credit limits or as an underwriting variable is another matter. If customers who explain their situation in a support chat are penalised for it, they will stop explaining, and the signal disappears. If the way people describe hardship differs by age group or other characteristics, fairness problems follow as well.

Asking a synthetic customer whether it would repay a loan, and treating the answer as a default prediction, is something not to do. Stated purchase intent is already a poor guide to actual purchases, and repayment depends on income and existing debt rather than intent. LightGBM lost to the LLMs in the paper because it had only eight features and never saw the concept descriptions, which says nothing about LLMs beating credit scoring models trained on credit bureau data.

## 7. Simulating market participants

Instead of interviewing synthetic customers one at a time, you can release thousands into a shared space and let them influence each other, and then you have a market simulation. MiroFish, with about 86,000 GitHub stars as of November 2026, is the best-known open-source project in this direction. Give it seed material such as news, policy drafts or financial signals and it builds thousands of agents with personalities and long-term memory that interact with one another, then writes up the outcome as a prediction report. Its simulation engine is OASIS, a social media simulator from the CAMEL-AI team, and the project was incubated with support from China's Shanda Group. The demos in the repository, however, cover a public opinion incident involving a university and a guess at the lost ending of the novel *Dream of the Red Chamber*, while the financial forecasting examples are still listed as coming soon.

TwinMarket goes further and publishes validation results. Built by researchers at the Chinese University of Hong Kong, Shenzhen and Nanjing University, it creates synthetic investors from the profiles and trades of 639 users of Xueqiu, a Chinese investor community. In the validation run, 100 GPT-4o agents traded stocks for five months from June 2023 while posting to a simulated social network. The simulation reproduced statistical features of real markets such as fat-tailed returns, volatility clustering and the link between volume and returns. When exaggerated, rumour-like headlines were fed to the investors at the centre of the network, the ratio of sell orders to buy orders jumped from 0.495 to 0.997 and prices fell.

The lesson of section 2 applies here directly. The comparison table in the TwinMarket paper shows two existing rule-based agent models also reproducing much of the fat tails and volatility clustering. By return kurtosis, the real market came in at 7.26, TwinMarket at 5.24 and the rule-based models at 4.47 and 4.99. Matching the statistical shape of a market is like SSR without personas scoring 0.91 on distributional similarity: it is not evidence that the simulation can say which price path a particular event will lead to. A survey can be repeated with new respondents, but market history happens once, so even defining what it would mean for a simulation to be right is hard.

An experiment Alejandro Lopez-Lira of the University of Florida released in April 2025 shows a different kind of risk. In a simulated market with an order book and clearing rules, LLM agents told to act as value investors, momentum traders or market makers stuck consistently to the strategies they were given. The market as a whole showed price discovery, bubbles and underreaction. The study also points out that prompts can make agents behave alike in ways that affect market stability. If many firms build real trading agents on similar foundation models, they may react to the same news in the same direction.

The market-side work closest to SSR is a 2023 paper by Leland Bybee, who had GPT-3.5 read Wall Street Journal articles from 1984 to 2021 and give expectations for stock returns and macroeconomic variables. Those expectations lined up well with existing surveys such as the American Association of Individual Investors survey, the Duke CFO Survey and the Survey of Professional Forecasters. Like the human surveys, the return expectations extrapolated recent returns and were negatively correlated with returns that followed, and the correlation with the surveys held for articles from outside the training period. When a question can be checked against an existing survey, synthetic investors can be validated too.

If a financial firm uses market simulation, I think stress scenarios are a better fit than price forecasts. Questions like which customer groups react first when a rumour about a bank spreads through investor communities, or how to word an outage notice so that anxiety spreads less, are about widening the set of paths you have prepared for rather than predicting the right answer.

## 8. My take

If I were trying this method in finance for the first time, I would start with customer service. The text is already there, satisfaction responses and complaint records supply ground truth so the paper's validation can be repeated, and a wrong estimate does not immediately hurt a customer. The first job is to split the rated chats in half and measure how well people agree with people. If that number is low, no model will do better.

The lesson from the paper that will last longest is that a matching distribution and a real signal are different things. Synthetic consumers without personas produced exactly the human distribution and still could not tell products apart, and the prompt that pushed models towards the ends of the scale bought a better distribution at the cost of the ranking. A synthetic panel should be judged by whether it ranks many candidates the way people do, not by whether one result looks plausible, and claims that a market simulation reproduces stylised facts deserve the same reading.

Anyone applying this in Korean will need to choose their own anchor statements and embedding model. The paper used English anchors and a single OpenAI embedding model, and left open whether other embedding models would do better. Korean customer service language is full of soft refusals and ritual politeness, so performance is likely to be decided right there. There is talk that market research is finished, but what the paper actually shows is that screening candidates before asking people has become cheap, and not much more than that.

---

**Related posts:**

- [What to Decide Before an LLM Grades a Financial Chatbot's Answers](/en/llm-judge-financial-chatbot/)
- [How Do You Grade an LLM? Eleven Evaluation Methods, Sorted into Four Families](/en/llm-evaluation-methods/)
- [What the Risk Function Has to Change When AI Agents Run Bank Work](/en/agent-bank-risk-function/)

## References

- [LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings (Maier et al., 2025)](https://arxiv.org/abs/2510.08338)
- [semantic-similarity-rating: SSR implementation (PyMC Labs, GitHub)](https://github.com/pymc-labs/semantic-similarity-rating)
- [MiroFish (GitHub)](https://github.com/666ghj/MiroFish)
- [OASIS: Open Agent Social Interaction Simulations with One Million Agents (Yang et al., 2024)](https://arxiv.org/abs/2411.11581)
- [TwinMarket: A Scalable Behavioral and Social Simulation for Financial Markets (Yang et al., 2025)](https://arxiv.org/abs/2502.01506)
- [Can Large Language Models Trade? Testing Financial Theories with LLM Agents in Market Simulations (Lopez-Lira, 2025)](https://arxiv.org/abs/2504.10789)
- [Surveying Generative AI's Economic Expectations (Bybee, 2023)](https://arxiv.org/abs/2305.02823)
- [Individual Debtor Protection Act, full text in Korean (National Law Information Center)](https://www.law.go.kr/%EB%B2%95%EB%A0%B9/%EA%B0%9C%EC%9D%B8%EA%B8%88%EC%9C%B5%EC%B1%84%EA%B6%8C%EC%9D%98%EA%B4%80%EB%A6%AC%EB%B0%8F%EA%B0%9C%EC%9D%B8%EA%B8%88%EC%9C%B5%EC%B1%84%EB%AC%B4%EC%9E%90%EC%9D%98%EB%B3%B4%ED%98%B8%EC%97%90%EA%B4%80%ED%95%9C%EB%B2%95%EB%A5%A0)

_This post is based on papers, repositories and legislation publicly available as of 22 November 2026. The reply and similarity values in Figure 1 are made up to illustrate the method. The applications to finance in sections 4 to 7 are my own proposals, not results the paper tested._
