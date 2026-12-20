---
title: "[잡담] 올해 투자한 주식은 보안이 제일 좋았다"
description: "올해 내 계좌에서는 엔비디아도 구글도 아니고 보안 관련 주식이 제일 많이 올랐다. 주식 얘기 조금, 그리고 보안이랑 FDS가 무슨 관계인지에 대한 잡담."
pubDatetime: 2026-12-20T13:48:00Z
tags:
  - fds
  - fraud-detection
  - financial-ai
  - machine-learning
---

올해 투자한 주식 중에 보안 관련 주식이 제일 수익률이 좋았다.

AI 쪽은 엔비디아가 많이 내려갔고, 구글은 오르긴 했는데 아주 많이 오른 건 아니다(연초부터 들고 있었으면 오히려 마이너스다). 피지컬 AI 쪽도 보안만큼은 아니었다. 순전히 내 계좌 얘기지만 시장도 비슷하긴 했다. 올해 들어 12월 18일까지 팔로알토가 165%, 크라우드스트라이크가 118% 올랐는데 엔비디아는 24% 빠졌다.

웃긴 건 2월만 해도 보안주가 AI 때문에 폭락했다는 거다. 앤트로픽이 코드 취약점을 찾아 주는 도구를 내놓으니까 [이제 보안 회사가 할 일이 없어지는 거 아니냐며 팔았고](https://www.bloomberg.com/news/articles/2026-02-20/cyber-stocks-slide-as-anthropic-unveils-claude-code-security), 크라우드스트라이크가 거래일 이틀 만에 17% 빠졌다. 그러다 [AI로 해킹하는 일이 늘어나니까](https://io-fund.com/ai-stocks/ai-trends-2026-cybersecurity-stocks-rally) 이번에는 보안이 더 필요하다면서 다시 올랐다. 이유는 똑같이 AI인데 반년 만에 해석이 뒤집힌 걸 보면 주가는 참 모르겠다.

## 보안이랑 FDS

핀테크에서 일하다 보니 보안이 뜬다고 하면 FDS(이상거래탐지시스템) 생각이 먼저 난다. 아주 거칠게 말하면 보안은 남의 계정에 못 들어가게 막는 일이고, FDS는 이미 들어간 사람이 돈을 빼 가려고 할 때 잡는 일이다. 실제로는 이렇게 깔끔하게 안 나뉜다. FDS도 로그인 기록이나 기기, IP를 다 보니까 쓰는 데이터가 꽤 겹친다.

며칠 전 SC제일은행 사고가 딱 그 중간에 있는 일 같다. 인터넷뱅킹 부가서비스가 뚫려서 고객 236명의 이용자번호랑 계좌번호가 나갔고, [이체 시도까지 있었는데 다행히 다 실패했다고 한다](https://www.ddaily.co.kr/page/view/2026121713391443628). 은행은 서비스를 내리고 IP를 막은 다음, [유출된 고객의 계좌를 FDS에 등록해서](https://www.etnews.com/20261217000392) 지켜보는 중이다. 모바일로 이체하려면 안면인증도 해야 한다. 해킹은 보안팀이 막았어도 새어 나간 계좌번호는 언제 쓰일지 모르니까, 그 뒤로는 FDS가 계속 신경을 써야 하는 거다.

인도에서는 진짜로 돈이 나갔다. 10월에 하이데라바드의 한 대부업체가 [87분 만에 4억 6천만 원 정도를 털렸는데](https://the420.in/hyderabad-nbfc-api-cyberattack-3-crore-fraud/), 183번에 나눠서 52개 계좌로 보냈다고 한다. 건당 250만 원꼴이라 매일 대출금을 보내는 회사에서 한 건씩 봤으면 별로 이상해 보이지 않았을 것 같다. 누가 시스템에 들어와 있다는 걸 알면 얘기가 달라지는데, 그걸 먼저 알 만한 쪽은 아무래도 보안팀이다.

## 유출 계좌를 피처로 쓸 때

여기서부터는 좀 직업병 같은 얘기다.

유출된 계좌인지 아닌지는 FDS 모델에 넣기 좋은 피처다. 그런데 학습 데이터를 만들 때 실수하기 쉽다. SC제일은행은 13일 저녁에 뚫렸고 14일에 그걸 알았다. 나중에 데이터를 뽑으면서 13일 저녁 거래부터 '유출 계좌'라고 표시해 버리면, 모델은 그날 은행에서 아무도 몰랐던 걸 알고 문제를 푸는 꼴이 된다. 테스트 점수는 잘 나오는데 실제로 돌리면 그만큼 안 나온다. 흔히 말하는 데이터 누수다.

그렇다고 보안팀이 안 시점부터 표시하면 되느냐 하면 그것도 좀 애매하다. 보안팀이 아침 9시에 알았어도 계좌 목록이 11시에 FDS로 넘어왔다면, 10시에 들어온 이체는 모르고 그냥 지나간 거니까. 그래서 목록이 FDS에 들어온 시각부터 표시해야 맞다.

쓰다 보니 모델을 잘 만드는 것보다 그 두 시간을 줄이는 게 먼저인 것 같기도 하다. 인도 회사는 87분 만에 털렸는데 목록 넘기는 데 두 시간이 걸리면 모델이 아무리 좋아도 소용이 없다.

## 내년

보안주가 내년에도 오를지는 모르겠다. 12월 초에 나온 기사를 보니 [PER이 팔로알토는 810배, 크라우드스트라이크는 2,263배](https://www.cnbc.com/2026/12/08/cybersecurity-stocks-post-quantum-upgrades.html)던데 좀 비싸 보이긴 한다. 2월처럼 뉴스 하나에 확 빠질 수도 있고.

그래도 AI 때문에 보안 일이 줄어들 것 같지는 않다. FDS 쪽 사람도 보안을 알아야 할 일이 점점 많아질 것 같은데, 올해 주식으로 덕을 봤으니 내년에는 공부도 좀 해 둬야겠다.

---

**함께 보면 좋은 글:**

- [[FDS] 사기 거래 0.015%를 찾는 방법: 거래 시퀀스 모델, 이상 탐지, 그래프](/posts/fds-foundation-models-anomaly/)
- [[FDS] Stripe는 어떻게 100ms 안에 결제 사기를 판단할까?](/posts/fds-stripe-radar/)

## 참고 자료

- [Cyber Stocks Slide as Anthropic Unveils 'Claude Code Security' (Bloomberg)](https://www.bloomberg.com/news/articles/2026-02-20/cyber-stocks-slide-as-anthropic-unveils-claude-code-security)
- [3 AI Trends Driving the 2026 Cybersecurity Stocks Rally (I/O Fund)](https://io-fund.com/ai-stocks/ai-trends-2026-cybersecurity-stocks-rally)
- [Where to invest in cybersecurity beyond CrowdStrike and Palo Alto Networks (CNBC)](https://www.cnbc.com/2026/12/08/cybersecurity-stocks-post-quantum-upgrades.html)
- [SC제일은행서도 고객 236명 정보 유출…이체 시도도 발생 (디지털데일리)](https://www.ddaily.co.kr/page/view/2026121713391443628)
- [우리은행·SC제일은행도 개인정보 유출 (전자신문)](https://www.etnews.com/20261217000392)
- [₹3.3 Crore Siphoned in 183 Transfers After API Breach at Hyderabad NBFC (The420)](https://the420.in/hyderabad-nbfc-api-cyberattack-3-crore-fraud/)

_본 글은 2026년 12월 20일 기준으로 작성했다. 주가는 야후 파이낸스의 12월 18일 종가를 작년 마지막 거래일과 비교한 값이고, 투자 권유는 아니다. 인도 사건은 회사가 경찰에 신고한 내용이며 두 사고 모두 조사가 진행 중이다._
