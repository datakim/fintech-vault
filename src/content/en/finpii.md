---
title: "finpii: open-source masking for personal data in financial documents"
description: "The same line of text needs different masking in the US, the UK and Singapore, and a credit score isn't always personal data. Some notes on finpii, a small open-source Python library I put together for this."
pubDatetime: 2026-12-29T18:48:00Z
koSlug: finpii
tags:
  - financial-ai
  - fintech
  - llm
  - developer-tools
---

Take one line with three ID numbers in it, all of them placeholders:

```text
Emily Carter, SSN 219-09-9999, NRIC S1234567D, NI number AB123456C
```

A US team would worry about the first number, a Singapore team about the second and a UK team about the third. If you work with financial data from a few countries, there's quite a lot to keep track of, and the laws keep changing.

I put together a Python library called [finpii](https://github.com/datakim/finpii) to make this a bit easier. You tell it which country the document is from:

```python
from finpii import scan

text = "Emily Carter, SSN 219-09-9999, NRIC S1234567D, NI number AB123456C"
scan(text, country="sg").redact()
# '[Name], SSN 219-09-9999, NRIC [NRIC/FIN], NI number AB123456C'
```

With `"us"` it masks the SSN instead, and with `"uk"` the National Insurance number. You can only pick one country at a time, so if the same file has customers from several countries, you'll have to run it a few times. Do set the country every time, because the default isn't one of these three.

## Numbers that depend on the sentence

ID numbers are the easier part, since they have a fixed format. Credit information doesn't. These were run with `country="us"`:

| Input | Output |
|---|---|
| Customer Emily Carter has a credit score of 742. | Customer [Name] has a credit score of [Credit score]. |
| Applicants need a credit score of 700 or above. | unchanged |
| Emily Carter's loan balance is $30,000. | [Name]'s loan balance is [Loan or debt]. |
| The maximum loan amount is $30,000. | unchanged |

In a database you'd just block the credit score column. Once people start pasting call notes into an LLM there's no column to block, and a keyword filter on "credit score" catches the product description along with the customer. finpii looks at the words around the number, and if it can't tell, it marks the item as suspected so someone can check.

It runs on rules by default, with no AI model, so the text stays on your machine. Sending a document to an outside API to find out whether it was safe to send would be a bit odd.

You can also mask PDF, Word, Excel and PowerPoint files and keep the original layout. For PDFs you'll need the `[files]` extra.

```bash
pip install "finpii[files]"
finpii application.pdf --country us -o application_masked.pdf
```

![A made-up loan application before and after masking, with the name, date of birth, phone number, SSN and FICO score blacked out](/finpii-masked-en.png)

_A made-up application, before and after._

## The levels are my own reading

Each item gets a level from 1 to 3, with 1 the most sensitive. None of the three countries has a scale like that in law, so I went through the statutes and guidance and assigned the levels myself. Have your legal or compliance team look at them before relying on them. You can override any of them with a small JSON file.

## Where it falls short

Sometimes a different way of saying the same thing is enough to fool it. In "Customer Oliver Bennett is two months in arrears", both the name and the arrears get masked, but if you write "has missed his last two mortgage payments", only the name does.

On public synthetic data, the default mode fully masked 94% of personal data in US documents, 78% in UK ones and 77% in Singapore ones. There's a thorough mode that gets the last two to about 94%, with more false alarms. OpenAI's Privacy Filter, which is an AI model, did better than my default mode on the UK and Singapore sets (88% and 90% on the first 1,000 documents of each). On US financial documents the default mode masked 77%, and about a third of what it flagged didn't match the answer key. Quite a few real names and email addresses are missing from the key, so some of those were actually right. I don't know how many. The full tables are in the [README](https://github.com/datakim/finpii#how-well-does-it-work).

It can't read scans or text inside images either. I'd still have a person look at anything before it leaves the company.

If you try it and it masks something silly or misses something obvious, please [open an issue](https://github.com/datakim/finpii/issues/new/choose), with made-up values in place of any real ones.

---

_Written on 30 December 2026 with finpii 0.7.2. Names and numbers in the examples are placeholders. The tool doesn't guarantee that it finds everything or that you comply with any law._
