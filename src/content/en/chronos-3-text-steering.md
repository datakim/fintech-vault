---
title: "Sales Forecasting (3) Chronos-3 Reads the Notes"
description: "Amazon released Chronos-3 on 4 December. Give it a note such as 'next Monday is Easter Monday' along with the time series, and the forecast changes. For seller lending, the first thing I'd want to know is who verified the promotion date in the note."
pubDatetime: 2026-12-07T10:20:00Z
koSlug: chronos-3-text-steering
tags:
  - financial-ai
  - fintech
  - machine-learning
  - time-series
---

22 April 2019 was Easter Monday in Austria. Feed Chronos-3 only the hourly electricity load from the days before, and it forecasts demand much like any other Monday. Add a note saying that the coming Monday is Easter Monday and how far load fell on the last two Easter Mondays, and it forecasts lower demand for that Monday, cutting the forecast error by 53% in the example Amazon published ([Amazon Science](https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language)).

Amazon announced Chronos-3 on 4 December. [Part 1 of this series](/en/sales-forecasting-1/) followed the line from the original Chronos to Chronos-2, and this version takes natural-language notes as input as well as numbers. My work involves setting credit limits from seller revenue, so what I most wanted to know was how the forecast changes when you feed it something like a promotion date a seller has written down.

## 1. What changed from Chronos-2

