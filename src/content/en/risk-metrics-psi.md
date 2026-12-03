---
title: "What PSI Sees and What It Misses: Reading the Population Stability Index"
description: "PSI measures how far the share of applicants in each score band has moved since development. In simulated data, a month with a different applicant mix had a PSI of 0.35 while predicted and actual bad rates still matched, and a month in which applicants with the same profile became riskier had a PSI of 0.001 while the actual bad rate came in at 1.47 times the prediction. The post also looks at how the 0.1 and 0.25 thresholds relate to sample size."
pubDatetime: 2026-12-02T16:30:00Z
koSlug: risk-metrics-psi
tags:
  - financial-ai
  - credit
  - machine-learning
---

Open the monthly monitoring report for a credit scoring model and PSI (Population Stability Index) is usually near the top. Many teams colour it green below 0.1, amber from 0.1 up to 0.25 and red at 0.25 or above, and a red reading tends to start a conversation about redeveloping the model.

Yet there are months when PSI is red and the model is fine, and months when PSI has been green for a while and the actual bad rate comes in well above the prediction. The numbers below reproduce these situations with simulated data. The development sample has 100,000 applicants (6.1% bad) and two variables: a standardised debt burden and a standardised signal built from recent credit enquiries and delinquencies. The model uses the same logistic formula that generated the data, so its probabilities are exactly right under development conditions. I then drew "this month" samples of 20,000 applicants under different conditions and, to keep the experiment simple, assumed the outcome of every applicant could be observed.

## 1. PSI: band-by-band differences, measured in both directions

Split the development scores into 10 bands. Cutting at the development deciles is the usual choice, so each band holds 10% of applicants. Put this month's applicants through the same cut-offs and the shares drift a little, to 9.8% or 10.4% say. Call the development share of band $i$ $E_i$ and this month's share $A_i$, and PSI is

$$
\text{PSI} = \sum_{i=1}^{10} (A_i - E_i)\,\ln\frac{A_i}{E_i}
$$

The difference and the log ratio always have the same sign, so every term is zero or positive, and the total is zero only when every band share is unchanged. Expanding the formula gives the KL (Kullback-Leibler) divergence from $A$ to $E$ plus the KL divergence from $E$ to $A$. As long as the band edges stay the same, it doesn't matter which distribution you treat as the baseline. Redrawing the edges from this month's sample would change the value, so the edges stay fixed at their development values. If one side's share in a band is zero, that band's term goes to infinity, which is why implementations usually put a small floor such as 0.0001 under each share; the calculations here do the same.

The only inputs to the formula are the shares of applicants in each score band. Whether anyone actually went delinquent never enters it. The question PSI answers is "are the score bands filling up in roughly the same proportions as at development?", which is a different question from "is the model still predicting defaults well this month?" Monitoring reports still often read PSI as if it were a performance measure. The three conditions below use simulated data to build cases where the two answers split.

## 2. When the applicant mix changes

The first condition changes only who applies. Suppose a new partner channel brings in many applicants with low debt burden. I moved the mean of the debt burden variable 0.6 standard deviations towards lower risk and the mean of the enquiry and delinquency signal 0.2 standard deviations the same way, and left the relationship between the variables and default as it was at development.

This month's PSI came out at 0.35, red by the usual thresholds and in the "consider redevelopment" zone. The safest band grew from 10% of applicants to 25%, and the riskiest band shrank to 2.9%, so the distribution really did move a lot.

In this sample, though, the model's average predicted bad rate was 3.44% and the actual bad rate was 3.46%. By band, the riskiest band showed a gap of 2.3 percentage points (20.4% predicted against 22.7% actual). Only 576 applicants were left in it, 131 of whom defaulted, so the gap is about 1.4 standard errors and sampling noise explains it comfortably. The people applying changed while the chance of default for someone with a given profile did not, so the model's probabilities remain right.

