#!/usr/bin/env python3
"""LLM 가상 고객을 금융에 쓴다면: 그림, 한/영 (카드형).

그림 1의 유사도 값은 설명용 예시다. 분포는 논문 식 (8)과 같이
가장 낮은 유사도를 빼고 합이 1이 되게 나눠서 만든다(epsilon=0, T=1).

  python3 gen_synth.py out_synth && ./fontenv/bin/python embed_fonts.py out_synth final_synth \
    && cp final_synth/*.svg ../../public/
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from style import R
from style_card import (T, shape, layer, icon, card, chips, arrow, title, wrap,
                        INK, SOFT, MUTED, ORANGE, ORANGE_DARK, EDGE, FILL)

SIMS = [0.74, 0.81, 0.79, 0.76, 0.72]


def pmf(sims):
    lo = min(sims)
    d = [s - lo for s in sims]
    tot = sum(d)
    return [x / tot for x in d]


TEXT = {
    "ko": {
        "s_title": "점수 대신 말을 받아 분포로 바꾼다",
        "direct": "바로 점수를 물으면",
        "d_card": ("1~5점 중 하나", ["숫자 하나만 답하게 한다"]),
        "d_out": ["3", "3", "4", "3", "3", "2", "3"],
        "d_note": "대부분 3점, 1점과 5점은 거의 없다",
        "ssr": "SSR",
        "persona": ("가상 고객", ["40대, 예산이 빠듯함", "새 치약 콘셉트를 본다"]),
        "answer": ("줄글 답변", ["세정력은 좋아 보이는데", "지금 것보다 비싸면", "굳이 안 바꿀 것 같다"]),
        "anchor_t": "기준 문장과 유사도",
        "anchors": ["전혀 살 생각이 없다", "아마 안 살 것 같다", "살지 말지 모르겠다",
                    "아마 살 것 같다", "꼭 사겠다"],
        "dist_t": "1~5점 분포",
        "note1": "답변 문장과 유사도 값은 설명용 예시다. 논문은 기준 문장 6세트로 만든 분포를 평균한다.",
        "note2": "가장 낮은 유사도를 빼고 나누기 때문에 한 점수는 0이 된다.",
        "m_title": "금융에서 가상 고객을 쓸 자리",
        "cols": [
            ("상담(CS)", [
                ("만족도 추정", ["설문 안 한 상담까지", "1~5점 분포로"], "green", "chat"),
                ("민원 확대 위험", ["확률을 보고", "넘길 상담을 고른다"], "green", "megaphone"),
                ("답변 사전 점검", ["새 답변을 가상 고객이", "먼저 읽어 본다"], "yellow", "user"),
            ], "CSAT 응답"),
            ("화면과 설명서", [
                ("문구, 콘셉트 선별", ["A/B 테스트 전에", "후보를 줄인다"], "yellow", "spark"),
                ("설명서 오해 찾기", ["오해할 문구 후보만", "이해의 증빙은 못 된다"], "yellow", "clipboard"),
                ("사용성 테스트 대체", ["버튼, 인증 단계의", "불편은 못 느낀다"], "red", "user"),
            ], "A/B 결과, 이해도 조사"),
            ("리스크", [
                ("상환 어려움 신호", ["상담 속 신호를", "채무조정 안내로"], "yellow", "shield"),
                ("그 신호로 심사", ["털어놓은 사정으로", "한도를 줄이지 않는다"], "red", "db"),
                ("가상 고객 상환 예측", ["상환은 의향보다", "형편이 정한다"], "red", "user"),
            ], "연체, 채무조정 기록"),
            ("시장 시뮬레이션", [
                ("투자자 기대 설문", ["기존 설문과 견줘", "검증할 수 있다"], "yellow", "chat"),
                ("루머 확산 시나리오", ["스트레스 상황을", "미리 돌려 본다"], "yellow", "megaphone"),
                ("가격 예측", ["통계 모양이 맞아도", "예측 근거는 못 된다"], "red", "clock"),
            ], "설문은 있고, 시장은 한 번뿐"),
        ],
        "check": "검증할 정답",
        "legend": [("바로 해볼 만하다", "green"), ("조건을 걸고 쓴다", "yellow"), ("쓰지 않는다", "red")],
    },
    "en": {
        "s_title": "Ask for words, then turn them into a distribution",
        "direct": "Asking for a score",
        "d_card": ("Pick 1 to 5", ["reply with one number"]),
        "d_out": ["3", "3", "4", "3", "3", "2", "3"],
        "d_note": "mostly 3, almost never 1 or 5",
        "ssr": "SSR",
        "persona": ("Synthetic shopper", ["in their 40s, tight budget", "sees a toothpaste concept"]),
        "answer": ("Free-text reply", ["Looks like it cleans well,", "but if it costs more", "I won't bother switching"]),
        "anchor_t": "Similarity to anchors",
        "anchors": ["I definitely won't buy it", "I probably won't buy it", "Not sure either way",
                    "I'd probably buy it", "I'd definitely buy it"],
        "dist_t": "1 to 5 distribution",
        "note1": "The reply and similarity values are made up to show the method. The paper averages over six anchor sets.",
        "note2": "Subtracting the lowest similarity means one score always gets zero.",
        "m_title": "Where synthetic customers fit in finance",
        "cols": [
            ("Customer service", [
                ("Estimate CSAT", ["for chats with no survey,", "as a 1 to 5 distribution"], "green", "chat"),
                ("Complaint risk", ["use the probability", "to route chats"], "green", "megaphone"),
                ("Pre-test answers", ["synthetic customers", "read new answers first"], "yellow", "user"),
            ], "CSAT responses"),
            ("Screens and documents", [
                ("Copy and concepts", ["cut the list before", "an A/B test"], "yellow", "spark"),
                ("Find confusing text", ["candidates only,", "not proof of understanding"], "yellow", "clipboard"),
                ("Usability testing", ["it never feels a fiddly", "button or login step"], "red", "user"),
            ], "A/B results, comprehension tests"),
            ("Risk", [
                ("Repayment stress", ["signals in chats lead", "to debt-relief outreach"], "yellow", "shield"),
                ("Use it for credit", ["don't cut limits over", "what people confided"], "red", "db"),
                ("Ask if they'll repay", ["repayment depends on", "means, not intent"], "red", "user"),
            ], "arrears, debt-relief records"),
            ("Market simulation", [
                ("Investor surveys", ["check against", "existing surveys"], "yellow", "chat"),
                ("Rumour scenarios", ["rehearse stress", "situations"], "yellow", "megaphone"),
                ("Price forecasts", ["matching the statistics", "is not evidence"], "red", "clock"),
            ], "surveys yes; history runs once"),
        ],
        "check": "Ground truth",
        "legend": [("worth trying now", "green"), ("use with conditions", "yellow"), ("don't", "red")],
    },
}


def d_ssr(lang):
    t = TEXT[lang]; r = R(2201); b = []
    W, H = 980, 600
    b.append(title(W / 2, 56, t["s_title"], 30 if lang == "ko" else 27))
    # 위: 바로 점수를 물으면
    b.append(layer(r, 20, 86, 940, 112, t["direct"], 17))
    b.append(card(r, 44, 112, 206, 72, "gray", t["d_card"][0], t["d_card"][1], tsize=18, ssize=14.5))
    b.append(arrow(r, 258, 148, 300, 148))
    b.append(chips(r, 455, 134, [(s, "white") for s in t["d_out"]], 16, 10))
    b.append(chips(r, 768, 134, [(t["d_note"], "red")], 15))
    # 아래: SSR
    b.append(layer(r, 20, 222, 940, 314, t["ssr"], 17))
    y, h = 262, 248
    xs = [36, 236, 452, 760]
    ws = [176, 190, 280, 184]
    sh = 176
    sy = y + (h - sh) / 2
    b.append(card(r, xs[0], sy, ws[0], sh, "blue", t["persona"][0], t["persona"][1], ic="user",
                  tsize=18, ssize=14 if lang == "ko" else 13, icon_top=True))
    b.append(card(r, xs[1], sy, ws[1], sh, "white", t["answer"][0], t["answer"][1], ic="chat",
                  tsize=18, ssize=14.5 if lang == "ko" else 13, icon_top=True))
    # 기준 문장 카드
    ax, aw = xs[2], ws[2]
    b.append(shape(r, ax, y, aw, h, "yellow", INK, 2.0, 12))
    b.append(T(ax + aw / 2, y + 34, t["anchor_t"], 18, INK, weight="bold"))
    for i, (s, v) in enumerate(zip(t["anchors"], SIMS)):
        yy = y + 76 + i * 36
        b.append(T(ax + 18, yy, str(i + 1), 16, INK, anchor="start", weight="bold"))
        b.append(T(ax + 40, yy, s, 15 if lang == "ko" else 14, SOFT, anchor="start"))
        b.append(T(ax + aw - 18, yy, f"{v:.2f}", 16, INK, anchor="end", weight="bold"))
    # 분포 카드
    dx, dw = xs[3], ws[3]
    b.append(shape(r, dx, y, dw, h, "green", INK, 2.0, 12))
    b.append(T(dx + dw / 2, y + 34, t["dist_t"], 18, INK, weight="bold"))
    p = pmf(SIMS)
    base, top = y + h - 40, y + 70
    bw, gap = 24, 9
    x0 = dx + (dw - (5 * bw + 4 * gap)) / 2
    b.append(f'<path d="M {dx + 14} {base} L {dx + dw - 14} {base}" stroke="{INK}" '
             f'stroke-width="1.6" stroke-linecap="round"/>')
    pmax = max(p)
    for i, v in enumerate(p):
        bx = x0 + i * (bw + gap)
        hh = (base - top - 22) * v / pmax
        if hh > 0.5:
            b.append(shape(r, bx, base - hh, bw, hh, "white", INK, 1.6, 4, None, 0.3))
        b.append(T(bx + bw / 2, base - hh - 7, f"{round(v * 100)}%", 13, INK))
        b.append(T(bx + bw / 2, base + 20, str(i + 1), 15, INK, weight="bold"))
    for i in range(3):
        b.append(arrow(r, xs[i] + ws[i] + 5, y + h / 2, xs[i + 1] - 6, y + h / 2))
    b.append(T(W / 2, 564, t["note1"], 14, SOFT))
    b.append(T(W / 2, 586, t["note2"], 14, SOFT))
    return W, H, "".join(b)


def d_map(lang):
    t = TEXT[lang]; r = R(2202); b = []
    W, H = 980, 640
    b.append(title(W / 2, 56, t["m_title"], 30 if lang == "ko" else 28))
    cw, gap, x0, y0, lh = 226, 12, 20, 88, 476
    ss = 14 if lang == "ko" else 13
    for i, (name, cards, truth) in enumerate(t["cols"]):
        lx = x0 + i * (cw + gap)
        b.append(layer(r, lx, y0, cw, lh, name, 17 if lang == "ko" else 16))
        for j, (ct, subs, fill, ic) in enumerate(cards):
            cy = y0 + 46 + j * 120
            if fill == "red":
                b.append(shape(r, lx + 10, cy - 4, cw - 20, 106, None, EDGE["red"], 6, 16, None, 0.4))
            b.append(card(r, lx + 14, cy, cw - 28, 98, fill, ct, subs, ic=ic,
                          tsize=17 if lang == "ko" else 16, ssize=ss))
        b.append(T(lx + cw / 2, y0 + lh - 52, t["check"], 14, MUTED, weight="bold"))
        b.append(chips(r, lx + cw / 2, y0 + lh - 42, [(truth, "white")], 13 if lang == "ko" else 12))
    b.append(chips(r, W / 2, 590, [(s, f) for s, f in t["legend"]], 14.5, 14))
    return W, H, "".join(b)


def build():
    out = {}
    for lang, suf in (("ko", ""), ("en", "-en")):
        out[f"synth-ssr{suf}"] = d_ssr(lang)
        out[f"synth-map{suf}"] = d_map(lang)
    return out


if __name__ == "__main__":
    if "--pmf" in sys.argv:
        print([round(x, 3) for x in pmf(SIMS)])
        sys.exit()
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    figs = build()
    for name, (w, h, body) in figs.items():
        open(os.path.join(outdir, name + ".svg"), "w").write(wrap(w, h, body))
    print("generated", len(figs))
