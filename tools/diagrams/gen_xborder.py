#!/usr/bin/env python3
"""국경 간 결제 여섯 가지: 돈이 가는 길과 FDS가 집중해서 볼 단계 (KO, EN).

  python3 gen_xborder.py out_xborder && ./fontenv/bin/python embed_fonts.py out_xborder final_xborder

로고 모양은 simple-icons 16.42.0(파일은 CC0, 상표는 각 회사 소유)에서 가져왔다.
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from style import R
from style_card import T, shape, icon, arrow, title, wrap, text_w, INK, SOFT, MUTED

RED = "#B4452F"


def ic(kind, x, y, s=26):
    if kind in ("user", "shield", "clock", "check", "db", "code"):
        return icon(kind, x, y, s)
    k = s / 24.0
    P = lambda a, b: f"{x + a * k:.1f} {y + b * k:.1f}"
    C = lambda a, b, r: f'<circle cx="{x + a * k:.1f}" cy="{y + b * k:.1f}" r="{r * k:.1f}"/>'
    b = {
        "bank": f'<path d="M {P(3, 9)} L {P(12, 3)} L {P(21, 9)} Z M {P(6, 11)} L {P(6, 17)} M {P(12, 11)} L {P(12, 17)} M {P(18, 11)} L {P(18, 17)} M {P(3, 20)} L {P(21, 20)}"/>',
        "card": f'<path d="M {P(2, 5)} L {P(22, 5)} L {P(22, 19)} L {P(2, 19)} Z M {P(2, 10)} L {P(22, 10)} M {P(5, 15)} L {P(10, 15)}"/>',
        "store": f'<path d="M {P(4, 10)} L {P(4, 21)} L {P(20, 21)} L {P(20, 10)} M {P(2, 9)} L {P(5, 3)} L {P(19, 3)} L {P(22, 9)} Z M {P(9, 21)} L {P(9, 14)} L {P(15, 14)} L {P(15, 21)}"/>',
        "phone": f'<path d="M {P(7, 2)} L {P(17, 2)} L {P(17, 22)} L {P(7, 22)} Z M {P(11, 19)} L {P(13, 19)}"/>',
        "coin": C(12, 12, 9) + f'<path d="M {P(15, 9)} Q {P(12, 6.5)} {P(9.5, 9)} Q {P(9, 11.5)} {P(12, 12)} Q {P(15.5, 12.8)} {P(14.5, 15)} Q {P(12, 17.5)} {P(9, 15)} M {P(12, 5.5)} L {P(12, 18.5)}"/>',
        "cash": f'<path d="M {P(2, 6)} L {P(22, 6)} L {P(22, 18)} L {P(2, 18)} Z M {P(5, 12)} L {P(6, 12)} M {P(18, 12)} L {P(19, 12)}"/>' + C(12, 12, 3),
        "back": f'<path d="M {P(8, 4)} L {P(3, 9)} L {P(8, 14)} M {P(3, 9)} L {P(15, 9)} Q {P(21, 9)} {P(21, 14.5)} Q {P(21, 20)} {P(15, 20)} L {P(9, 20)}"/>',
        "net": C(5, 12, 3) + C(19, 5, 3) + C(19, 19, 3) + f'<path d="M {P(7.7, 10.7)} L {P(16.3, 6.4)} M {P(7.7, 13.3)} L {P(16.3, 17.6)}"/>',
    }[kind]
    return f'<g fill="none" stroke="{INK}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{b}</g>'


HERE = os.path.dirname(os.path.abspath(__file__))

# 이름: (파일, 색, 크기, 옆에 쓸 글자, 바탕색). 글자가 로고인 것은 이름을 따로 쓰지 않는다.
LOGO = {
    "Visa": ("visa", "#1A1F71", 52, "", None),
    "Mastercard": ("mastercard", "#EB001B", 28, "Mastercard", None),
    "JCB": ("jcb", "#0B4EA2", 44, "", None),
    "Amex": ("americanexpress", "#2E77BC", 32, "", None),
    "HSBC": ("hsbc", "#DB0011", 32, "HSBC", None),
    "Deutsche Bank": ("deutschebank", "#0018A8", 24, "Deutsche Bank", None),
    "PayPal": ("paypal", "#002991", 26, "PayPal", None),
    "Revolut": ("revolut", "#191C1F", 24, "Revolut", None),
    "Wise": ("wise", "#163300", 24, "Wise", "#9FE870"),
    "Western Union": ("westernunion", "#000000", 24, "Western Union", "#FFDD00"),
    "MoneyGram": ("moneygram", "#DA291C", 26, "MoneyGram", None),
    "Circle": ("circle", "#3E73C4", 26, "Circle", None),
    "Bridge (Stripe)": ("stripe", "#635BFF", 24, "Bridge (Stripe)", None),
}


def logos(xr, cy, names):
    """오른쪽 끝 xr에 맞춰 로고와 이름을 늘어놓는다."""
    items = []
    for n in names:
        if n in LOGO:
            f, c, s, t, bg = LOGO[n]
            d = re.search(r'<path d="([^"]+)"', open(os.path.join(HERE, "logos_xborder", f + ".svg")).read()).group(1)
            items.append((d, c, s, t, bg, s + (7 + text_w(t, 18) if t else 0)))
        else:
            items.append((None, None, 0, n, None, text_w(n, 18)))
    x = xr - sum(i[5] for i in items) - 20 * (len(items) - 1)
    out = ""
    for d, c, s, t, bg, w in items:
        if d:
            if bg:
                out += f'<rect x="{x - 4:.1f}" y="{cy - s / 2 - 4:.1f}" width="{s + 8}" height="{s + 8}" rx="6" fill="{bg}"/>'
            out += f'<path transform="translate({x:.1f} {cy - s / 2:.1f}) scale({s / 24:.4f})" d="{d}" fill="{c}"/>'
        if t:
            out += T(x + (s + 7 if d else 0), cy + 6, t, 18, SOFT, anchor="start")
        x += w + 20
    return out


# (이름, 회사, 색, 단계[(아이콘, 이름, 금액)], 빨간 칸, 볼 것 제목, 볼 것 세 줄)
KO = dict(
    title="해외로 돈을 보내는 여섯 가지 방법",
    legend="빨간 칸이 FDS가 가장 집중해서 볼 단계",
    path="싱가포르에서 필리핀으로 S$1,000를 보낸다면", fds="FDS가 집중해서 볼 부분",
    rows=[
        ("카드", ["Visa", "Mastercard", "JCB", "Amex"], "purple",
         [("card", "카드 결제", "45,000페소"), ("store", "해외 가맹점", "승인 요청"), ("shield", "승인 심사", "돈은 아직 그대로"),
          ("clock", "며칠 뒤 정산", "이후 가맹점 지급"), ("back", "이의 제기", "되돌릴 수 있음")], 2,
         "훔친 카드인지", ["한 기기에서 카드를 여러 장 시도", "소액 결제가 갑자기 몰림", "카드 국가와 접속 국가가 다름"]),
        ("은행 간 송금", ["Swift", "HSBC", "Deutsche Bank"], "green",
         [("user", "보내는 사람", "S$1,000"), ("bank", "보내는 은행", "보내기 전 확인"), ("bank", "중계은행", "은행끼리 정산"),
          ("bank", "받는 은행", "페소로 환전"), ("check", "입금", "45,000페소")], 1,
         "받는 계좌가 바뀌었는지", ["늘 보내던 거래처인데 새 계좌", "첫 거래인데 금액이 큼", "새 계좌로 보낸 직후 또 요청"]),
        ("같은 서비스 안 이체", ["PayPal", "Revolut", "Wise"], "blue",
         [("user", "보내는 사람", "S$1,000"), ("db", "잔액 차감", "장부에서 빼고"), ("db", "잔액 입금", "장부에 더하고"),
          ("bank", "출금 요청", "여기서 밖으로")], 3,
         "받자마자 빼 가는지", ["모르는 여러 명에게서 돈이 모임", "들어온 돈이 몇 분 만에 나감", "한 기기로 여러 계정에 접속"]),
        ("송금업체", ["Western Union", "MoneyGram"], "yellow",
         [("user", "보내는 사람", "S$1,000"), ("phone", "송금업체", "싱가포르에서 받음"), ("clock", "지급 승인", "내주기 전 확인"),
          ("cash", "입금, 현금 수령", "45,000페소")], 2,
         "나눠 보내는지", ["기준 금액 바로 아래로 여러 번", "여러 사람이 한 사람에게 송금", "전화번호나 기기가 서로 겹침"]),
        ("스테이블코인 샌드위치", ["Circle", "Bridge (Stripe)"], "peach",
         [("cash", "싱가포르달러", "S$1,000"), ("coin", "전송 준비", "지갑 주소 확인"), ("code", "코인 전송", "780 USDC"),
          ("coin", "현지 환전", "코인을 페소로"), ("cash", "입금", "45,000페소")], 1,
         "어느 지갑으로 가는지", ["제재 대상이나 범죄에 쓰인 지갑", "앞뒤 글자만 같은 가짜 주소", "처음 보내는 주소에 큰 금액"]),
        ("즉시결제망 연결", ["Nexus (준비 중)"], "gray",
         [("shield", "송금 승인", "이름, 환율 확인"), ("net", "싱가포르 결제망", "S$1,000"), ("net", "Nexus", "두 나라를 연결"),
          ("net", "필리핀 결제망", "45,000페소"), ("check", "입금", "바로 도착")], 0,
         "속아서 보내는지", ["잔액 대부분이 한꺼번에 나감", "처음 보내는 사람에게 큰 금액", "받는 사람 이름이 예상과 다름"]),
    ],
    foot=["금액, 환율(1 SGD = 45페소, 0.78 USDC)은 이해를 돕기 위해 만든 숫자이고 수수료는 뺐다. 회사마다 지원하는 나라와 통화가 다르고 여러 방식을 같이 쓰기도 한다.",
          "Nexus는 아직 운영 전이라 설계 문서 기준이다. 분류는 neobankster의 그림에서 출발했다. 로고와 상표는 각 회사 소유. 2026년 12월."],
)
EN = dict(
    title="Six ways to send money abroad",
    legend="Red marks the step where fraud checks matter most",
    path="Sending S$1,000 from Singapore to the Philippines", fds="Where fraud checks should focus",
    rows=[
        ("Cards", KO["rows"][0][1], "purple",
         [("card", "Card payment", "PHP 45,000"), ("store", "Merchant abroad", "asks for approval"), ("shield", "Approval check", "nothing moved yet"),
          ("clock", "Settles later", "then hotel is paid"), ("back", "Dispute", "may be refunded")], 2,
         "Is the card stolen?", ["One device trying many cards", "A sudden run of tiny payments", "Card and IP countries differ"]),
        ("Bank wires", KO["rows"][1][1], "green",
         [("user", "Sender", "S$1,000"), ("bank", "Sending bank", "check first"), ("bank", "Correspondent", "banks settle up"),
          ("bank", "Receiving bank", "converts to pesos"), ("check", "Credited", "PHP 45,000")], 1,
         "Has the payee account changed?", ["Known supplier, new account", "First payment, large amount", "Another request soon after"]),
        ("Closed loop", KO["rows"][2][1], "blue",
         [("user", "Sender", "S$1,000"), ("db", "Balance down", "ledger entry"), ("db", "Balance up", "ledger entry"),
          ("bank", "Withdrawal", "money leaves here")], 3,
         "Is it leaving right away?", ["Many unrelated senders", "In and out within minutes", "One device, several accounts"]),
        ("Money transfer firms", KO["rows"][3][1], "yellow",
         [("user", "Sender", "S$1,000"), ("phone", "Transfer firm", "paid in Singapore"), ("clock", "Release payout", "check before paying"),
          ("cash", "Deposit or cash", "PHP 45,000")], 2,
         "Is it being split up?", ["Repeated sends just under a limit", "Many senders, one recipient", "Shared phone numbers or devices"]),
        ("Stablecoin sandwich", KO["rows"][4][1], "peach",
         [("cash", "Dollars in", "S$1,000"), ("coin", "Ready to send", "check the wallet"), ("code", "Coins move", "780 USDC"),
          ("coin", "Convert", "coins to pesos"), ("cash", "Credited", "PHP 45,000")], 1,
         "Whose wallet is it?", ["Sanctioned or tainted wallets", "Lookalike addresses", "Large first send to a new wallet"]),
        ("Linked instant payments", ["Nexus (not live yet)"], "gray",
         [("shield", "Approval", "name and rate"), ("net", "Singapore rail", "S$1,000"), ("net", "Nexus", "links the two"),
          ("net", "Philippine rail", "PHP 45,000"), ("check", "Credited", "almost at once")], 0,
         "Is the sender being tricked?", ["Most of the balance going at once", "Large payment to a new payee", "Payee name looks unfamiliar"]),
    ],
    foot=["Amounts and rates (1 SGD = PHP 45 or 0.78 USDC) are made up and ignore fees. Supported countries vary, and some companies use several models.",
          "Nexus is not live, so that row follows its design documents. Grouping adapted from neobankster. Logos belong to their owners. December 2026."],
)


def d_map(L):
    r = R(2701); b = []
    W, top, rh, gap = 1240, 172, 204, 14
    H = top + 6 * (rh + gap) + 84
    fx, fw, rx = 42, 800, 880
    b.append(title(W / 2, 62, L["title"], 42))
    lw = text_w(L["legend"], 21)
    b.append(shape(r, W / 2 - lw / 2 - 34, 84, 24, 24, "red", RED, 2.6, 6))
    b.append(T(W / 2 - lw / 2, 103, L["legend"], 21, INK, anchor="start"))
    b.append(T(fx, 154, L["path"], 20, MUTED, anchor="start", weight="bold"))
    b.append(T(rx, 154, L["fds"], 20, RED, anchor="start", weight="bold"))
    for i, (name, cos, col, steps, hot_i, head, sig) in enumerate(L["rows"]):
        y = top + i * (rh + gap)
        b.append(shape(r, 24, y, W - 48, rh, "white", INK, 1.8, 16))
        b.append(shape(r, fx, y + 15, 34, 34, col, INK, 1.8, 9))
        b.append(T(fx + 17, y + 39, str(i + 1), 22, INK, weight="bold"))
        b.append(T(fx + 46, y + 40, name, 26, INK, anchor="start", weight="bold"))
        b.append(logos(fx + fw, y + 32, cos))
        n = len(steps); cw = 138 if n == 5 else 156
        g = (fw - n * cw) / (n - 1)
        for j, (k, lab, amt) in enumerate(steps):
            hot = j == hot_i; x = fx + j * (cw + g); cy, ch = y + 66, 118
            b.append(shape(r, x, cy, cw, ch, "red" if hot else col, RED if hot else INK, 3.4 if hot else 1.7, 12))
            b.append(ic(k, x + cw / 2 - 15, cy + 12, 30))
            b.append(T(x + cw / 2, cy + 70, lab, 19, RED if hot else INK, weight="bold"))
            b.append(T(x + cw / 2, cy + 97, amt, 17, INK if hot else SOFT))
            if j < n - 1:
                b.append(arrow(r, x + cw + 4, cy + ch / 2, x + cw + g - 5, cy + ch / 2, sw=1.8, head=7))
        b.append(f'<path d="M 861 {y + 18} L 861 {y + rh - 18}" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="5 6" fill="none"/>')
        b.append(T(rx, y + 44, head, 23, INK, anchor="start", weight="bold"))
        for q, s in enumerate(sig):
            b.append(f'<circle cx="{rx + 5}" cy="{y + 80 + q * 36}" r="4" fill="{RED}"/>')
            b.append(T(rx + 18, y + 87 + q * 36, s, 20, SOFT, anchor="start"))
    fy = top + 6 * (rh + gap) + 20
    for q, s in enumerate(L["foot"]):
        b.append(T(fx, fy + q * 25, s, 16.5, MUTED, anchor="start"))
    b.append(T(W - 40, fy + 52, "Fintech AI Lab", 18, SOFT, anchor="end", weight="bold"))
    return wrap(W, H, "".join(b))


GKO = dict(title="한 건씩 보면 안 보이는 흐름", left="피해자 8명", each="1명당 S$1,000", mid="나눠 보내기", last="다시 모으기",
           phone="A와 B, B와 C가 휴대폰을 같이 씀", got=["S$8,000 받음", "28분 동안"], end=["S$7,500 받음", "보낸 사람은 3명뿐"],
           foot=["3,000달러를 넘는 송금은 한 건도 없다. A에 마지막 돈이 들어오고 27분 만에 E까지 갔다.", "설명을 위해 지어낸 거래다."])
GEN = dict(title="What single payments don't show", left="8 victims", each="S$1,000 each", mid="Split three ways", last="Gathered again",
           phone="A shares a phone with B, and B with C", got=["receives S$8,000", "in 28 minutes"], end=["receives S$7,500", "from only 3 senders"],
           foot=["No single payment is above 3,000 dollars. The money reaches E 27 minutes after the last deposit into A.", "The payments are made up for illustration."])


def d_graph(L):
    r = R(911); b = []
    W, H = 1100, 640
    b.append(title(W / 2, 62, L["title"], 40))
    X = dict(s=110, a=400, m=690, e=980)
    ys = [170 + i * 44 for i in range(8)]
    cy = sum(ys) / 8
    b.append(shape(r, 312, 122, 468, 316, None, RED, 2.0, 20, "8 7", 0.5))
    b.append(T(546, 112, L["phone"], 19, RED, weight="bold"))
    for y in ys:
        b.append(arrow(r, X["s"] + 18, y, X["a"] - 50, cy + (y - cy) * 0.22, sw=1.6, head=7))
        b.append(f'<circle cx="{X["s"]}" cy="{y}" r="15" fill="#D6E5F4" stroke="{INK}" stroke-width="1.8"/>')
    mids = [("B", cy - 100), ("C", cy), ("D", cy + 162)]
    for n, y in mids:
        b.append(arrow(r, X["a"] + 46, cy + (y - cy) * 0.18, X["m"] - 36, y, sw=2.0, head=8))
        b.append(arrow(r, X["m"] + 34, y, X["e"] - 50, cy + (y - cy) * 0.2, sw=2.0, head=8))
    for n, x, y, rad, f in [("A", X["a"], cy, 44, "#F6D3CB"), ("E", X["e"], cy, 44, "#F6D3CB")] + [(n, X["m"], y, 32, "#F8EBC4") for n, y in mids]:
        b.append(f'<circle cx="{x}" cy="{y:.1f}" r="{rad}" fill="{f}" stroke="{RED if rad > 40 else INK}" stroke-width="{3 if rad > 40 else 2}"/>')
        b.append(T(x, y + 10, n, 30 if rad > 40 else 25, INK, weight="bold"))
    for q, s in enumerate(L["got"]):
        b.append(T(X["a"], cy + 68 + q * 22, s, 17.5, SOFT))
    for q, s in enumerate(L["end"]):
        b.append(T(X["e"], cy + 74 + q * 23, s, 17.5, SOFT))
    b.append(T(530, cy - 80, "S$2,600", 17.5, SOFT)); b.append(T(850, cy - 78, "S$2,500", 17.5, SOFT))
    for x, h, s in [(X["s"], L["left"], L["each"]), (X["m"], L["mid"], "S$2,600 x 3"), (X["e"], L["last"], "S$2,500 x 3")]:
        b.append(T(x, 552, h, 21, INK, weight="bold")); b.append(T(x, 577, s, 17.5, SOFT))
    b.append(T(X["a"], 552, "A", 21, INK, weight="bold")); b.append(T(X["a"], 577, "S$1,000 x 8", 17.5, SOFT))
    b.append(T(40, 606, L["foot"][0], 17, MUTED, anchor="start")); b.append(T(40, 629, L["foot"][1], 17, MUTED, anchor="start"))
    b.append(T(W - 40, 629, "Fintech AI Lab", 18, SOFT, anchor="end", weight="bold"))
    return wrap(W, H, "".join(b))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out_xborder"
    os.makedirs(out, exist_ok=True)
    for f, L in (("xborder-six", KO), ("xborder-six-en", EN)):
        open(os.path.join(out, f + ".svg"), "w").write(d_map(L))
    for f, L in (("xborder-graph", GKO), ("xborder-graph-en", GEN)):
        open(os.path.join(out, f + ".svg"), "w").write(d_graph(L))