The forecasting model comes in five sizes, from 25 million parameters (Tiny) to 1.5 billion (Large), with weights released under the Apache 2.0 licence. According to the model card, it accepts up to 32,768 steps of history and outputs 103 quantiles from 0.001 to 0.999, against 8,192 steps and 21 quantiles for Chronos-2 ([Hugging Face](https://huggingface.co/amazon/chronos-3-base)). Like Chronos-2, it handles univariate, multivariate and covariate-informed forecasting.

On accuracy, Amazon reports that Large ranked first among the models it compared on all three of fev-bench, GIFT-Eval and TIME. Base was more accurate than Chronos-2 on 90% of the tasks across those benchmarks, and even the smallest model, Tiny, beat Chronos-2. The comparison uses a quantile-loss skill score relative to a seasonal naive forecast.

The new features are forecast steering, which adjusts a forecast from a natural-language note, and an aggregation layer that forecasts the total, maximum or minimum over a span of steps. In seller revenue forecasting, both cover gaps that people have so far filled by hand.

## 2. How a note reaches the model

The note does not go into the model as written. An LLM first reads it and rewrites it into a fixed set of sentence templates, which Amazon calls a "restricted vocabulary". The templates defined in the public code describe kinds of change in a time series, such as a spike, a level shift, a trend, seasonality or a change in volatility, and the translator calls whichever LLM on Amazon Bedrock the user specifies; in its evaluation Amazon used Claude Opus 5.5 and Haiku 5.5 ([GitHub](https://github.com/amazon-science/chronos-forecasting)).

According to the published translation prompt, if a note names a holiday but leaves out its date or the direction of its effect, the LLM may fill the gap from its own knowledge. It is told not to when the region, the date or the usual effect is unclear, and it has to mark whether the information came from the note or from its own knowledge. The prompt also says that when no template fits, the right output is no statement at all. What the model receives, then, is text the LLM has already interpreted and added to.

A frozen text encoder (Qwen3-Embedding-0.6B, with 600 million parameters) turns the translated statements into vectors, and a small projection layer turns those into prefix tokens placed in front of the time-series tokens. Binary event markers flag the steps each statement refers to. The 25 million to 1.5 billion parameters quoted above do not include this encoder.

The model as a whole was trained on real and synthetic time series, but there is no large public dataset pairing time series with text. So Amazon built synthetic-data generators that deliberately inject spikes or level shifts into series, and described each injected event with the sentence templates to create the text side of each pair. Because the statements describe events the generator itself put there, the text is never wrong and can be produced in any quantity. When a real note is translated, it uses the same templates that described those synthetic events.

## 3. Published accuracy and cost

Besides Easter Monday, Amazon showed two more cases. One is a simulated soft opening of a new supermarket, built on public retail data: from a month of soft-opening records, the model forecasts daily checkouts after full trading begins. A note giving the Saturday start of full trading and the expected sales pattern afterwards cut the error by 79%. The other is a simulated traffic handover built on public cloud workload traces, where a deployment note saying traffic would move to a new model within 24 hours cut the error in forecasting CPU demand for the old and new deployments by 92%. Each is a single illustrated example and the last two are simulations, so the error reductions don't generalise as they stand.

On a benchmark called fev-text, adding text to the same Chronos-3 reduced forecast error by about 30% on average compared with running it without text. The Chronos team built fev-text alongside this release; the public repository lists 126 tasks and 895 items in seven families, including planned events, operations and capacity changes, and cold starts with short histories ([fev](https://github.com/autogluon/fev/tree/main/benchmarks/fev_text)). One family consists of tasks where the right answer is to ignore irrelevant text, but the announcement does not report results for it separately.

Amazon also compared this with handing the forecast to an LLM. With Opus 5.5 translating the note and Chronos-3 Base forecasting, the skill score was 59.1. Opus 5.5 revising a Chronos-3 forecast scored 62.1, and Opus 5.5 forecasting directly scored 61.7.

The approaches where the LLM works on the forecast itself score 2 to 3 points higher, but the translation approach was about 12 times as fast as either (under 10 seconds per forecast against about 100). Timing was measured on 515 forecasts drawn from 44 tasks, including LLM calls and retries. At Bedrock on-demand pricing as of December 2026, 1,000 forecasts cost about \$27 with the translation approach and about \$1,120 with Opus 5.5 revising. With Haiku 5.5 in the same comparison, the translation approach was 32 to 33 times as fast as Haiku revising or forecasting directly, and also more accurate. The LLM baselines that forecast directly or revised the forecast ran at low reasoning effort.

On accuracy alone, having Opus 5.5 revise the forecast is slightly better, but the translation approach wins once the number of forecasts grows. If you are re-forecasting revenue for hundreds of thousands of sellers every day, 100 seconds and more than a dollar per forecast is hard to absorb.

## 4. Forecasting a 30-day total

[Part 2](/en/sales-forecasting-2/) covered why adding up 30 days of daily quantiles does not give you the quantiles of the 30-day total. Credit limits are usually set on 30- or 90-day totals, and rebuilding the distribution of a total from daily outputs alone means assuming how the days depend on each other. Part 2 also covered the alternative of aggregating the input to weekly or monthly series in the first place.

The aggregation layer in Chronos-3 forecasts the total, maximum or minimum over a chosen span directly, along with its uncertainty. Take a product that sells exactly one unit a week on a random day: the daily median is zero every day, so the medians add up to zero, while the median of the weekly total is one. That is a pattern you see often with small sellers whose sales are sparse. Amazon reports that on fev-bench this reduced error by up to 30% compared with simply combining the per-step forecasts.

In the public release (v3.0.0), though, text and aggregation can't be used together. Asking for both raises the error "aggregation is not supported with text". If you feed in daily revenue as it is, the aggregation layer can't give you 30-day total quantiles that reflect an operational note, so you need a daily forecast with the note and a separate aggregated forecast without it.

Before using the aggregated forecast to set limits, backtest whether its quantiles hold on your own data. If the 10% quantile (P10) of the 30-day total is the basis for the limit, check within each seller segment both the share of forecasts for which actual 30-day revenue fell below the forecast P10 and the share at or below it, and see whether 10% lies between the two once sampling error is allowed for. For a seller with a 20% chance of zero revenue over 30 days, the correct P10 is zero, so looking only at the share below zero gives 0% and makes a correct forecast look wrong.

## 5. Using it for revenue-based seller lending

Seller revenue also depends on information that hasn't shown up in the history yet: a live-stream sale booked for next week, a planned pause in shipping while a warehouse moves, a fee policy that changes next month. The fee change means different things depending on whether you forecast gross sales or the payout after fees. Today an analyst often adjusts the forecast by hand for this kind of information, or it doesn't get reflected at all. Chronos-3 turns that manual adjustment into model input.

To use it for lending, you first need to settle who writes a note and who verifies it. Amazon's training text describes events the generator injected, so it was always true, and while fev-text has tasks for ignoring irrelevant text, it does not test whether deliberately inflated text gets filtered out. If a seller can submit a note such as "big promotion confirmed for next month", the translator may turn it into a statement that raises the forecast. Putting a verified date and an invented one into the same sales history and comparing the two forecasts shows how far a single false date moves expected revenue.

When judging the source, separate who entered a record from who verified the event. A note from the operations team that simply repeats what the seller said is still self-reported. Information that looks bad for the seller isn't automatically safe either. If you are assessing a repayment holiday, a seller has a reason to exaggerate a shutdown, and information that would hurt a new limit may simply go unreported. A closing-down sale can even push short-term revenue up.

The model validation record changes too. To trace later why a limit moved, you need to store the original note, the statements the translator produced and the difference between the forecasts with and without the note. The translation results the public code returns don't say whether each piece of information came from the note or from the LLM's own knowledge, so separating the two means keeping the source markings from the raw translation response as well. LLM translation can produce different statements from the same note, so pin the version of the translation model and measure how much the forecast moves when the same note is fed in several times.

## 6. My view

Demand forecasting has long relied on judgmental adjustment, where planners take the numbers a statistical model produces and change them by hand for promotions or events, and the record of who changed what, why and by how much often ends up scattered across spreadsheets. Chronos-3 turns that adjustment into fixed sentence templates and puts it inside the model, and if the translated statements are stored, it may actually become easier than with hand-edited numbers to trace what changed a forecast. A note that says a seller is overhauling their whole product range, though, says little about how much revenue will move or in which direction, and translating it into templates is unlikely to produce a statement the forecast can use.

For a first use in seller lending, I think it is better to feed in only events a third party has verified, such as a platform's promotion schedule or shipping records from the logistics system, and to run what sellers report about themselves as a separate scenario until it is confirmed. The text gains Amazon reports were measured on fev-text, which the research team built, so they need measuring again on seller data. For the same seller, forecast date and horizon, run Chronos-3 once without notes and once with the notes that actually existed at that point, compare the pairs, and keep the existing LightGBM model alongside as a baseline. The public code switches off several options when text is present, including cross-learning between sellers and trend differencing, so the run without notes needs the same options off for the comparison to isolate the effect of the notes.

---

**Related posts:**

- [Sales Forecasting (1) From Tree Models to Chronos](/en/sales-forecasting-1/)
- [Sales Forecasting (2) Inside Time Attention and Group Attention](/en/sales-forecasting-2/)

## References

- [Introducing Chronos-3: Steering forecasts with natural language (Amazon Science, 2026)](https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language)
- [amazon/chronos-3-base model card (Hugging Face)](https://huggingface.co/amazon/chronos-3-base)
- [chronos-forecasting v3.0.0 (GitHub)](https://github.com/amazon-science/chronos-forecasting/releases/tag/v3.0.0)
- [fev-text benchmark (GitHub)](https://github.com/autogluon/fev/tree/main/benchmarks/fev_text)
- [Chronos-2: From Univariate to Universal Forecasting (Ansari et al., 2025)](https://arxiv.org/abs/2510.15821)

_Written on 7 December 2026 from Amazon Science's announcement, the Hugging Face model card and the public repository (v3.0.0). All accuracy, speed and cost figures are as reported by Amazon, and as of this date neither the model card nor the repository links to a Chronos-3 technical report. The parts about seller lending are my own view._
