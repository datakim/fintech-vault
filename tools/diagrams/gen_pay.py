#!/usr/bin/env python3
"""결제 이해하기 시리즈 그림 10장 (KO, EN).

  python3 gen_pay.py out_pay && ./fontenv/bin/python embed_fonts.py out_pay final_pay

로고 모양은 simple-icons 16.42.0(파일은 CC0, 상표는 각 회사 소유)에서 가져왔다.
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from style import R
from style_card import T, shape, icon, arrow, title, wrap, text_w, INK, SOFT, MUTED
from gen_xborder import ic, RED

HERE = os.path.dirname(os.path.abspath(__file__))
GREEN = "#4E8A45"
BLUE = "#3B6EA5"
COL = dict(me="white", shop="yellow", psp="peach", acq="green", net="purple", iss="blue")
LOGO = {"visa": "#1A1F71", "mastercard": "#EB001B", "stripe": "#635BFF", "applepay": "#000000", "googlepay": "#4285F4",
        "chase": "#117ACA", "kakaotalk": "#3C1E1E", "naver": "#03C75A", "samsungpay": "#1428A0", "paypal": "#002991"}


def logo(n, cx, cy, s):
    d = re.search(r'<path d="([^"]+)"', open(os.path.join(HERE, "logos_pay", n + ".svg")).read()).group(1)
    return f'<path transform="translate({cx - s / 2:.1f} {cy - s / 2:.1f}) scale({s / 24:.4f})" d="{d}" fill="{LOGO[n]}"/>'


def foot(W, H, lines):
    out = "".join(T(40, H - 22 - 24 * (len(lines) - 1 - i), s, 17, MUTED, anchor="start") for i, s in enumerate(lines))
    return out + T(W - 36, H - 22, "Fintech AI Lab", 18, SOFT, anchor="end", weight="bold")


def node(r, x, y, w, h, col, name, sub, k=None, lg=None, hot=False, ns=21, ss=17, dash=None):
    out = shape(r, x, y, w, h, col, RED if hot else INK, 3.2 if hot else 2, 12, dash)
    cx = x + w / 2
    if lg:
        out += logo(lg, cx, y + 30, 46 if lg in ("visa", "applepay", "googlepay", "samsungpay") else 30)
    elif k:
        out += ic(k, cx - 15, y + 15, 30)
    out += T(cx, y + 74, name, ns, RED if hot else INK, weight="bold")
    subs = [sub] if isinstance(sub, str) else sub
    for i, s in enumerate(subs):
        out += T(cx, y + 99 + 21 * i, s, ss, SOFT)
    return out


def badge(x, y, n, c=INK):
    return f'<circle cx="{x}" cy="{y}" r="14" fill="{c}"/>' + T(x, y + 6, str(n), 18, "#FFFDF8", weight="bold")


# ── 1편 (1) 승인 요청과 돈의 흐름
FLOW = dict(
    ko=dict(t="100달러짜리 운동화를 카드로 사면",
            n=[("나", "카드 주인", "user", None), ("쇼핑몰", "물건을 판다", "store", None), ("PG", "Stripe", None, "stripe"),
               ("매입사", "쇼핑몰 쪽 은행", "bank", None), ("카드망", "Visa", None, "visa"), ("발급사", "KB국민카드", "card", None)],
            s=[("승인", "결제 버튼을 누르고 몇 초"), ("매입", "승인 직후나 발송할 때"), ("정산", "그 뒤 며칠"), ("카드값", "다음 카드값 내는 날")],
            req="이 카드로 100달러 결제해도 되나요?", res="된다 (한도만 잡고 돈은 안 움직인다)", cap="승인받은 100달러를 청구한다 (모아서 보낸다)",
            m=["쇼핑몰에 입금", "수수료 빼고", "100달러에서 발급사 몫 빼고"], me="내가 KB국민카드에 낸다",
            f=["검은 선은 정보, 초록 선은 돈이다. 회사 조합은 설명을 위해 고른 예시다."]),
    en=dict(t="Buying $100 sneakers with a card",
            n=[("You", "cardholder", "user", None), ("Shop", "sells the shoes", "store", None), ("Processor", "Stripe", None, "stripe"),
               ("Acquirer", "the shop's bank", "bank", None), ("Network", "Visa", None, "visa"), ("Issuer", "Chase", None, "chase")],
            s=[("Authorisation", "seconds after you pay"), ("Capture", "right away, or on shipping"), ("Settlement", "over the next few days"), ("Your bill", "when it falls due")],
            req="Can this card pay $100?", res="Yes (limit held, no money moved yet)", cap="Claim the approved $100 (sent in batches)",
            m=["paid to the shop", "minus fees", "$100 minus the issuer's cut"], me="You pay Chase",
            f=["Black lines carry information, green lines carry money. The mix of companies is just an example."]),
)


def d_flow(L):
    r = R(41); b = []; W, H = 1240, 760
    b.append(title(W / 2, 58, L["t"], 40))
    w, g, x0, y = 158, 42, 41, 90
    X = [x0 + i * (w + g) for i in range(6)]; C = [x + w / 2 for x in X]
    lanes = [(232, 124), (366, 96), (472, 96), (578, 96)]
    for i, (ly, lh) in enumerate(lanes):
        b.append(f'<rect x="24" y="{ly}" width="{W - 48}" height="{lh}" rx="14" fill="{"#EFE8DA" if i < 2 else "#E6EEDD"}"/>')
    for c in C[1:]:
        b.append(f'<path d="M {c} 218 L {c} 674" stroke="#B9B0A2" stroke-width="1.4" stroke-dasharray="3 6"/>')
    for x, (n, s, k, lg), c in zip(X, L["n"], ("me", "shop", "psp", "acq", "net", "iss")):
        b.append(node(r, x, y, w, 124, COL[c], n, s, k, lg))
    b.append(arrow(r, X[0] + w + 4, y + 62, X[1] - 5, y + 62, sw=2.2, head=9))
    for i, ((ly, lh), (n, s)) in enumerate(zip(lanes, L["s"])):
        c = INK if i < 2 else GREEN
        b.append(badge(56, ly + lh / 2 - 12, i + 1, c)); b.append(T(78, ly + lh / 2 - 4, n, 23, c, anchor="start", weight="bold"))
        b.append(T(42, ly + lh / 2 + 24, s, 16.5, SOFT, anchor="start"))

    def lab(cx, yy, s, size, col, bg):
        tw = text_w(s, size) + 16
        return f'<rect x="{cx - tw / 2:.1f}" y="{yy - size:.1f}" width="{tw:.1f}" height="{size * 1.35:.1f}" fill="{bg}"/>' + T(cx, yy, s, size, col)
    A, G = "#EFE8DA", "#E6EEDD"; mid = (C[1] + C[5]) / 2
    for i in range(1, 5):
        b.append(arrow(r, C[i] + 7, 282, C[i + 1] - 7, 282, sw=2.2, head=9))
        b.append(arrow(r, C[i + 1] - 7, 306, C[i] + 7, 306, sw=2.0, head=8, dash="7 6", color=SOFT))
        b.append(arrow(r, C[i] + 7, 426, C[i + 1] - 7, 426, sw=2.2, head=9))
    b.append(lab(mid, 264, L["req"], 20, INK, A)); b.append(lab(mid, 336, L["res"], 20, SOFT, A)); b.append(lab(mid, 406, L["cap"], 20, INK, A))
    for a, z, s in ((5, 3, L["m"][2]), (3, 2, L["m"][1]), (2, 1, L["m"][0])):
        b.append(arrow(r, C[a] - 7, 532, C[z] + 7, 532, sw=3, head=11, color=GREEN))
        b.append(lab((C[a] + C[z]) / 2, 512, s, 18, INK, G))
    b.append(arrow(r, 268, 638, C[5] - 7, 638, sw=3, head=11, color=GREEN, dash="9 7")); b.append(lab(mid, 618, L["me"], 20, INK, G))
    b.append(foot(W, H, L["f"]))
    return wrap(W, H, "".join(b))


# ── 1편 (2) 100달러 수수료
FEES = dict(
    ko=dict(t="100달러를 나눠 갖는 회사들", shop="쇼핑몰", iss="발급사", rest="카드망, 매입사, Stripe",
            shopn="운동화를 판 돈", issn="인터체인지 2.04% + 0.10달러", restn="나머지를 셋이 나눈다",
            all="Stripe 수수료 3.20달러 (2.9% + 0.30달러)",
            f=["미국에서 발급한 Visa 리워드 신용카드(Traditional Rewards)로 미국 온라인 쇼핑몰에서 결제한 경우.", "Visa 미국 인터체인지 표(2026년 10월 24일 시행)와 Stripe 미국 요금표 기준. 위 막대는 실제 비율이고 아래는 3.20달러만 확대했다."]),
    en=dict(t="Who gets a slice of $100", shop="Shop", iss="Issuer", rest="Visa, acquirer, Stripe",
            shopn="for the sneakers", issn="interchange, 2.04% + $0.10", restn="these three share the rest",
            all="Stripe's fee: $3.20 (2.9% + $0.30)",
            f=["A US-issued Visa rewards credit card (Traditional Rewards) used at a US online shop.", "Based on Visa's US interchange table (24 October 2026) and Stripe's US list price. Top bar to scale; the lower one zooms in on the $3.20."]),
)


def d_fees(L):
    r = R(52); b = []; W, H = 1100, 580
    b.append(title(W / 2, 60, L["t"], 40))
    x0, x1 = 40, 1060; xs = x1 - (x1 - x0) * .032
    b.append(shape(r, x0, 96, xs - x0, 112, "yellow", INK, 2, 8)); cx = (x0 + xs) / 2
    b.append(T(cx, 130, L["shop"], 22, INK, weight="bold")); b.append(T(cx, 168, "$96.80", 36, INK, weight="bold")); b.append(T(cx, 195, L["shopn"], 18, SOFT))
    b.append(f'<rect x="{xs:.1f}" y="96" width="{x1 - xs:.1f}" height="112" rx="4" fill="#F5D3CB" stroke="{RED}" stroke-width="2.6"/>')
    z0 = 300; zy = 304; zs = z0 + (x1 - z0) * 2.14 / 3.20
    b.append(f'<path d="M {xs:.1f} 212 L {z0} {zy - 4} L {x1} {zy - 4} L {x1} 212 Z" fill="#F5D3CB" opacity=".45"/>')
    b.append(T((z0 + x1) / 2 + 60, 282, L["all"], 21, RED, weight="bold"))
    for a, z, c, n, v, s in ((z0, zs, "blue", L["iss"], "$2.14", L["issn"]), (zs, x1, "purple", L["rest"], "$1.06", L["restn"])):
        b.append(shape(r, a, zy, z - a, 130, c, INK, 2, 8)); cx = (a + z) / 2
        b.append(T(cx, zy + 36, n, 21, INK, weight="bold")); b.append(T(cx, zy + 78, v, 36, INK, weight="bold")); b.append(T(cx, zy + 110, s, 18, SOFT))
    b.append(T(40, 492, L["f"][0], 17, MUTED, anchor="start")); b.append(T(40, 516, L["f"][1], 17, MUTED, anchor="start"))
    b.append(T(W - 36, 556, "Fintech AI Lab", 18, SOFT, anchor="end", weight="bold"))
    return wrap(W, H, "".join(b))


# ── 1편 (3) 3DS
TDS = dict(
    ko=dict(t="본인 확인(3DS)과 결제 승인", a="1. 본인이 맞나요? (인증)", b="2. 결제해도 되나요? (승인)",
            n=[("쇼핑몰", "결제 요청", "store", None), ("3DS 서버", "쇼핑몰, PG 쪽", "db", None), ("디렉터리 서버", "Visa가 길 안내", None, "visa"), ("ACS", "발급사가 판단", "shield", None)],
            r=[("그냥 통과 (Y)", "추가로 묻지 않는다", "green"), ("추가 확인 (C)", "앱 인증이나 문자 인증번호", "yellow"), ("실패 (N), 거절 (R)", "결제로 넘어가지 않는다", "red")],
            m=[("쇼핑몰", "인증 결과를 같이 보낸다", "store", None), ("PG, 매입사", "전달", "bank", None), ("카드망", "전달", None, "visa"), ("발급사", "한도, 카드 상태, 사기 점수", "card", None)],
            res="승인 또는 거절. 인증을 통과해도 여기서 거절될 수 있다.",
            f=["괄호 안은 3DS의 첫 응답 값이고, C는 추가 확인 뒤에 최종 결과가 따로 온다. 카드를 쇼핑몰에 등록할 때는 결제 없이 1번만 하기도 한다."]),
    en=dict(t="Checking who you are, then approving the payment", a="1. Is this the cardholder? (authentication)", b="2. Can this payment go through? (authorisation)",
            n=[("Shop", "wants a check", "store", None), ("3DS Server", "on the shop's side", "db", None), ("Directory Server", "Visa finds the issuer", None, "visa"), ("ACS", "the issuer decides", "shield", None)],
            r=[("Straight through (Y)", "nothing more to do", "green"), ("Challenge (C)", "bank app or a texted code", "yellow"), ("Failed (N), rejected (R)", "the payment stops here", "red")],
            m=[("Shop", "sends the 3DS result too", "store", None), ("Processor, acquirer", "pass it on", "bank", None), ("Network", "passes it on", None, "visa"), ("Issuer", "limit, card status, risk", "card", None)],
            res="Approved or declined. Passing step 1 doesn't guarantee step 2.",
            f=["Letters are the first 3DS response. After a challenge (C), a final result follows. Saving a card may need only step 1."]),
)


def d_3ds(L):
    r = R(63); b = []; W, H = 1240, 690
    b.append(title(W / 2, 58, L["t"], 38))
    w, g, x0 = 212, 48, 30
    X = [x0 + i * (w + g) for i in range(4)]
    b.append(T(30, 112, L["a"], 24, GREEN, anchor="start", weight="bold"))
    y = 134
    for i, (x, (n, s, k, lg), c) in enumerate(zip(X[:4], L["n"], ("shop", "psp", "net", "iss"))):
        xx = 30 + i * 226; ww = 186
        b.append(node(r, xx, y + 46, ww, 122, COL[c], n, s, k, lg))
        if i < 3:
            b.append(arrow(r, xx + ww + 4, y + 107, xx + 226 - 5, y + 107, sw=2.4, head=9, color=GREEN))
    for q, (n, s, c) in enumerate(L["r"]):
        yy = y + q * 74
        b.append(shape(r, 962, yy, 250, 62, c, INK, 1.8, 11))
        b.append(T(1087, yy + 27, n, 20, INK, weight="bold")); b.append(T(1087, yy + 50, s, 17, SOFT))
        b.append(arrow(r, 30 + 3 * 226 + 186 + 5, y + 107 + (q - 1) * 14, 956, yy + 31, sw=1.9, head=8, color=GREEN))
    b.append(f'<path d="M 30 386 L {W - 30} 386" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="5 6"/>')
    b.append(T(30, 428, L["b"], 24, INK, anchor="start", weight="bold"))
    y2 = 452; ww = 256; gg = (W - 60 - 4 * ww) / 3
    for i, ((n, s, k, lg), c) in enumerate(zip(L["m"], ("shop", "psp", "net", "iss"))):
        xx = 30 + i * (ww + gg)
        b.append(node(r, xx, y2, ww, 118, COL[c], n, s, k, lg))
        if i < 3:
            b.append(arrow(r, xx + ww + 4, y2 + 60, xx + ww + gg - 5, y2 + 60, sw=2.4, head=9))
    b.append(T(W / 2, 612, L["res"], 21, INK, weight="bold"))
    b.append(foot(W, H, L["f"]))
    return wrap(W, H, "".join(b))


# ── 2편 (1) 미국과 한국
USKR = dict(
    ko=dict(t="같은 카드 결제, 미국과 한국", us="미국 온라인 쇼핑몰", kr="한국 온라인 쇼핑몰",
            u=[("쇼핑몰", "", "store", None, "shop"), ("PG", "Stripe 등", None, "stripe", "psp"), ("매입사", "쇼핑몰 쪽 은행", "bank", None, "acq"), ("카드망", "Visa 등", None, "visa", "net"), ("발급사", "카드 주인 쪽 은행", "card", None, "iss")],
            k=[("쇼핑몰", "", "store", None, "shop"), ("PG", "카드사와 대신 계약", "db", None, "psp"), ("VAN", "요청을 전달 (없을 수도)", "net", None, "gray"), ("카드사", "발급사이자 매입사", "card", None, "iss")],
            un="매입사와 발급사가 다른 회사라서 Visa 같은 카드망이 둘 사이를 잇는다.", kn="대형 카드사는 카드도 발급하고 매입도 직접 해서, 국내 결제에는 카드망이 없어도 된다.",
            f=["대표적인 구조만 그렸다. 한국에도 매입을 다른 회사에 맡기는 카드사가 있고, 점선으로 그린 VAN은 빠질 때도 있다."]),
    en=dict(t="The same card payment in the US and South Korea", us="Online shop in the US", kr="Online shop in South Korea",
            u=[("Shop", "", "store", None, "shop"), ("Processor", "Stripe and others", None, "stripe", "psp"), ("Acquirer", "the shop's bank", "bank", None, "acq"), ("Network", "Visa and others", None, "visa", "net"), ("Issuer", "the cardholder's bank", "card", None, "iss")],
            k=[("Shop", "", "store", None, "shop"), ("PG", "signs with card firms", "db", None, "psp"), ("VAN", "relays (not always)", "net", None, "gray"), ("Card company", "issuer and acquirer", "card", None, "iss")],
            un="The acquirer and the issuer are different companies, so a network such as Visa connects them.", kn="Big card companies issue the cards and sign up the shops, so domestic payments don't need Visa.",
            f=["Typical set-ups only. Some Korean issuers hand the acquiring to another firm, and the VAN (dashed) is sometimes skipped."]),
)


def d_uskr(L):
    r = R(74); b = []; W, H = 1240, 600
    b.append(title(W / 2, 58, L["t"], 40))
    for y, head, ns, note in ((96, L["us"], L["u"], L["un"]), (326, L["kr"], L["k"], L["kn"])):
        b.append(shape(r, 24, y, W - 48, 214, "white", INK, 1.7, 16))
        b.append(T(46, y + 34, head, 23, INK, anchor="start", weight="bold"))
        n = len(ns); w = 190; g = (W - 92 - n * w) / (n - 1)
        for i, (a, s, k, lg, c) in enumerate(ns):
            x = 46 + i * (w + g)
            hot = (n == 4 and i == 3)
            b.append(node(r, x, y + 50, w, 114, COL.get(c, c), a, s, k, lg, hot=hot, dash="7 6" if c == "gray" else None))
            if i < n - 1:
                b.append(arrow(r, x + w + 5, y + 108, x + w + g - 6, y + 108, sw=2.2, head=9))
        b.append(T(W / 2, y + 196, note, 19, SOFT))
    b.append(foot(W, H, L["f"]))
    return wrap(W, H, "".join(b))


# ── 2편 (2) 누가 무엇을 볼 수 있나 (2 잘 보임, 1 일부, 0 안 보임)
VIEW = dict(
    ko=dict(t="같은 결제에서 각자 볼 수 있는 것", c=["쇼핑몰", "PG", "매입사", "카드망", "카드사"],
            r=[("로그인, 클릭, 검색 기록", (2, 1, 0, 0, 0)), ("장바구니에 담긴 물건", (2, 1, 0, 0, 0)), ("쓰는 휴대폰과 IP 주소", (2, 2, 0, 1, 1)),
               ("다른 쇼핑몰에서 쓴 카드 기록", (0, 1, 1, 2, 2)), ("이 가맹점의 매출과 분쟁", (2, 2, 2, 2, 1)), ("한도, 연체, 카드 분실 신고", (0, 0, 0, 0, 2))],
            k=["잘 보인다", "일부만, 또는 연동한 만큼", "거의 안 보인다"], f=["일반적인 경우를 정리한 것이고 실제로는 계약과 연동 방식에 따라 달라진다. 3DS를 쓰면 기기 정보가 카드사까지 가기도 한다."]),
    en=dict(t="What each party can see in the same payment", c=["Shop", "Processor", "Acquirer", "Network", "Issuer"],
            r=[("Logins, clicks and searches", (2, 1, 0, 0, 0)), ("What was in the basket", (2, 1, 0, 0, 0)), ("Device and IP address", (2, 2, 0, 1, 1)),
               ("The card's use at other shops", (0, 1, 1, 2, 2)), ("This shop's sales and disputes", (2, 2, 2, 2, 1)), ("Credit limit, arrears, lost-card reports", (0, 0, 0, 0, 2))],
            k=["Sees it well", "In part, or if it's passed on", "Mostly can't see it"], f=["A rough guide. The details depend on contracts and integrations. With 3DS, device data can reach the issuer too."]),
)


def d_view(L):
    r = R(85); b = []; W, H = 1100, 650
    b.append(title(W / 2, 58, L["t"], 38))
    x0, cw, y0, rh = 390, 136, 104, 66
    cs = ["yellow", "peach", "green", "purple", "blue"]
    for j, c in enumerate(L["c"]):
        b.append(shape(r, x0 + j * cw + 5, y0, cw - 10, 44, cs[j], INK, 1.8, 10)); b.append(T(x0 + j * cw + cw / 2, y0 + 29, c, 20, INK, weight="bold"))
    for i, (n, vs) in enumerate(L["r"]):
        y = y0 + 56 + i * rh
        if i % 2 == 0:
            b.append(f'<rect x="30" y="{y}" width="{W - 60}" height="{rh}" rx="10" fill="#EFE8DA"/>')
        b.append(T(46, y + 41, n, 20.5, INK, anchor="start", weight="bold"))
        for j, v in enumerate(vs):
            cx, cy = x0 + j * cw + cw / 2, y + rh / 2
            b.append(mark(cx, cy, v))
    y = y0 + 56 + 6 * rh + 24
    xs = [60, 330, 690]
    for v, x, s in zip((2, 1, 0), xs, L["k"]):
        b.append(mark(x, y + 4, v)); b.append(T(x + 24, y + 10, s, 19, SOFT, anchor="start"))
    b.append(T(40, H - 24, L["f"][0], 16, MUTED, anchor="start"))
    return wrap(W, H, "".join(b))


def mark(cx, cy, v):
    if v == 2:
        return f'<circle cx="{cx}" cy="{cy}" r="15" fill="{BLUE}"/>'
    if v == 1:
        return (f'<circle cx="{cx}" cy="{cy}" r="14" fill="#FFFDF8" stroke="{BLUE}" stroke-width="2.4"/>'
                f'<path d="M {cx} {cy - 14} A 14 14 0 0 0 {cx} {cy + 14} Z" fill="{BLUE}"/>')
    return f'<circle cx="{cx}" cy="{cy}" r="14" fill="none" stroke="#B9B0A2" stroke-width="2" stroke-dasharray="4 4"/>'


# ── 3편 (1) 간편결제 세 갈래
ROUTE = dict(
    ko=dict(t="간편결제로 13만 원을 낼 때, 뒤에서 가는 길",
            rows=[("저장해 둔 카드", "peach", [("앱에서 비밀번호", "phone"), ("간편결제 회사", "db"), ("카드사 승인", "card"), ("쇼핑몰", "store")], "카드 결제와 같다. 카드사 승인번호가 나온다."),
                  ("충전해 둔 잔액", "green", [("앱에서 비밀번호", "phone"), ("간편결제 회사", "db"), ("쇼핑몰", "store")], "카드사 없이 잔액에서 빠진다. 모자라면 연결한 계좌에서 먼저 채운다."),
                  ("휴대폰에 넣은 카드 (애플페이)", "blue", [("내 폰에서 본인 확인", "phone"), ("폰을 단말기에 댄다", "net"), ("카드망", "db"), ("카드사 승인", "card")], "진짜 카드번호 대신 휴대폰 전용 번호와 일회용 암호가 간다."),
                  ("얼굴 (페이스페이)", "yellow", [("단말기에 얼굴 비추기", "user"), ("토스가 누군지 찾음", "db"), ("카드사 승인", "card"), ("가게", "store")], "휴대폰을 안 꺼내도 된다. 카드를 연결해 둔 경우다.")],
            f=["빨간 테두리는 그 결제를 마지막으로 막을 수 있는 곳이다.", "1과 2는 카카오페이, 네이버페이, 토스페이가 대표적이다. 서비스마다 세부 방식은 다르다."]),
    en=dict(t="Four ways to pay without taking out a card",
            rows=[("A saved card", "peach", [("Confirm in app", "phone"), ("Wallet company", "db"), ("Issuer approves", "card"), ("Shop gets the OK", "store")], "Still a card payment, with an approval from the issuer."),
                  ("A stored balance", "green", [("Confirm in app", "phone"), ("Wallet company", "db"), ("Shop gets the OK", "store")], "The balance goes down, no card company involved. It may top up from a bank first."),
                  ("A card in the phone (Apple Pay)", "blue", [("Confirm on your phone", "phone"), ("Hold it to the reader", "net"), ("Card network", "db"), ("Issuer approves", "card")], "The shop gets a phone-only number and a one-time code."),
                  ("Your face (Toss FacePay)", "yellow", [("Look at the terminal", "user"), ("Toss finds who you are", "db"), ("Issuer approves", "card"), ("Shop gets the OK", "store")], "No phone needed. Shown with a linked card.")],
            f=["The red outline marks the last company that can stop the payment.", "1 and 2: PayPal, Venmo, and in Korea Kakao Pay, Naver Pay and Toss Pay. Details vary."]),
)


def d_route(L):
    r = R(96); b = []; W, H = 1180, 900
    b.append(title(W / 2, 58, L["t"], 38))
    for i, (n, c, st, note) in enumerate(L["rows"]):
        y = 92 + i * 184
        b.append(shape(r, 24, y, W - 48, 170, "white", INK, 1.7, 16))
        b.append(badge(56, y + 34, i + 1)); b.append(T(80, y + 42, n, 23, INK, anchor="start", weight="bold"))
        b.append(T(W - 46, y + 41, note, 19, SOFT, anchor="end"))
        k = len(st); w = 226; g = 48
        x0 = 46
        for j, (s, icn) in enumerate(st):
            x = x0 + j * (w + g)
            hot = j == (2, 1, 3, 2)[i]
            b.append(shape(r, x, y + 62, w, 88, c, RED if hot else INK, 3.4 if hot else 1.9, 12)); b.append(ic(icn, x + w / 2 - 14, y + 72, 28)); b.append(T(x + w / 2, y + 130, s, 20, INK, weight="bold"))
            if j < k - 1:
                b.append(arrow(r, x + w + 5, y + 106, x + w + g - 6, y + 106, sw=2.2, head=9))
    b.append(foot(W, H, L["f"]))
    return wrap(W, H, "".join(b))


# ── 3편 (2) QR 두 방향
QR = dict(
    ko=dict(t="QR 결제는 누가 보여 주느냐로 나뉜다",
            a=("가게가 보여 주는 QR", ["가게가 QR을 붙여 둔다", "손님이 찍고 금액을 넣는다", "손님 돈이 가게로 간다"], "노리는 곳", ["진짜 QR 위에 가짜 스티커를 붙인다", "찍으면 다른 계좌나 가짜 사이트로 간다"]),
            b=("손님이 보여 주는 QR", ["손님 앱에 QR이 뜬다", "가게가 금액을 넣고 찍는다", "승인되면 돈이 빠져나간다"], "노리는 곳", ["영상통화로 결제 화면을 보여 달라고 한다", "캡처해서 코드가 바뀌기 전에 결제한다"]),
            f=["가게 QR은 돈을 받을 곳을, 손님 QR은 돈이 나갈 지갑을 알려 준다. 금액까지 들어 있는 가게 QR도 있다. 유효시간은 서비스마다 다르다."]),
    en=dict(t="QR payments depend on who shows the code",
            a=("The shop shows it", ["Shop puts up a QR code", "Customer scans, types amount", "Money goes to the shop"], "Where it goes wrong", ["A fake sticker covers the real code", "It leads to another account or a fake site"]),
            b=("The customer shows it", ["Customer's app shows a code", "Shop enters amount, scans", "Money leaves if approved"], "Where it goes wrong", ["\"Show me your screen\" on a video call", "They capture it and charge it in time"]),
            f=["A QR code says who to pay, or whose wallet to charge. How long a code lasts depends on the service."]),
)


def d_qr(L):
    r = R(107); b = []; W, H = 1180, 640
    b.append(title(W / 2, 58, L["t"], 38))
    for i, (key, c) in enumerate((("a", "yellow"), ("b", "blue"))):
        n, st, bad, bs = L[key]; x = 24 + i * 574; w = 558
        b.append(shape(r, x, 92, w, 478, "white", INK, 1.7, 16))
        b.append(T(x + w / 2, 130, n, 25, INK, weight="bold"))
        for j, s in enumerate(st):
            y = 150 + j * 84
            b.append(shape(r, x + 40, y, w - 80, 58, c, INK, 1.9, 12)); b.append(badge(x + 72, y + 29, j + 1))
            b.append(ic(("store", "phone", "cash")[j] if i == 0 else ("phone", "store", "cash")[j], x + 102, y + 15, 28))
            b.append(T(x + 146, y + 36, s, 21, INK, anchor="start", weight="bold"))
            if j < 2:
                b.append(arrow(r, x + w / 2, y + 60, x + w / 2, y + 82, sw=2, head=8))
        b.append(shape(r, x + 40, 412, w - 80, 136, "red", RED, 2.6, 12))
        b.append(T(x + 62, 446, bad, 21, RED, anchor="start", weight="bold"))
        for q, s in enumerate(bs):
            b.append(f'<circle cx="{x + 68}" cy="{474 + q * 34}" r="4" fill="{RED}"/>'); b.append(T(x + 82, 481 + q * 34, s, 20, INK, anchor="start"))
    b.append(foot(W, H, L["f"]))
    return wrap(W, H, "".join(b))


# ── 4편 (1) 판단하는 시점
TIME = dict(
    ko=dict(t="주문 한 건에서 FDS가 판단하는 시점", see="볼 것", do="할 수 있는 것",
            s=[("로그인", "phone", ["처음 보는 휴대폰", "비밀번호를 막 바꿈"], ["본인 확인", "로그인 막기"]), ("카드 등록", "card", ["한 폰에 카드 여러 장", "거절된 카드가 많음"], ["3DS 인증", "등록 막기"]),
               ("결제", "shield", ["평소와 다른 금액", "되팔기 쉬운 물건"], ["승인, 3DS, 거절", "(0.1초쯤 안에)"]), ("배송 전", "store", ["배송지를 바꿈", "같은 주소로 여러 주문"], ["발송 보류", "주문 취소, 환불"]),
               ("배송 뒤", "clock", ["사기 신고", "카드사 이의 제기"], ["상품은 이미 전달됨", "다음 사기에 반영"])],
            f=["오른쪽으로 갈수록 아는 건 많아지고 할 수 있는 일은 줄어든다. 숫자와 신호는 예시다."]),
    en=dict(t="When a fraud system gets to decide", see="What to look at", do="What you can still do",
            s=[("Login", "phone", ["An unknown device", "Password just changed"], ["Verify the user", "Block the login"]), ("Add a card", "card", ["Many cards, one phone", "Lots of declines"], ["Run 3DS", "Refuse the card"]),
               ("Payment", "shield", ["Unusual amount", "Easy-to-resell goods"], ["Approve, 3DS, block", "(in about 0.1 s)"]), ("Before shipping", "store", ["Address changed", "Orders to one address"], ["Hold the parcel", "Cancel and refund"]),
               ("After delivery", "clock", ["Fraud report", "Card dispute"], ["Goods already sent", "Learn for next time"])],
            f=["Further right you know more and can do less. Signals and timings are examples."]),
)


def d_time(L):
    r = R(118); b = []; W, H = 1240, 560
    b.append(title(W / 2, 58, L["t"], 38))
    w, g = 216, 28; x0 = (W - 5 * w - 4 * g) / 2
    cs = ["green", "green", "yellow", "peach", "red"]
    for i, (n, k, see, do) in enumerate(L["s"]):
        x = x0 + i * (w + g); hot = i == 2
        b.append(shape(r, x, 92, w, 92, cs[i], RED if hot else INK, 3.2 if hot else 2, 12)); b.append(ic(k, x + w / 2 - 15, 102, 30)); b.append(T(x + w / 2, 166, n, 23, RED if hot else INK, weight="bold"))
        if i < 4:
            b.append(arrow(r, x + w + 3, 138, x + w + g - 4, 138, sw=2.2, head=8))
        for y, h, items in ((204, L["see"], see), (358, L["do"], do)):
            b.append(shape(r, x, y, w, 134, "white", INK, 1.5, 12)); b.append(T(x + w / 2, y + 32, h, 18, MUTED, weight="bold"))
            for q, s in enumerate(items):
                b.append(T(x + w / 2, y + 68 + q * 32, s, 19.5, INK))
    b.append(foot(W, H, L["f"]))
    return wrap(W, H, "".join(b))


# ── 4편 (2) 사기 확률과 기대 이익
COST = dict(
    ko=dict(t="사기 확률에 따른 기대 이익", p=[("운동화 (팔면 26.80달러 남음)", 26.8, -88.2), ("상품권 (팔면 1.80달러 남음)", 1.8, -113.2)],
            ten="확률 10%", ap="그냥 승인", ch="3DS 요청", bl="거절 (0)", y="주문 한 건의 기대 이익 (달러)", x="사기일 확률",
            f=["100달러 주문 기준. 원가 70달러와 95달러, 결제 수수료 3.20달러, 분쟁 수수료 15달러, 3DS 때문에 떠나는 손님 10%.", "3DS로 보낸 사기 시도에서는 쇼핑몰의 손익을 0으로 놓았다. 모두 설명을 위해 정한 값이다."]),
    en=dict(t="Expected profit by chance of fraud", p=[("Sneakers (profit $26.80)", 26.8, -88.2), ("Gift card (profit $1.80)", 1.8, -113.2)],
            ten="10% chance", ap="Just approve", ch="Ask for 3DS", bl="Block (0)", y="Expected profit per order ($)", x="Chance of fraud",
            f=["A $100 order. Cost of goods $70 or $95, processing $3.20, dispute fee $15, and 10% of good customers give up at 3DS.", "Fraud attempts sent to 3DS are assumed to earn or lose the shop nothing. All figures are chosen for illustration."]),
)


def d_cost(L):
    r = R(129); b = []; W, H = 1180, 640
    b.append(title(W / 2, 58, L["t"], 38))
    for i, (n, good, bad) in enumerate(L["p"]):
        x0, x1, y0, y1 = 90 + i * 572, 560 + i * 572, 138, 500
        lo, hi, pm = -12.0, 30.0, 0.30
        X = lambda p: x0 + (x1 - x0) * p / pm
        Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
        b.append(T((x0 + x1) / 2, 116, n, 23, INK, weight="bold"))
        for v in (-10, 0, 10, 20, 30):
            b.append(f'<path d="M {x0} {Y(v):.1f} L {x1} {Y(v):.1f}" stroke="{INK if v == 0 else "#D8CFBF"}" stroke-width="{1.8 if v == 0 else 1.1}"/>'); b.append(T(x0 - 10, Y(v) + 6, str(v), 17, SOFT, anchor="end"))
        for p in (0, .05, .10, .15, .20, .25, .30):
            b.append(T(X(p), y1 + 26, f"{p * 100:.0f}%", 17, SOFT))
        b.append(f'<path d="M {X(.1):.1f} {y0 + 6} L {X(.1):.1f} {y1}" stroke="{MUTED}" stroke-width="1.6" stroke-dasharray="4 5"/>'); b.append(T(X(.1) + 8, y0 + 20, L["ten"], 17, SOFT, anchor="start"))
        pe = min(pm, (good - lo) / (good - bad))
        b.append(f'<path d="M {X(0):.1f} {Y(good):.1f} L {X(pe):.1f} {Y(good + (bad - good) * pe):.1f}" stroke="{RED}" stroke-width="3.6" stroke-linecap="round"/>')
        c0 = good * .9
        b.append(f'<path d="M {X(0):.1f} {Y(c0):.1f} L {X(pm):.1f} {Y(c0 * (1 - pm)):.1f}" stroke="{BLUE}" stroke-width="3.6" stroke-linecap="round" stroke-dasharray="11 7"/>')
        be = good / (good - bad)
        b.append(f'<circle cx="{X(be):.1f}" cy="{Y(0):.1f}" r="7" fill="{RED}"/>')
        b.append(T(X(be) + 12, Y(0) + (-12 if i == 0 else -26), f"{be * 100:.1f}%", 21, RED, anchor="start", weight="bold"))
        px = .1 * good / (.1 * good - bad); vy = c0 * (1 - px)
        b.append(f'<circle cx="{X(px):.1f}" cy="{Y(vy):.1f}" r="7" fill="{BLUE}"/>')
        b.append(T(X(px) + 10, Y(vy) + (-14 if i == 0 else -42), f"{px * 100:.1f}%" if i == 0 else f"{px * 100:.2f}%", 21, BLUE, anchor="start", weight="bold"))
        if i == 0:
            b.append(T(X(.107), Y(5), L["ap"], 20, RED, anchor="start", weight="bold")); b.append(T(X(.21), Y(21.5), L["ch"], 20, BLUE, weight="bold"))
        else:
            b.append(T(X(.07), Y(-9), L["ap"], 20, RED, anchor="end", weight="bold")); b.append(T(X(.23), Y(3.2), L["ch"], 20, BLUE, weight="bold"))
        for v, c, dy in ((good - .1 * (good - bad), RED, -6 if i == 0 else -4), (c0 * .9, BLUE, -12)):
            b.append(f'<circle cx="{X(.1):.1f}" cy="{Y(v):.1f}" r="6" fill="#FFFDF8" stroke="{c}" stroke-width="3"/>')
            b.append(T(X(.1) + 12, Y(v) + dy, f"{'−' if v < 0 else ''}${abs(v):.2f}", 19, c, anchor="start", weight="bold"))
        b.append(T(x0 + 8 if i == 0 else x1, Y(0) + 22, L["bl"], 17, SOFT, anchor="start" if i == 0 else "end"))
        b.append(T((x0 + x1) / 2, y1 + 54, L["x"], 19, SOFT))
    b.append(f'<text transform="translate(34 320) rotate(-90)" font-size="18" text-anchor="middle" fill="{SOFT}">{L["y"]}</text>')
    b.append(T(40, 594, L["f"][0], 16.5, MUTED, anchor="start")); b.append(T(40, 618, L["f"][1], 16.5, MUTED, anchor="start"))
    b.append(T(W - 32, 618, "Fintech AI Lab", 18, SOFT, anchor="end", weight="bold"))
    return wrap(W, H, "".join(b))


# ── 4편 (3) 시스템 구성
SYS = dict(
    ko=dict(t="결제 요청 하나가 지나가는 FDS", live="결제하는 순간 (0.1초쯤)", late="며칠에서 몇 달 뒤",
            a=[("결제 요청", ["금액, 카드, 기기"], "card", "white"), ("피처 조회", ["최근 10분 거절 횟수", "이 휴대폰에서 쓴 카드 수"], "db", "green"), ("규칙과 모델", ["확실한 건 규칙으로", "나머지는 사기 확률로"], "shield", "yellow"), ("결정", ["승인, 3DS, 거절", "금액과 상품을 같이 본다"], "check", "peach")],
            b=[("기록 저장", ["그때 본 피처 값 그대로", "점수와 결정까지"], "db", "gray"), ("결과 확인", ["이의 제기, 고객 신고", "사람이 검토한 결과"], "clock", "blue"), ("다시 학습", ["신고가 거의 다", "들어온 기간만 쓴다"], "code", "purple"), ("새 모델 시험", ["결정에는 쓰지 않고", "점수만 매겨 비교한다"], "shield", "white")],
            f=["많이 쓰는 구성을 단순하게 그린 것이고 특정 회사의 시스템은 아니다."]),
    en=dict(t="One payment's trip through a fraud system", live="While the customer waits (about 0.1 s)", late="Days to months later",
            a=[("Payment", ["amount, card, device"], "card", "white"), ("Look up features", ["declines in 10 minutes", "cards on this device"], "db", "green"), ("Rules and model", ["rules for clear cases", "a fraud probability", ], "shield", "yellow"), ("Decision", ["approve, 3DS or block", "depends on amount, item"], "check", "peach")],
            b=[("Save everything", ["features as seen then", "score and decision"], "db", "gray"), ("Find out", ["disputes, reports", "manual reviews"], "clock", "blue"), ("Retrain", ["only on months whose", "disputes are mostly in"], "code", "purple"), ("Try it quietly", ["scores live payments", "but decides nothing"], "shield", "white")],
            f=["A simplified version of a common set-up, not any particular company's system."]),
)


def d_sys(L):
    r = R(140); b = []; W, H = 1240, 590
    b.append(title(W / 2, 58, L["t"], 38))
    w, g, x0, h = 206, 34, 37, 134; X = [x0 + i * (w + g) for i in range(5)]
    for y, c, s, col in ((86, "#F6E6DA", L["live"], RED), (326, "#E3EAF0", L["late"], BLUE)):
        b.append(f'<rect x="20" y="{y}" width="{W - 40}" height="202" rx="16" fill="{c}"/>'); b.append(T(40, y + 34, s, 21, col, anchor="start", weight="bold"))

    def box(x, y, n, ss, k, c):
        b.append(shape(r, x, y, w, h, c, INK, 2, 12)); b.append(ic(k, x + w / 2 - 14, y + 10, 28)); b.append(T(x + w / 2, y + 64, n, 21, INK, weight="bold"))
        for q, s in enumerate(ss):
            b.append(T(x + w / 2, y + 91 + q * 23, s, 17.5, SOFT))
    for i, q in enumerate(L["a"] + L["b"][:1]):
        box(X[i], 134, *q)
        if i < 4:
            b.append(arrow(r, X[i] + w + 3, 201, X[i + 1] - 4, 201, sw=2.3, head=9))
    for i, q in zip((4, 3, 2), L["b"][1:]):
        box(X[i], 374, *q)
        if i > 2:
            b.append(arrow(r, X[i] - 3, 441, X[i - 1] + w + 4, 441, sw=2.3, head=9))
    b.append(arrow(r, X[4] + w / 2, 271, X[4] + w / 2, 369, sw=2.3, head=9)); b.append(arrow(r, X[2] + w / 2, 371, X[2] + w / 2, 273, sw=2.3, head=9))
    b.append(foot(W, H, L["f"]))
    return wrap(W, H, "".join(b))


FIGS = [("pay1-flow", d_flow, FLOW), ("pay1-fees", d_fees, FEES), ("pay1-3ds", d_3ds, TDS), ("pay2-us-korea", d_uskr, USKR), ("pay2-view", d_view, VIEW),
        ("pay3-routes", d_route, ROUTE), ("pay3-qr", d_qr, QR), ("pay4-timeline", d_time, TIME), ("pay4-cost", d_cost, COST), ("pay4-system", d_sys, SYS)]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out_pay"
    os.makedirs(out, exist_ok=True)
    for f, fn, D in FIGS:
        for lang, suf in (("ko", ""), ("en", "-en")):
            open(os.path.join(out, f + suf + ".svg"), "w").write(fn(D[lang]))
