---
title: "2027년 핀테크 트렌드 예측: 에이전트 결제와 보안"
description: "에이전트가 잘못 산 물건을 고객이 사기로 신고하면 FDS는 무엇을 배우게 될까. 합성 데이터로 돌려 보니 에이전트를 알아보는 것만으로는 부족했고, 실수와 사기의 라벨까지 나눠야 정상 결제가 덜 막혔다. 2027년 에이전트 결제와 보안 예측."
pubDatetime: 2026-12-25T06:30:00Z
tags:
  - agentic-commerce
  - payments
  - ai-agent
  - fds
---

IBM이 유튜브에 올린 2027년 AI 트렌드 영상을 봤는데 거의 다 에이전트 얘기였다. 핀테크에서는 결제가 제일 많이 바뀔 것 같다.

아직 규모는 작다. 비자는 작년 12월에 [2026년 연말이면 수백만 명이 AI 에이전트로 물건을 살 것](https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-partners-complete-secure-agentic-transactions.html)이라고 했는데, 사기 탐지 회사 포터의 11월 데이터를 보면 에이전트 주문은 [만 건 중 한 건 정도](https://www.forter.com/blog/agentic-transaction-data/)다. 그것도 하루 주문 수가 상반기의 25배로 늘어난 결과다. 내년에도 대부분은 직접 결제할 거고, 나는 이 얼마 안 되는 거래가 FDS에서 먼저 문제가 될 거라고 본다.

## 1. 전용 계좌로 막을 수 있는 것

로빈후드는 12월 17일에 [Muse, ChatGPT, Grok Bot에서 바로 투자 주문을 낼 수 있게 했다](https://robinhood.com/newsroom/robinhood-muse-chatgpt-grokbot/). 에이전트는 전용 계좌에 넣어 둔 돈만 쓸 수 있고, 이 계좌를 만든 고객이 벌써 25만 명이 넘는다. 신용카드도 에이전트용 가상카드를 따로 만들고 [건마다 승인하거나 월 한도를 정하게](https://robinhood.com/us/en/support/articles/agentic-credit-card/) 했다. 국내는 [내년에 규제 샌드박스로 시작하는데](https://www.fnnews.com/news/202612011440245388), 1단계가 본인 계좌끼리 이체하거나 결제일을 바꾸는 일이라 더 조심스럽다.

내년에 나올 서비스도 대부분 이렇게 돈을 떼어 놓고 맡기는 방식일 것 같다. 그런데 한도를 10만 원으로 걸어 놔도 에이전트가 엉뚱한 물건을 8만 원어치 사는 건 못 막는다. FDS에서는 이런 거래가 골치 아프다.

## 2. 에이전트의 실수가 사기로 접수되면

에이전트가 잘못 산 거래는 고객이 원한 건 아니지만 도용도 아니다. 그런데 고객이 카드사에 전화해서 "내가 산 거 아니에요"라고 하면 사기로 접수될 수 있고, FDS는 그 기록을 정답으로 삼아 학습한다.

얼마나 영향이 있을지 합성 데이터로 돌려 봤다. 사기율은 [유럽 카드 사기](https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf)와 같은 0.015%로 놓고, 에이전트 결제가 전체의 1%, 그중 1%가 잘못 산 주문이고 그 절반이 사기로 신고된다고 가정했다. 이 정도만 돼도 사기 라벨 네 건 중 한 건은 에이전트의 실수다.

모델 네 개를 만들어서 똑같이 점수 상위 0.1% 거래를 막게 했다.

| 에이전트 결제인지 아나 | 실수를 사기 라벨에서 뺐나 | 정상 에이전트 결제 1만 건 중 막힌 건수 | 잡은 사기 |
|---|---|---|---|
| 모른다 | 안 뺐다 | 320건 | 51% |
| 모른다 | 뺐다 | 215건 | 51% |
| 안다 | 안 뺐다 | 165건 | 54% |
| 안다 | 뺐다 | 16건 | 56% |

라벨만 고치면 3분의 1, 에이전트인지 알려 주기만 하면 절반 정도 줄어든다. 둘 다 하면 20분의 1이 된다. 라벨만 고친 모델에는 낯선 기기와 IP로 접속하는 에이전트가 여전히 도용처럼 보이고, 에이전트인지만 아는 모델은 사기 라벨에 섞인 실수 때문에 에이전트 결제 전체를 의심하게 되는 것 같다.

포터는 아직 많은 카드사가 에이전트 거래인지 구분하지 못한다고 했다. 비자가 [가맹점이 에이전트를 확인하는 규격](https://developer.visa.com/docs/trusted-agent-protocol)은 이미 내놨으니, 이 정보가 카드사까지 넘어오면 나아질 것 같다. 그런데 '에이전트가 잘못 삼'을 따로 분류하는 분쟁 코드는 비자와 마스터카드의 공개 규정에서 찾지 못했다. 이대로면 에이전트를 알아보게 되더라도 표의 셋째 줄쯤에서 멈춘다.

FDS 성능을 전체 거래 기준으로만 보면 이 차이를 놓치기 쉽다. 셋째 줄과 넷째 줄은 잡은 사기가 54%와 56%로 비슷하다. 막는 건수를 고정해 두면 에이전트 결제가 더 막힌 만큼 사람 결제가 덜 막혀서 전체 오탐률도 비슷하게 나온다. 에이전트 결제만 따로 떼어서 오탐률을 재 봐야 한다.

에이전트가 100번에 한 번이나 잘못 산다는 가정이 과할 수도 있다. 실수율을 0.2%로 낮추면 셋째 줄과 넷째 줄의 차이가 10배에서 3배로 줄고, 0.05%면 1.5배가 된다. 실제로 얼마나 잘못 사는지는 공개된 숫자를 찾지 못했다. 포터가 인용한 비자 연구에서는 AI 모델 22개의 쇼핑 과제 성공률이 평균 57%였는데, 실패했다고 다 잘못 산 건 아니라서 그대로 쓸 수는 없다.

## 3. 송금보다 먼저 볼 권한 변경

5월에 Grok과 연결된 코인 지갑에서 [15만~20만 달러어치 토큰이 빠져나갔다](https://oecd.ai/en/incidents/2026-05-04-4a73). 프롬프트 인젝션 사고로 소개됐는데, 공격자가 [지갑에 NFT를 보내 제한돼 있던 송금 기능부터 열고](https://www.livebitcoinnews.com/a-free-nft-a-vanishing-post-and-174k-gone-from-groks-wallet/) 나서 송금을 지시했다는 분석이 있다.

사람 계정을 노리는 사기도 순서가 비슷하다. Stripe 문서를 보면 계정을 탈취한 공격자는 보통 [카드 주인의 전화번호부터 바꾼다](https://docs.stripe.com/issuing/controls/contact-info-change-alerts). 그래야 인증 문자가 자기한테 온다. 에이전트라면 한도를 올리거나, 새 도구를 연결하거나, 건별 승인을 끄는 일이 여기에 해당한다.

내가 FDS 피처를 하나만 추가할 수 있다면 권한이 마지막으로 커진 뒤 이번 결제까지 걸린 시간을 넣겠다. 결제 내용이 멀쩡해 보여도 5분 전에 한도가 열 배로 올랐다면 한 번 물어볼 이유가 된다. 그러려면 한도를 언제 얼마나 올렸는지도 결제 시점에 FDS가 조회할 수 있어야 한다.

## 4. 금융결제원 허브에서 궁금한 것

금융결제원은 은행 8곳, 카드사 6곳, 네이버파이낸셜, 카카오페이와 [에이전트 결제 프로토콜을 검증하고 있다](https://zdnet.co.kr/view/?no=20261203083136). 고객이 에이전트에게 준 위임장을 허브에 등록해 두고, 주문이 들어오면 위임장과 맞는지 대조하는 구조다.

내가 궁금한 건 카드사가 이 대조 결과를 어디까지 받느냐다. 비자도 고객이 뭘 시켰는지 보관하는데, [분쟁을 처리할 때만 꺼내 볼 수 있고](https://developer.visa.com/docs/visa-intelligent-commerce/concepts) 다른 거래 처리에는 쓰지 못하게 해 놨다. 개인정보를 생각하면 이해는 되지만 FDS로는 결제를 막아야 하는 순간에 볼 수가 없다. 금융결제원 허브는 결제 전에 대조하니까 여기서는 더 할 수 있는 게 있다.

통과 여부만 받으면 어긋난 주문을 막는 데서 끝난다. 어느 조건과 어긋났는지까지 받으면 분쟁을 접수할 때 실수인지 따져 볼 근거가 생기고, 권한이 언제 어떻게 바뀌었는지까지 받으면 3절의 피처도 만들 수 있다. 물론 위임장에 "러닝화 하나"라고만 적혀 있으면 엉뚱한 사이즈를 사도 통과할 테니 이걸로 다 해결되지는 않는다. 그래도 프로토콜을 만드는 지금 FDS에서 쓸 항목을 같이 정했으면 좋겠다.

## 5. 내년 말에 확인할 것

1. 포터가 공개하는 에이전트 주문 비중은 내년 말에도 1%를 넘지 못한다.
2. 국내에서 에이전트가 남의 계좌로 이체하는 2단계는 내년 안에 일반 고객에게 열리지 않는다.
3. 비자와 마스터카드 모두 내년 안에는 에이전트의 주문 실수를 따로 분류하는 분쟁 사유 코드를 만들지 않는다.

3번은 틀렸으면 좋겠다.

---

**함께 보면 좋은 글:**

- [단일 사용 카드가 두 번 결제되는 이유: AI 에이전트의 권한을 가상카드로 표현할 때 생기는 빈틈](/posts/agent-virtual-card-controls/)
- [[FDS] 사기 거래 0.015%를 찾는 방법: 거래 시퀀스 모델, 이상 탐지, 그래프](/posts/fds-foundation-models-anomaly/)
- [[잡담] 올해 투자한 주식은 보안이 제일 좋았다](/posts/security-and-fds-2026/)

## 참고 자료

- [Visa and Partners Complete Secure AI Transactions (Visa, 2025-12-18)](https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-partners-complete-secure-agentic-transactions.html)
- [Agentic Transaction Data: What AI Agent Purchases Reveal (Forter, 2026-11-18)](https://www.forter.com/blog/agentic-transaction-data/)
- [Robinhood Brings Agentic Trading Directly to Muse, ChatGPT, and Grok Bot (Robinhood, 2026-12-17)](https://robinhood.com/newsroom/robinhood-muse-chatgpt-grokbot/)
- [Agentic credit card (Robinhood Support)](https://robinhood.com/us/en/support/articles/agentic-credit-card/)
- [AI 에이전트로 결제·이체 가능해진다 (파이낸셜뉴스, 2026-12-01)](https://www.fnnews.com/news/202612011440245388)
- [2025 Report on Payment Fraud (EBA·ECB, 2025-12)](https://www.ecb.europa.eu/press/intro/publications/pdf/ecb.ebaecb202512.en.pdf)
- [AI Prompt Injection Exploit Drains Grok-Linked Crypto Wallet (OECD.AI)](https://oecd.ai/en/incidents/2026-05-04-4a73)
- [A Free NFT, a Vanishing Post, and $174K Gone From Grok's Wallet (Live Bitcoin News)](https://www.livebitcoinnews.com/a-free-nft-a-vanishing-post-and-174k-gone-from-groks-wallet/)
- [Trusted Agent Protocol (Visa Developer)](https://developer.visa.com/docs/trusted-agent-protocol)
- [Visa Intelligent Commerce: Concepts (Visa Developer)](https://developer.visa.com/docs/visa-intelligent-commerce/concepts)
- [Contact information change alerts (Stripe Docs)](https://docs.stripe.com/issuing/controls/contact-info-change-alerts)
- ['K-에이전트 결제' 만든다 (ZDNet Korea, 2026-12-03)](https://zdnet.co.kr/view/?no=20261203083136)

_본 글은 2026년 12월 25일 기준으로 작성했다. 2절의 표는 학습용과 평가용 합성 거래를 150만 건씩 만들어 10번 반복한 평균이고, 실수율을 낮춘 실험은 5번씩 반복했다. 에이전트 비중, 실수율, 신고율은 모두 가정이다. 에이전트 결제가 새 기기와 낯선 IP로 보일 확률은 각각 90%로 놓았고, 50%로 낮춰도 둘 다 해야 크게 줄어드는 건 같았다. 포터는 사기 탐지 솔루션을 파는 회사이고 자사 고객 데이터만 집계했다. Grok 지갑 사건은 보도마다 피해액이 다르고, 대부분 돌려받았다는 보도도 있다._