The first thing to do this month is not to redevelop the model but to check how the approval rate, and the expected bad rate among approved customers, move when the existing cut-off is applied to the new mix. With the mix tilted towards lower risk, approvals should go up and the expected bad rate down, and that is the reason to revisit limit or pricing policy. Rebuilding the model on this month's sample because of PSI alone risks a cycle in which the model is rebuilt every time the channel mix shifts.

## 3. When default risk rises for the same profile

The second condition draws new applicants from the same variable distributions as at development and raises only the chance of default for any given set of variable values. It imitates a downturn in which more people with the same debt burden fail to repay: I raised the intercept of the logistic formula by 0.45, which multiplies each applicant's odds of default by about 1.6.

This month's PSI is 0.001. The applicants come from the same distribution, so the band shares move only by sampling noise, between 9.6% and 10.5%, and the monitoring report shows green. The model predicted a bad rate of 6.1% and the actual rate was 9.0%, 1.47 times the prediction, with actual above predicted in all 10 bands. In the riskiest band alone, the prediction was 21.8% and the outcome 29.8%.

In statistical terms, section 2 is a change in the input distribution $P(X)$ (covariate shift) and section 3 is a change in the probability of the outcome given the same inputs, $P(Y \mid X)$ (concept drift). A score PSI reacts to changes in $P(X)$ only when they show up in the band shares, and by construction it does not react when only the default probability for the same inputs changes. For a risk team the second case hurts more, and there is also a case where the input distribution does change but the band shares stay the same.

## 4. When changes in two variables cancel out

In the third condition, applicants' debt burden genuinely rose by 0.35 standard deviations. Over the same period, a change in how the enquiry and delinquency signal is compiled caused it to be recorded 0.525 standard deviations lower than its true value for every applicant. I matched the two shifts on purpose: the 0.315 that higher debt burden adds to the log-odds (0.9 × 0.35) is exactly removed by the 0.315 that the recording bias takes away (0.6 × 0.525). It is an extreme set-up built to isolate the effect, but variables moving in opposite directions and cancelling much of each other's effect on the score does happen in practice.

PSI here was 0.0003, while the predicted bad rate was 6.2% and the actual 8.0%, 1.30 times the prediction. Applying the same PSI formula to each variable separately gives a different picture; this is usually called CSI (Characteristic Stability Index). Debt burden had a CSI of 0.12 (amber) and the enquiry and delinquency signal 0.26 (red). Some implementations use the name CSI for something else, multiplying the change in band shares by the scorecard points for each band, so it's worth agreeing within the team which definition is in use.

The anomaly in this condition already shows up in CSI computed from the month's application data, with no need to wait for repayment outcomes. What the outcomes confirm later is whether it actually led the model to understate the bad rate. Plenty of teams compute CSI by variable, but when the report leads with a single PSI summary, the CSI table often gets opened only when PSI is red. A team that checks CSI only after a red PSI would have missed this shift.

## 5. Sample size and the 0.1 and 0.25 thresholds

The 0.1 and 0.25 thresholds are widely used in credit scoring textbooks and in practice, but they don't come from a statistical test. Yurdakul and Naranjo cite Lewis (1994) as an example of this rule of thumb and point out that it is applied without regard to type I or type II error. They also show that even when two distributions are identical, the expected value and variance of PSI depend on the number of bands and on the sizes of both samples ([Journal of Risk Model Validation](https://www.risk.net/journal-of-risk-model-validation/7725371/statistical-properties-of-the-population-stability-index)).

With $M$ applicants in the development sample, $N$ this month and $B$ bands, and nothing actually changed, the average PSI is roughly $(B-1)(1/N + 1/M)$. It is a large-sample approximation that assumes the two samples are independent and every band holds enough people. In this experiment I kept the development sample and band edges fixed and redrew an unchanged monthly sample 4,000 times at each size. At 20,000 a month the approximation gives 0.00054 and the simulated average was 0.00057, so it held up well.

| This month's sample size (10 bands) | 20,000 | 3,000 | 300 | 150 |
|---|---|---|---|---|
| Average PSI with no change | 0.0006 | 0.003 | 0.03 | 0.06 |
| Share of draws above 0.1 with no change (out of 4,000) | 0% | 0% | 0.1% | 11.2% |

Across all applicants, sampling noise is negligible. Monitoring is usually split by channel, product or region, though, and a segment often receives only a few hundred applicants a month. For a channel with 150 applicants a month, amber will show roughly one month in ten with nothing going on. With 20 bands it gets worse: a 300-applicant segment crosses 0.1 with no change 7.8% of the time.

Large samples have the opposite problem. Sampling noise is close to zero, so a true PSI of around 0.05 that persists for several months means something has really moved, yet it sits below the fixed 0.1 line and stays green. A better approach is to decide first what false-alarm rate you can accept, and then set the threshold for each segment size at the matching quantile of the PSI distribution under no change. In this experiment, for 150 applicants and 10 bands, a 5% false-alarm rate puts the threshold at 0.119. How often that threshold catches a change you can't afford to miss is a separate simulation.

## 6. Monitoring before and after outcomes arrive

Once application data has accumulated, PSI can be computed without waiting for repayment outcomes. Delinquency takes months to build up, and in the meantime the input distribution, the approval rate and the predicted bad rate are about all you can look at, so there is no reason to drop PSI. The three conditions above show, though, that PSI alone isn't enough to make a call.

Before outcomes arrive, compute CSI by variable on the same day as PSI. As in section 4, CSI can move while the score band shares stay quiet. When PSI raises an alert, look at the applicant mix before the model, and if a channel or marketing change explains it, start as in section 2 by checking how the approval rate and expected bad rate move under the existing cut-off.

Once outcomes arrive, compare predicted and actual bad rates by score band to check whether the probabilities are right (calibration). The experiment here assumed every applicant's outcome was known, but in reality the outcomes of rejected applicants can't be observed. So even if PSI is computed on all applicants, compare predicted and actual by score band using loans booked in the same month that have completed the same observation window. Even then, the result applies only to customers approved under the policy of the time, and if manual review or approval overrides change, the mix of customers inside a score band changes too. If the observation window is long, look first at outcomes that arrive early, such as first payment default (FPD) or 30 days past due, and check their relationship with final default separately on historical data.

## 7. My view

The reason I see the case in section 3 as the most dangerous is the time lag. This month's applicants' scores are visible today, but whether they default is known only months later. In a period when the applicant mix holds steady and only the ability to repay deteriorates, PSI stays green for those months and the model keeps approving on the old default probabilities. By the time the outcomes come in, several months of loans have already gone out on the same basis.

So I think it matters not to read a green PSI as "the model is fine". A green reading only means that PSI, computed from this month's score band shares, was below 0.1; whether the model is right is known only once outcomes accumulate. Narrowing that gap means watching the trend in early delinquency measures, or having someone make a separate call to tighten the cut-off when macro indicators turn.

---

**Related posts:**

- [Same AUC, Higher KS: KS and AUC Come From the Same Curve](/en/risk-metrics-ks-auc/)
- [Why a Rule With Lift 2.4 on Its Own Fades Inside a Strategy: Four Ways to Measure Lift](/en/risk-metrics-lift/)

## References

- [Yurdakul, B., & Naranjo, J. (2020). Statistical properties of the population stability index. Journal of Risk Model Validation, 14(4).](https://www.risk.net/journal-of-risk-model-validation/7725371/statistical-properties-of-the-population-stability-index)
- [Yurdakul, B. (2018). Statistical Properties of Population Stability Index. PhD dissertation, Western Michigan University.](https://scholarworks.wmich.edu/dissertations/3208/)
- [A critical review of existing and new population stability testing procedures in credit risk scoring (arXiv)](https://arxiv.org/abs/2303.01227)

_The numbers in sections 2 to 4 come from simulated data I built for illustration (a development sample of 100,000, monthly samples of 20,000, a two-variable logistic model whose coefficients match the data-generating formula), and the table in section 5 from 4,000 draws at each monthly sample size against the same development sample. The background on the 0.1 and 0.25 thresholds and their statistical properties is based on papers published as of 3 December 2026._
