# 판정사례표.csv -> reports/261211_이해도_A-1.html
# 모든 수는 판정사례표_셈.py의 compute()가 CSV에서 센다. 여기에 적은 수는 없다(범주 카드의 문장은 Brian 판단).
import html, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('sem', os.path.join(HERE, '판정사례표_셈.py'))
sem = importlib.util.module_from_spec(spec); spec.loader.exec_module(sem)
O = sem.compute()
ERRS = sem.check(O)
if ERRS:
    sys.exit('확인 기준 실패: ' + str(ERRS))
OUT = os.path.join(os.path.dirname(HERE), 'reports', '261211_이해도_A-1.html')

E = html.escape
def pct(x, d=1):
    return '-' if x is None else f"{x*100:.{d}f}%"
def few(n):
    return ' <span class="tag">표본 적음</span>' if n < 10 else ''

STEPS, CATS, WHO, SEG = sem.STEPS, sem.CATS, sem.WHO, sem.SEG
A = O['all']; G = O['기준']; ST = O['step']

# ---------- 범주 카드 (Brian 판단. 수는 셈에서) ----------
CARD = {
 '흐름과 논리': dict(
   q='앞뒤 문장이나 부분이 왜 그 순서로, 어떻게 이어지는지를 정하는가?',
   p='고칠 때도 쓸 때도 문장 하나가 아니라 레슨 전체 흐름을 본다. outline은 흐름과 설명 수단까지 정하고 문장 모양은 정하지 않는다. 흐름은 정해 둔 틀(다리, 학생의 물음)로 잇지 않고 agent가 자연스러운 흐름을 스스로 찾는다.',
   cases='맞음: R5 Q1·Q2·Q6(대사 흐름 고치기), R29 Q1(outline은 흐름과 설명 수단까지). 틀림: 12-04 R4 Q1("다리"에 대한 더 meta적인 접근 필요), 12-04 R5 Q1(학생의 물음이 순서를 정한다는 원칙, Ji가 위험을 짚음), R10 Q4(v4 문장 하나씩 판정 예측, Ji 판정), R19 Q3.',
   ask='커리큘럼상 연관 레슨의 맥락을 대사에 어떻게 녹이나, 무엇이 "연관"인지 가르는 판별 질문(Ji 2026-12-11, build as we go).',
   write='레슨 하나의 흐름을 처음부터 세운 사례가 없다. 모두 Hangul-6 문장 고치기나 outline 가이드 문구였다. Hangul-1 새 대사에서 흐름 판단을 예측하고 맞춰 봐야 보인다.',
   judge='중간', why='고치는 쪽 흐름은 대체로 맞혔다. 흐름을 원칙으로 규정하려 할 때 Ji가 두 번 막았다(세게). 처음부터 세운 흐름은 판정 데이터가 없다.'),
 '안내': dict(
   q='학생에게 다음 것을 알리거나 이끄는 말(연결 안내, 넘어가는 말, 명령·질문·제안)을 남길지 뺄지인가?',
   p='안내는 필요한 것만 둔다. 필요한지는 흐름과 타이밍으로 본다. 남기면 명령·질문·제안보다 서술로 쓴다. "지우면 잃는 게 있나"로 한꺼번에 판단하면 필요한 안내까지 빠진다(15 §10-3).',
   cases='맞음: R11 Q2·Q3, R13 Q3·Q5(서술로, Ji 판정), R18 Q3. 틀림: R9 Q1(안내 기준 "그 말이 없으면 학생이 알까", Ji 판정 "내가 접근을 바꿔서 추천의 핵심을 뒤집었으니 틀림"), R11 Q4(Ji는 흐름에 필요하다고 둠), R12 Q6(다섯 곳 모두 Ji가 다르게), R13 Q4, R14 Q2.',
   ask='흐름과 타이밍으로 고를 때 agent가 무엇을 보고 남기나. 지금 예는 Hangul-6 문장뿐이다.',
   write='Hangul-1 새 대사에서 안내 자리마다 남김/뺌을 예측해 두고 Ji 판정과 맞춰 봐야 한다.',
   judge='낮음', why='대사 step 안 적중률이 낮고, 빗나간 것이 거의 모두 세게(agent가 Ji보다 더 지움)다. Brian 예측의 무르게와 방향이 반대라 한 방향으로만 고치면 안 된다.'),
 '영어 다듬기': dict(
   q='Ji가 쓴 영어 문장의 표현을 고치는가?',
   p='Ji 문장은 귀에 걸리는 곳만 고친다. Ji의 core message를 더 잘 담는 원어민 영어가 있을 때만 바꾸고 무엇을 왜 바꿨는지 알린다(R9 Q5→R31 Q2, R35 Q3, CLAUDE.md §4).',
   cases='맞음: R5 Q4·Q8, R11 Q8, R12 Q7, R19 Q1·Q2, R21 Q2(Ji 판정), R18 Q2-A(Ji 판정). 틀림: R11 Q5(all the magic happens, Ji는 stem과 대비로 둠), R13 Q2(181 오빠, Ji 판정), R18 Q2-B(004 in detail, Ji 판정).',
   ask='Ji가 대비나 리듬 때문에 일부러 둔 표현을 agent가 "걸리는 곳"으로 보는 일이 있다. 그런 표현을 알아보는 단서를 가이드에 둘지.',
   write='Hangul-1 ji판이 끝난 뒤 Ji가 고친 영어와 Brian 예측을 맞춰 봐야 보인다(ji판은 Ji가 끝났다고 할 때까지 열지 않음).',
   judge='중상', why='적중률이 높은 편이다. 다만 Ji가 직접 판정한 사례에서 둘이 틀렸다.'),
 '처음부터 쓰는 영어': dict(
   q='Agent가 영어 문장이나 문단을 새로 쓰는가(쓰는 법 포함)?',
   p='원어민 강사가 한 호흡에 말하듯 쓴다. 명령·질문·제안은 최소로 하고 서술로 쓴다. 쓰는 법을 단계로 쪼갠 계획은 땜질이 된다(R6 Q1, 15 §10-3).',
   cases='맞음: R18 Q1-B(R22 wrap up과 closure 결과물, Ji 판정), R22 Q1. 부분: R9 Q2(Ji 판정, 범위), R13 Q1. 틀림: R3 Q2·R4 Q2(시험 문단이 목표에 맞다고 함), R6 Q1(문단 쓰는 5단계 계획, Ji 판정). Ji 직접: R14 Q1(272 Ji가 직접 씀).',
   ask='R3 Q1에서 Ji가 말한 "제대로 쓰인 글이 어떤지"를 무엇으로 보여 줄지. 기준 세 편(R30 Q1)으로 충분한지.',
   write='거의 전부다. Hangul-6 v4가 실패작이라 이 범주의 판정 사례가 몇 개뿐이다. Hangul-1 대사를 새로 쓰며 쌓아야 한다.',
   judge='낮음', why='표본이 적고 적중률이 가장 낮다. 2차 목적 완료 조건 B(맥락 없는 Agent가 처음부터 쓴 레슨)의 중심 범주라 가장 먼저 채울 곳이다.'),
 '레슨 구성': dict(
   q='레슨에 무엇을 넣고 뺄지(요약, 맺음, 인사), 비중과 분량인가?',
   p='맺음과 정리는 agent가 판단하되 끝에 Summary는 둔다(R35 Q1). 분량 목표는 없다(R35 Q2). 인사 없이 바로 시작한다(R35 Q4). 레슨을 유형으로 나누지 않는다(12-05 후속 A R1 Q3).',
   cases='맞음: R34 Q4·Q5, R32 Q2, R35 Q1~Q4, 12-04 R3 Q3. 틀림: R5 Q7(맺음을 바꿨다고 읽음, Ji는 맺음 삭제), R18 Q1-A(요약까지 빼자, Ji 판정), 12-05 후속 A R1 Q3(유형 문장이 또 다른 틀). 부분: R9 Q6.',
   ask='"Summary는 둔다"와 "정리는 agent 판단"이 한 레슨에서 부딪힐 때 무엇이 앞서나.',
   write='Hangul-1 끝부분(Summary, 맺음)에서 예측해 봐야 한다.',
   judge='outline 높음, 대사 중간', why='outline에서는 대부분 맞혔다. 대사에서는 요약과 맺음을 빼는 쪽으로 빗나갔다.'),
 '사실과 뜻': dict(
   q='내용이나 자료가 사실로 맞는지, 말의 뜻이 정확한지인가?',
   p='사실과 번역은 정확해야 하고, Ji 자리에서 하는 말의 범위를 넘지 않는다(R9 Q4). 자료를 읽을 때 있는 것을 없다고, 자료의 성격을 다르게 읽지 않는다.',
   cases='맞음: R12 Q2(이중 부정), R16 Q1, R18 Q4(475 번역 오류, Ji 판정), R21 Q1. 틀림: R3 Q3(outline에 Intro가 없다고 오독), R30 Q5(ai_script_writing_prompt 성격 오해), 12-05 후속 C R3 Q7(1-3 draft를 Ji가 되돌림).',
   ask='없음.',
   write='새 레슨 대사의 사실 확인은 쓰면서 쌓인다.',
   judge='대사 안 높음, 자료 읽기 낮음', why='대사 문장의 사실과 뜻은 잘 맞혔다. 틀린 것은 모두 파일이나 자료의 성격을 다르게 읽은 것(해석)이다.'),
 '의도 읽기': dict(
   q='Ji가 왜 이걸 하는지, 무엇을 원하는지 읽는 판단인가(작업 순서와 방식 포함)?',
   p='Ji가 무엇을 하는지보다 왜 하는지를 먼저 잡는다. R7의 방향 바꾸기는 Hangul-6 땜질을 멈추고 "제대로 쓰인 글이 어떤지"를 아는 쪽으로 간 본질 접근이었다(R48 Q3·Q4 Ji 답).',
   cases='틀림: R3 Q1(Ji 판정), R12 Q3, R23 Q2(시험 레슨, Ji는 커리큘럼 순서), R36 Q3(A·B 순차, Ji는 병행), 12-05 후속 A R1 Q1(작업 순서), 12-05 후속 B R1 Q4(응 한 번으로 끝나는 보고, Ji는 정확도). Brian 예측(따로 셈): 틀림 6이 모두 무르게.',
   ask='Ji가 "본질로 다시 접근"이라고 할 때 무엇을 보는지(정확도, agent 자율, 맥락). 사례마다 다르게 보인다.',
   write='Brian 예측을 Hangul-1에서 더 쌓아야 한다. 지금 예측 18개는 모두 판정어 예측이고 대사 내용 예측은 0이다.',
   judge='낮음', why='작업 방식 질문에서 특히 낮고, Brian 자신의 예측도 이 범주다. 같은 방향(무르게)으로 반복해서 빗나갔다.'),
 '문서로 옮기기': dict(
   q='정한 것을 어느 문서에 어떤 모양과 이름으로 두는가?',
   p='같은 사실은 한 곳에 쓰고 다른 곳은 가리킨다(CLAUDE.md §5). Ji가 확인한 것은 가이드와 실례집으로 올린다.',
   cases='맞음이 대부분이다. 틀림: R8 Q1~Q4(subagent 설계, Ji 판정 "본질로의 접근"), R31 Q3(outline 초안 구조, Ji 판정), R36 Q5·R37 Q1(메모리 위치), 12-05 R2 Q6(이름 통일을 미루자고 함).',
   ask='없음.',
   write='없음.',
   judge='높음', why='사례가 가장 많고 적중률도 높다. 다만 대사 퀄리티 기준과 거리가 멀어 이해도 정의의 중심은 아니다. 빗나간 것은 범위(Ji가 받되 넓히거나 좁힘)가 많다.'),
}

# ---------- SVG 조각 ----------
def hbars(items, maxw=420, lab_w=150, row=34, tip=lambda it: '', ref=None):
    """items: [(label, rate, n, sub)] 가로 막대. 막대 끝 4px 둥글게, 바탕선 쪽은 각지게."""
    h = row * len(items) + 28
    W = lab_w + maxw + 120
    s = [f'<svg viewBox="0 0 {W} {h}" role="img" class="chart">']
    for g in (0, .25, .5, .75, 1):
        x = lab_w + g * maxw
        s.append(f'<line x1="{x}" y1="4" x2="{x}" y2="{h-22}" class="grid"/>')
        s.append(f'<text x="{x}" y="{h-6}" class="ax" text-anchor="middle">{int(g*100)}%</text>')
    if ref is not None:
        x = lab_w + ref[0] * maxw
        s.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{h-22}" class="ref"/><text x="{x+4}" y="10" class="ax">{E(ref[1])}</text>')
    for i, (lab, r, n, sub) in enumerate(items):
        y = 8 + i * row
        s.append(f'<text x="{lab_w-8}" y="{y+15}" class="lab" text-anchor="end">{E(lab)}</text>')
        if r is None:
            s.append(f'<text x="{lab_w+4}" y="{y+15}" class="ink2">판정 데이터 없음</text>')
            continue
        w = max(r * maxw, 1)
        s.append(f'<path d="M{lab_w},{y+2} h{w-4} a4,4 0 0 1 4,4 v12 a4,4 0 0 1 -4,4 h{-(w-4)} z" class="bar s1" data-tip="{E(tip((lab, r, n, sub)))}"/>')
        s.append(f'<text x="{lab_w+w+6}" y="{y+15}" class="val">{pct(r)} · n {n}{E(sub)}</text>')
    s.append('</svg>')
    return ''.join(s)


def stack2(a, b, w=160):
    """판정 출처 몫(Ji / Brian) 작은 쌓인 막대. 칸 사이 2px 틈."""
    t = a + b
    if not t:
        return ''
    wa = w * a / t
    s = f'<svg viewBox="0 0 {w+70} 18" class="mini">'
    if a:
        s += f'<rect x="0" y="3" width="{max(wa-1,0)}" height="12" class="s1" data-tip="Ji 판정 {a}"/>'
    if b:
        s += f'<rect x="{wa+1 if a else 0}" y="3" width="{w-wa-(1 if a else 0)}" height="12" class="s2" data-tip="Brian 판정 {b}"/>'
    s += f'<text x="{w+6}" y="14" class="ax">Ji {a} / Brian {b}</text></svg>'
    return s


def trend():
    cum = O['cum']; N = len(cum)
    W, H, L, T, B = 760, 300, 46, 34, 40
    pw, ph = W - L - 16, H - T - B
    lo, hi = .4, 1.0
    X = lambda i: L + (i - 1) / (N - 1) * pw
    Y = lambda r: T + (hi - r) / (hi - lo) * ph
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" class="chart">']
    for g in (.4, .5, .6, .7, .8, .9, 1.0):
        s.append(f'<line x1="{L}" y1="{Y(g)}" x2="{L+pw}" y2="{Y(g)}" class="grid"/><text x="{L-6}" y="{Y(g)+4}" class="ax" text-anchor="end">{int(g*100)}%</text>')
    # 구간 경계와 구간 적중률
    segs = []
    for g in SEG:
        idx = [c['i'] for c in cum if c['seg'] == g]
        if idx:
            segs.append((g, min(idx), max(idx)))
    short = {'12-04 outline grilling': '12-04 outline', '12-05 production 검토': '12-05 검토', '12-05 production 후속': '12-05 후속',
             '대사 퀄리티 R1-35': '대사 퀄리티 R1-35', 'Brian 설계 R36-46': 'R36-46', '판정 검토 R47-48': 'R47-48 예측'}
    for k, (g, a, b) in enumerate(segs):
        r = O['seg'][g]['rate']
        x1, x2 = X(a), X(b) if b > a else X(a) + 2
        if k:
            s.append(f'<line x1="{x1-1}" y1="{T}" x2="{x1-1}" y2="{T+ph}" class="base"/>')
        s.append(f'<line x1="{x1+2}" y1="{Y(r)}" x2="{x2-2}" y2="{Y(r)}" class="segline" data-tip="{E(g)}: 구간 적중률 {pct(r)} (n {O["seg"][g]["n"]})"/>')
        ty = T - 8 - (k % 2) * 12
        s.append(f'<text x="{(x1+x2)/2}" y="{ty+ (12 if k%2==0 else 0)}" class="ax" text-anchor="middle">{E(short.get(g, g))}</text>')
    d = ' '.join(('M' if j == 0 else 'L') + f'{X(c["i"]):.1f},{Y(c["rate"]):.1f}' for j, c in enumerate(cum))
    s.append(f'<path d="{d}" class="line s1l"/>')
    last = cum[-1]
    s.append(f'<circle cx="{X(last["i"])}" cy="{Y(last["rate"])}" r="4.5" class="dot s1"/>')
    s.append(f'<text x="{X(last["i"])-6}" y="{Y(last["rate"])-10}" class="val" text-anchor="end">누적 {pct(last["rate"])}</text>')
    # 호버 띠
    step = max(1, N // 60)
    for c in cum[::step]:
        s.append(f'<rect x="{X(c["i"])-pw/N*step/2}" y="{T}" width="{pw/N*step}" height="{ph}" class="hit" data-tip="{c["i"]}번째 셈 사례 {E(c["id"])} ({E(c["seg"])}): 누적 {pct(c["rate"])}"/>')
    s.append(f'<text x="{L+pw/2}" y="{H-8}" class="ax" text-anchor="middle">세는 사례 순서(날짜순, 1 ~ {N})</text>')
    s.append('</svg>')
    return ''.join(s)


def heat_cls(r):
    if r is None: return 'h-none'
    if r < .5: return 'h0'
    if r < .65: return 'h1'
    if r < .8: return 'h2'
    if r < .9: return 'h3'
    return 'h4'


def heatmap():
    t = ['<div class="scroll"><table class="heat"><thead><tr><th>step \\ 범주</th>']
    t += [f'<th>{E(c)}</th>' for c in CATS] + ['<th>step 합</th></tr></thead><tbody>']
    for s in STEPS:
        t.append(f'<tr><th>{E(s)}</th>')
        for c in CATS:
            x = O['heat'][s][c]
            if not x['n']:
                t.append('<td class="h-none">·</td>'); continue
            t.append(f'<td class="{heat_cls(x["rate"])}" data-tip="{E(s)} × {E(c)}: 맞음 {x["맞음"]}, 부분 {x["부분"]}, 틀림 {x["틀림"]} (Ji 직접 {x["Ji 직접"]}, 보류 {x["보류"]})"><b>{pct(x["rate"],0)}</b><small>n {x["n"]}</small></td>')
        st = sem.tally([r for r in O['_rows'] if r['step'] == s and r['누구'] != 'Brian 예측'])
        t.append(f'<td class="tot">{pct(st["rate"],0)}<small>n {st["n"]}</small></td></tr>')
    t.append('<tr><th>범주 합</th>')
    for c in CATS:
        x = O['cat'][c]
        t.append(f'<td class="tot">{pct(x["rate"],0)}<small>n {x["n"]}</small></td>')
    t.append('<td></td></tr></tbody></table></div>')
    return ''.join(t)


DIRS = ['해석', '범위', '세게', '무르게']
def missbars():
    W, L, row = 700, 120, 34
    rows = [w for w in WHO if sum(O['miss'][w].values())]
    H = row * len(rows) + 10
    mx = max(sum(v for k, v in O['miss'][w].items() if k in DIRS) for w in rows)
    sc = (W - L - 60) / mx
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" class="chart">']
    for i, w in enumerate(rows):
        y = 6 + i * row; x = L
        s.append(f'<text x="{L-8}" y="{y+15}" class="lab" text-anchor="end">{E(w)}</text>')
        for k, d in enumerate(DIRS):
            v = O['miss'][w].get(d, 0)
            if not v: continue
            ww = v * sc
            s.append(f'<rect x="{x}" y="{y+2}" width="{max(ww-2,1)}" height="20" class="s{k+1}" data-tip="{E(w)} {d}: {v}"/>')
            if ww > 22:
                s.append(f'<text x="{x+ww/2-1}" y="{y+16}" class="inbar" text-anchor="middle">{v}</text>')
            x += ww
        tot = sum(O['miss'][w].get(d, 0) for d in DIRS)
        s.append(f'<text x="{x+6}" y="{y+16}" class="val">{tot}</text>')
    s.append('</svg>')
    leg = ''.join(f'<span class="key"><i class="sw s{k+1}"></i>{d}</span>' for k, d in enumerate(DIRS))
    return f'<div class="legend">{leg}</div>' + ''.join(s)


def rangechart():
    labs = [('통합', '통합'), ('기준', '기준만'), ('outline', 'outline step'), ('대사', '대사 step')]
    W, L, row = 700, 120, 36
    H = row * len(labs) + 30
    lo, hi = .5, .9
    X = lambda r: L + (r - lo) / (hi - lo) * (W - L - 90)
    s = [f'<svg viewBox="0 0 {W} {H}" role="img" class="chart">']
    for g in (.5, .6, .7, .8, .9):
        s.append(f'<line x1="{X(g)}" y1="4" x2="{X(g)}" y2="{H-22}" class="grid"/><text x="{X(g)}" y="{H-6}" class="ax" text-anchor="middle">{int(g*100)}%</text>')
    for i, (k, lab) in enumerate(labs):
        d = O['range'][k]; y = 14 + i * row
        a, b = d['전부']
        s.append(f'<text x="{L-8}" y="{y+5}" class="lab" text-anchor="end">{E(lab)}</text>')
        s.append(f'<line x1="{X(a)}" y1="{y}" x2="{X(b)}" y2="{y}" class="rng" data-tip="{E(lab)}: 열린 질문이 다 정해지면 {pct(a)} ~ {pct(b)}"/>')
        s.append(f'<line x1="{X(a)}" y1="{y-6}" x2="{X(a)}" y2="{y+6}" class="rngcap"/><line x1="{X(b)}" y1="{y-6}" x2="{X(b)}" y2="{y+6}" class="rngcap"/>')
        s.append(f'<circle cx="{X(d["base"])}" cy="{y}" r="5" class="dot s1" data-tip="{E(lab)} 지금 {pct(d["base"])}"/>')
        s.append(f'<text x="{X(b)+8}" y="{y+4}" class="val">{pct(a)} ~ {pct(b)}</text>')
    s.append('</svg>')
    return ''.join(s)

# ---------- 본문 ----------
P = O['who']['Brian 예측']; R = O['brian_rec_36_45']; OLD = O['who']['옛 agent']
weak = sorted([(c, O['cat'][c]) for c in CATS if O['cat'][c]['n']], key=lambda x: x[1]['rate'])
cnt_rows = A['n']
ji_share = O['src']['Ji'] / cnt_rows
jionly = O['ji_only']
jinp = sem.tally([r for r in O['_rows'] if r['판정출처'] == 'Ji' and r['누구'] != 'Brian 예측'])
spread = [O['cat'][c]['rate'] for c in CATS if O['cat'][c]['n']]
dae = ST['대사']; out_ = ST['outline']
cw = O['cat']['처음부터 쓰는 영어']; an = O['cat']['안내']

step_items = [(s, ST[s]['rate'], ST[s]['n'], ' (표본 적음)' if ST[s]['n'] < 10 else '') for s in STEPS]
step_rows = ''.join(
    f'<tr><td>{E(s)}{few(ST[s]["n"])}</td><td>{pct(ST[s]["rate"])}</td><td>{ST[s]["n"]}</td><td>{ST[s]["맞음"]}</td><td>{ST[s]["부분"]}</td><td>{ST[s]["틀림"]}</td><td>{ST[s]["Ji 직접"]}</td><td>{ST[s]["보류"]}</td><td>{stack2(ST[s]["ji_src"], ST[s]["brian_src"])}</td>'
    f'<td>{" · ".join(f"{w} {pct(ST[s]["who"][w]["rate"],0)}({ST[s]["who"][w]["n"]})" for w in WHO if ST[s]["who"][w]["n"])}</td></tr>' for s in STEPS)

layer_items = [(w, O['who'][w]['rate'], O['who'][w]['n'], '') for w in WHO] + [('통합', A['rate'], A['n'], '')]
layer_rows = ''.join(f'<tr><td>{E(w)}</td><td>{pct(t["rate"])}</td><td>{t["n"]}</td><td>{t["맞음"]}</td><td>{t["부분"]}</td><td>{t["틀림"]}</td><td>{t["Ji 직접"]}</td><td>{t["보류"]}</td></tr>' for w, t in list(O['who'].items()) + [('통합', A)])

seg_rows = ''.join(f'<tr><td>{E(g)}</td><td>{pct(O["seg"][g]["rate"])}</td><td>{O["seg"][g]["n"]}</td></tr>' for g in SEG)

cards = []
for c in CATS:
    k = CARD[c]; t = O['cat'][c]; tg = O['cat_gijun'][c]; tp = O['cat_pred'][c]
    dist = ' · '.join(f'{d} {v}' for d, v in sorted(O['miss_cat_old'].get(c, {}).items(), key=lambda x: -x[1]))
    pred = f'<br>Brian 예측(따로 셈): {pct(tp["rate"])} · n {tp["n"]}{few(tp["n"])}' if tp['n'] else ''
    cards.append(f'''<article class="card"><header><h3>{E(c)}</h3><span class="judge">이해도 판정: {E(k["judge"])}</span></header>
<p class="test">판별 질문: {E(k["q"])}</p>
<dl><dt>원리 한 줄</dt><dd>{E(k["p"])}</dd>
<dt>근거 사례</dt><dd>{E(k["cases"])}</dd>
<dt>적중 기록</dt><dd>{pct(t["rate"])} · n {t["n"]}{few(t["n"])} (맞음 {t["맞음"]}, 부분 {t["부분"]}, 틀림 {t["틀림"]}, Ji 직접 {t["Ji 직접"]}, 보류 {t["보류"]})<br>그 가운데 종류 "기준": {pct(tg["rate"])} · n {tg["n"]}{pred}<br>옛 agent가 빗나간 방향: {E(dist) or "없음"}</dd>
<dt>빈 곳: 질문으로 닫을 것</dt><dd>{E(k["ask"])}</dd>
<dt>빈 곳: 써 봐야 보이는 것</dt><dd>{E(k["write"])}</dd>
<dt>판정 근거</dt><dd>{E(k["why"])}</dd></dl></article>''')

rg = O['range']
range_rows = ''.join(
    f'<tr><td>{E(lab)}</td><td>{pct(rg[k]["base"])}</td>' + ''.join(f'<td>{pct(rg[k][q][0])} ~ {pct(rg[k][q][1])}</td>' for q in ['Ji더함', 'R46Q1', '원리다', 'R1Q2', '전부']) + '</tr>'
    for k, lab in [('통합', '통합'), ('기준', '기준만'), ('outline', 'outline step'), ('대사', '대사 step')])

case_rows = ''.join(
    '<tr>' + ''.join(f'<td>{E(str(r[k]))}</td>' for k in ['순서', 'id', '날짜', '누구', 'step', '범주', '종류', '판정어', '판정출처', '빗나간방향', '열린질문', '근거', '메모']) + '</tr>'
    for r in O['_rows'])

ESS = ('본질 점검: 문제 = Ji의 퀄리티 기준(특히 대사)을 Brian이 지금 어디까지 알고 어디가 비었는지 보여서, Ji가 이해도를 올릴 다음 자리를 정하게 하는 것. '
       '핵심 전제 = 지난 grilling 추천의 적중률이 그 이해의 출발점을 보여 준다, 출처 = Ji 결정(R36 Q4, R37 Q2). '
       f'따진 결과 = 바꿈: 통합({pct(A["rate"])})과 기준만({pct(G["rate"])})은 거의 같지만, 범주별로는 {pct(min(spread))}에서 {pct(max(spread))}까지 벌어지고 대사 step은 {pct(dae["rate"])}다. 통합 하나는 이 차이를 가린다. 또 센 사례의 {pct(1-ji_share,0)}가 Brian 판정(Ji 확인 전)이다. 그래서 통합 옆에 step과 범주를 두고, 이해도는 범주 판정으로 읽게 했다.')

doc = f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brian 이해도 현황 A-1 1판 (2026-12-11)</title>
<style>
:root{{--page:#f9f9f9;--surface:#ffffff;--ink:#191919;--ink2:#666666;--grid:#e7e7e7;--base:#c2c2c2;
--s1:#257de0;--s2:#f47230;--s3:#00b894;--s4:#f2a600;
--h0:#cce3fd;--h1:#84b9f3;--h2:#338ced;--h3:#1b64be;--h4:#0e3d7e;--ht0:#191919;--ht1:#191919;--ht2:#ffffff;--ht3:#ffffff;--ht4:#ffffff;}}
@media (prefers-color-scheme: dark){{:root:where(:not([data-theme="light"])){{color-scheme:dark;--page:#0b0b0b;--surface:#191919;--ink:#efefef;--ink2:#9c9c9c;--grid:#303030;--base:#474747;
--s1:#338ced;--s2:#e76624;--s3:#00a888;--s4:#d28e05;--h0:#0e3d7e;--h1:#1757ac;--h2:#2370cd;--h3:#519ced;--h4:#9dc8f7;--ht0:#efefef;--ht1:#efefef;--ht2:#ffffff;--ht3:#191919;--ht4:#191919;}}}}
:root[data-theme="dark"]{{color-scheme:dark;--page:#0b0b0b;--surface:#191919;--ink:#efefef;--ink2:#9c9c9c;--grid:#303030;--base:#474747;
--s1:#338ced;--s2:#e76624;--s3:#00a888;--s4:#d28e05;--h0:#0e3d7e;--h1:#1757ac;--h2:#2370cd;--h3:#519ced;--h4:#9dc8f7;--ht0:#efefef;--ht1:#efefef;--ht2:#ffffff;--ht3:#191919;--ht4:#191919;}}
body{{margin:0;background:var(--page);color:var(--ink);font:15px/1.6 "Malgun Gothic","Apple SD Gothic Neo",system-ui,sans-serif}}
main{{max-width:980px;margin:0 auto;padding:24px 18px 80px}}
section{{background:var(--surface);border:1px solid var(--grid);border-radius:10px;padding:18px 20px;margin:18px 0}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:18px;margin:0 0 10px}} h3{{font-size:16px;margin:0}}
.sub,.ink2,small{{color:var(--ink2)}} .note{{font-size:13px;color:var(--ink2)}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin:12px 0}}
.tile{{border:1px solid var(--grid);border-radius:8px;padding:10px 12px}} .tile b{{font-size:28px;display:block}} .tile span{{font-size:13px;color:var(--ink2)}}
.ess{{font-size:13px;border-left:3px solid var(--base);padding:6px 10px;margin-top:10px}}
table{{border-collapse:collapse;width:100%;font-size:13px}} th,td{{border-bottom:1px solid var(--grid);padding:5px 6px;text-align:left;vertical-align:top}}
.scroll{{overflow-x:auto}}
.chart{{width:100%;height:auto;display:block;margin:6px 0}} .mini{{width:230px;height:18px}}
.grid{{stroke:var(--grid);stroke-width:1}} .base{{stroke:var(--base);stroke-width:1}} .ref{{stroke:var(--ink2);stroke-width:1;stroke-dasharray:3 3}}
.ax{{font-size:11px;fill:var(--ink2)}} .lab{{font-size:13px;fill:var(--ink)}} .val{{font-size:12px;fill:var(--ink)}} .inbar{{font-size:11px;fill:#ffffff}}
.s1{{fill:var(--s1)}} .s2{{fill:var(--s2)}} .s3{{fill:var(--s3)}} .s4{{fill:var(--s4)}}
.line{{fill:none;stroke-width:2}} .s1l{{stroke:var(--s1)}} .segline{{stroke:var(--s2);stroke-width:3}} .dot{{stroke:var(--surface);stroke-width:2}}
.rng{{stroke:var(--ink2);stroke-width:2}} .rngcap{{stroke:var(--ink2);stroke-width:1.5}}
.hit{{fill:transparent}} .hit:hover{{fill:var(--grid);opacity:.5}} [data-tip]:hover{{opacity:.85}}
.legend{{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;margin:4px 0}} .key{{display:inline-flex;align-items:center;gap:5px}}
.sw{{display:inline-block;width:12px;height:12px;border-radius:2px}} .sw.s1{{background:var(--s1)}} .sw.s2{{background:var(--s2)}} .sw.s3{{background:var(--s3)}} .sw.s4{{background:var(--s4)}}
.sw.ln{{height:2px;background:var(--s1)}} .sw.sg{{height:3px;background:var(--s2)}}
.tag{{font-size:11px;border:1px solid var(--base);border-radius:4px;padding:0 4px;color:var(--ink2);margin-left:4px;white-space:nowrap}}
.heat td{{text-align:center;min-width:64px;border:2px solid var(--surface)}} .heat td b{{display:block;font-size:14px}} .heat td small{{display:block;font-size:11px;color:inherit;opacity:.85}}
.h0{{background:var(--h0);color:var(--ht0)}} .h1{{background:var(--h1);color:var(--ht1)}} .h2{{background:var(--h2);color:var(--ht2)}} .h3{{background:var(--h3);color:var(--ht3)}} .h4{{background:var(--h4);color:var(--ht4)}}
.h-none{{color:var(--ink2)}} .tot{{color:var(--ink);font-weight:600}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px}}
.card{{border:1px solid var(--grid);border-radius:8px;padding:12px}} .card header{{display:flex;justify-content:space-between;gap:8px;align-items:baseline;flex-wrap:wrap}}
.judge{{font-size:12px;border:1px solid var(--base);border-radius:4px;padding:1px 6px}} .test{{font-size:13px;color:var(--ink2);margin:6px 0}}
dl{{margin:0;font-size:13px}} dt{{font-weight:600;margin-top:6px}} dd{{margin:0}}
blockquote{{margin:6px 0;padding:6px 10px;border-left:3px solid var(--base);font-size:14px}}
ol.q li{{margin-bottom:10px}}
#tip{{position:fixed;pointer-events:none;background:var(--ink);color:var(--surface);font-size:12px;padding:4px 8px;border-radius:4px;display:none;max-width:320px;z-index:9}}
button{{font:inherit;font-size:12px;background:var(--surface);color:var(--ink);border:1px solid var(--base);border-radius:6px;padding:3px 8px;cursor:pointer}}
details summary{{cursor:pointer;font-size:13px;color:var(--ink2);margin-top:8px}}
</style></head><body><main>
<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
<div><h1>Brian 이해도 현황: A-1 출발점 1판</h1><div class="sub">2026-12-11 · Brian · Ji 확인 전. 데이터: <code>02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/판정사례표.csv</code> ({O['rows']}행), 셈: 같은 폴더 <code>판정사례표_셈.py</code></div></div>
<button onclick="var d=document.documentElement;d.dataset.theme=(d.dataset.theme==='dark'?'light':'dark')">밝게/어둡게</button></div>

<section id="s1"><h2>1. 맨 위 요약</h2>
<div class="tiles">
<div class="tile"><span>통합 이해도 (센 사례 전부)</span><b>{pct(A['rate'])}</b><span>n {A['n']} · Ji 판정 {O['src']['Ji']}, Brian 판정 {O['src']['Brian']}</span></div>
<div class="tile"><span>기준 질문만 (작업 방식 뺌)</span><b>{pct(G['rate'])}</b><span>n {G['n']}</span></div>
<div class="tile"><span>대사 step</span><b>{pct(dae['rate'])}</b><span>n {dae['n']}</span></div>
<div class="tile"><span>Brian 예측 (Brian 자신)</span><b>{pct(P['rate'])}</b><span>n {P['n']}</span></div>
</div>
{hbars(step_items, tip=lambda it: f"{it[0]}: {pct(it[1])}, n {it[2]}")}
<p class="note">step별 적중률. 막대 옆은 센 사례 수 n. 레슨 계획과 화면 메모는 n이 10보다 적어 수로 읽지 않는다. conti는 이번 범위 밖이다.</p>
<p><b>가장 약한 곳:</b> 대사의 "처음부터 쓰는 영어"({pct(cw['rate'])}, n {cw['n']}, 표본 적음)와 "안내"({pct(an['rate'])}, n {an['n']}), 그리고 Brian 자신의 예측({pct(P['rate'])}, n {P['n']}, 틀림 {P['틀림']}이 모두 Ji보다 무르게).</p>
<p><b>다음 한 줄:</b> Hangul-1 대사 작업 전에 이 두 범주에서 Ji가 고칠 곳을 Brian이 먼저 예측해 남긴다. 남길 자리는 "brian을 통해"의 뜻이 정해져야 정해진다(10절 Q5).</p>
<p class="ess">{E(ESS)}</p>
</section>

<section id="s2"><h2>2. 잣대</h2>
<p><b>식</b>(Ji 2026-12-11): 적중률 = (맞음 + 0.5 × 부분) / (맞음 + 부분 + 틀림).</p>
<table><thead><tr><th>판정어</th><th>뜻</th><th>셈</th></tr></thead><tbody>
<tr><td>맞음</td><td>추천(예측)이 Ji의 답과 같다. 추천 문장이 파일에 그대로 있으면 Ji 답의 모양과 상관없이 맞음(원리 가)</td><td>1</td></tr>
<tr><td>부분</td><td>방향은 맞았는데 Ji가 범위를 바꿨다(R10 Q5, R9 Q2)</td><td>0.5</td></tr>
<tr><td>틀림</td><td>Ji가 다른 안을 골랐거나, 뒤에 접근을 바꿔 핵심을 뒤집었다(R3 Q1, R8, R9 Q1)</td><td>0</td></tr>
<tr><td>Ji 직접</td><td>Ji가 직접 쓰거나 일부러 설계한 시험(R1 Q4)</td><td>세지 않음</td></tr>
<tr><td>보류</td><td>답이 없거나 같은 대상을 뒤 라운드에서 다시 물음(뒤에서 한 번만 셈)</td><td>세지 않음</td></tr>
</tbody></table>
<p><b>누구의 이해를 재나.</b> 데이터는 층이 넷이고 층마다 재는 사람이 다르다.</p>
<ul>
<li>옛 agent: Brian 전 세션들의 Agent 추천(12-04 outline grilling, 12-05 grilling 둘, 대사 퀄리티 R1~35). n {OLD['n']}. Brian의 이해가 아니라 "그때까지 문서와 Agent가 Ji를 얼마나 맞혔나"다. A-1은 이것을 출발점 재료로 쓴다(R36 Q3 A-1).</li>
<li>Brian 추천: R36~R45 Brian 설계 질문. n {R['n']}.</li>
<li>Brian 예측: R47·R48에서 Ji 판정을 미리 맞힌 것. n {P['n']}. 이해도 정의(예측 적중률)에 가장 가까운 층이다.</li>
<li>메인 세션: R46(메인 세션이 쓴 추천). n {O['who']['메인 세션']['n']}. Brian 적중에서는 빼고 통합에는 넣었다.</li>
</ul>
<p class="note">판정 출처: 센 사례 {cnt_rows}개 중 Ji 판정 {O['src']['Ji']}개, Brian 판정(Ji 확인 전) {O['src']['Brian']}개. Ji 판정만 세면 {pct(jionly['rate'])}(n {jionly['n']})인데, 이 가운데 {P['n']}개는 Brian 예측 행(Ji가 예측을 채점해서 출처가 Ji)이다. 예측 행을 빼면 {pct(jinp['rate'])}(n {jinp['n']})이고, 이것은 애매한 사례를 골라 Ji 판정을 받은 것이라 낮게 나오는 쪽으로 치우쳐 있다. 15_실례집의 문장 판정은 같은 Round Q를 문장 단위로 나눈 것이라 겹쳐 세지 않으려고 행으로 넣지 않았다. 12-05 grilling 둘은 Ji가 따로 말하지 않았고 R37 Q2 입력 목록에 있어 넣었다(Brian 해석). 12-04 오전 Hangul-6 outline 피드백은 Ji 결정대로 뺐다.</p>
<details><summary>옛 판정어를 판정어로 바꾼 규칙(Brian 안, R46 Q1 열림)</summary>
<ul class="note"><li>받음 → 맞음. "받음, Ji가 더함"(OK에 Ji가 더함) → 맞음(열린 질문, 다른 판정 부분). 받음(잠정) → 맞음.</li>
<li>부분 → 부분. 틀림 → 틀림.</li>
<li>바꿈: Ji가 추천 밖의 안을 고름 → 틀림. Ji가 자기 문장을 직접 씀 → Ji 직접.</li>
<li>열림: 뒤 라운드에서 다시 물었으면 보류. Ji가 "다시 접근"을 요청했으면 틀림(R48 Q7을 Brian이 넓힘).</li>
<li>답 없음 → 보류. 단 추천 문장이 파일에 그대로 있다고 Ji가 판정한 것은 맞음(R47 Q5).</li>
<li>다른 세션에서 뒤에 뒤집힌 것은 그때 판정을 두고 열린 질문으로만 단다(8절).</li></ul></details>
</section>

<section id="s3"><h2>3. step별 이해도</h2>
<p class="note">step은 질문에 붙은 꼬리표가 없어 Brian이 매겼다(Ji 확인 전). 대사 퀄리티와 바로 닿지 않는 질문(메모리 위치, 파일 이름, 작업 순서)은 "작업 방식"으로 뺐다.</p>
{hbars(step_items, tip=lambda it: f"{it[0]}: {pct(it[1])}, n {it[2]}", ref=(A['rate'], '통합'))}
<div class="legend"><span class="key"><i class="sw s1"></i>Ji 판정</span><span class="key"><i class="sw s2"></i>Brian 판정(Ji 확인 전)</span></div>
<div class="scroll"><table><thead><tr><th>step</th><th>적중률</th><th>n</th><th>맞음</th><th>부분</th><th>틀림</th><th>Ji 직접</th><th>보류</th><th>판정 출처 몫</th><th>누구별</th></tr></thead><tbody>{step_rows}</tbody></table></div>
<p class="note">conti: 이번 범위 밖. 화면 메모는 R12 Q1 하나뿐이다(화면 결정은 대부분 display_guide 쪽 질문으로 아직 없음).</p>
</section>

<section id="s4"><h2>4. 통합 이해도</h2>
<p>통합 = 판정이 난 사례 전부를 한 식으로 센 적중률(Ji 결정 3). 층을 가리지 않고 더했다.</p>
{hbars(layer_items, tip=lambda it: f"{it[0]}: {pct(it[1])}, n {it[2]}")}
<div class="scroll"><table><thead><tr><th>층</th><th>적중률</th><th>n</th><th>맞음</th><th>부분</th><th>틀림</th><th>Ji 직접</th><th>보류</th></tr></thead><tbody>{layer_rows}</tbody></table></div>
<p class="note">Brian 자신의 값: 추천 {pct(R['rate'])}(R36~R45, n {R['n']}), 예측 {pct(P['rate'])}(R47·R48, n {P['n']}). 통합의 {pct(OLD['n']/A['n'],0)}가 옛 agent 층이라 통합은 "Brian의 이해"보다 "지금까지 쌓인 문서와 판정이 Ji를 얼마나 맞혔나"에 가깝다. 종류로 나누면 기준 {pct(G['rate'])}(n {G['n']}), 작업 방식 {pct(O['작업방식종류']['rate'])}(n {O['작업방식종류']['n']})이다.</p>
</section>

<section id="s5"><h2>5. 날짜순으로 쌓은 적중률</h2>
<p class="note">센 사례를 날짜순으로 쌓은 누적 적중률(선)과 세션 구간마다의 적중률(굵은 가로선). 구간마다 질문 종류와 판정하는 사람이 달라서, 이 선은 Brian이 배운 곡선이 아니라 사례 구성이 바뀐 효과가 섞인 선이다. 12-04·12-05 grilling이 대사 퀄리티 세션보다 앞이라 구간이 여섯이다.</p>
<div class="legend"><span class="key"><i class="sw ln"></i>누적 적중률</span><span class="key"><i class="sw sg"></i>구간 적중률</span></div>
{trend()}
<details><summary>표로 보기</summary><table><thead><tr><th>구간</th><th>적중률</th><th>n</th></tr></thead><tbody>{seg_rows}</tbody></table></details>
</section>

<section id="s6"><h2>6. 범주 8개 (A-1의 중심)</h2>
<p class="note">칸 = step × 범주의 적중률과 n. Brian 예측 행은 Ji의 판정을 읽는 일이라 이 표에서 빼고 카드에 따로 적었다. 범주와 종류도 Brian 분류다. 칸에 이의가 있으면 카드의 판별 질문으로 다시 가르면 된다.</p>
<div class="legend"><span class="key"><i class="sw" style="background:var(--h0)"></i>50% 미만</span><span class="key"><i class="sw" style="background:var(--h1)"></i>50~65%</span><span class="key"><i class="sw" style="background:var(--h2)"></i>65~80%</span><span class="key"><i class="sw" style="background:var(--h3)"></i>80~90%</span><span class="key"><i class="sw" style="background:var(--h4)"></i>90% 이상</span><span class="key">· 사례 없음</span></div>
{heatmap()}
<div class="cards" style="margin-top:14px">{''.join(cards)}</div>
</section>

<section id="s7"><h2>7. 빗나간 방향</h2>
<p class="note">틀림과 부분을 방향으로 나눴다(Brian 분류). 해석 = Ji의 의도나 사실을 다르게 읽음. 범위 = 방향은 맞았는데 Ji가 넓히거나 좁힘. 세게 = Ji보다 더 지우거나 규칙·틀을 더 세게 만듦. 무르게 = Ji보다 후하게 매기거나 Ji가 고친 것을 그대로 둠.</p>
{missbars()}
<p>옛 agent는 해석과 범위로, 안내 범주는 세게로, Brian 예측은 거의 다 무르게로 빗나갔다. 대표 사례 셋(Ji 원문):</p>
<blockquote><b>해석, 12-05 R1 Q8</b> (추천: outline_ji를 큰 틀로 잡는 입력 문구)<br>Ji: "outline_ji를 무조건 큰 틀로 잡게 할 게 아님. 난 agent가 outline_ji를 맹목적으로 따르게 할 게 아니라, Ji가 직접 이전에 설계해놨던 outline이라는 점을 알게하고 더 나은 논리가 있다면 내게 제안까지 하게 하고 싶어."</blockquote>
<blockquote><b>세게, 12-04 R4 Q1</b> (추천: 부분을 "다리"로 잇는 원칙)<br>Ji: "지금 하고자 하는 것의 핵심은 부분을 다리로 잇게 하려는 게 아니라 자연스러운 흐름을 agent가 스스로 찾아내서 outline에 적용시킬 수 있게 하는 거야."</blockquote>
<blockquote><b>무르게, R48 Q3</b> (Brian 예측: R3 Q1은 보류)<br>Ji: "틀림으로 기록. 내가 핵심을 뒤집고 그 후 "제대로 쓰인 글이 어떤지"를 알아야 함. 이라면서 R7에서 방향을 바꿨음."</blockquote>
<p class="note">범위의 예: R48 Q1-4, Ji "목록 안 만듦은 맞았고, humanizer를 더한 건 나임. (범위를 바꿈)". 원문 위치: <code>raw/261205_2a65ad16_production_guide_검토할것_grilling.md</code> 51행, <code>raw/261204_6f0f75cc_outline_guide_grilling.md</code> 76행, <code>raw/261211_Brian_R48_Ji답.md</code> 33행·27행.</p>
</section>

<section id="s8"><h2>8. 빈 곳과 열린 것: 수가 움직일 수 있는 폭</h2>
<p class="note">열린 질문이 정해질 때 적중률이 갈 수 있는 가장 낮은 값과 가장 높은 값(점 = 지금). 열린 질문 행 수: OK에 Ji가 더함 {O['open_n']['Ji더함']}, R46 Q1 판정 규칙 {O['open_n']['R46Q1']}, 다른 세션에서 뒤에 뒤집힌 것 {O['open_n']['원리다']}, R1 Q2 {O['open_n']['R1Q2']}. 15 실례집 묶음 수정은 행이 아니라 수를 바꾸지 않는다.</p>
{rangechart()}
<div class="scroll"><table><thead><tr><th></th><th>지금</th><th>OK에 Ji가 더함</th><th>R46 Q1</th><th>뒤에 뒤집힘</th><th>R1 Q2</th><th>전부</th></tr></thead><tbody>{range_rows}</tbody></table></div>
<p class="note">가장 크게 움직이는 것은 "OK에 Ji가 더함"이다. 부분으로 정하면 통합이 {pct(rg['통합']['Ji더함'][0])}까지 내려간다.</p>
</section>

<section id="s9"><h2>9. 잠정 목록과 아직 잴 수 없는 것</h2>
<ul>
<li><b>1-3·1-5 (연관 레슨 맥락, build as we go):</b> 대사가 커리큘럼상 연관 레슨을 reference하는 판단은 판정 사례가 사실상 없다. R33 Q3(앞 레슨 기준, Ji가 연관 레슨으로 바로잡음)과 12-04 R2 Q2(학생 위치 기준, Ji가 크로스 검증을 더함) 둘뿐이다. outline과 대사 step의 "흐름과 논리" 안에서 레슨 사이 흐름은 아직 못 잰다.</li>
<li><b>1-4 (셀프 점검은 Brian, 대사 가이드 v3 확정본 뒤):</b> Brian이 1차 검토에서 고친 기록(revisions/)이 아직 0이라 "Brian이 고친 것" 축은 못 잰다. 지금 수는 모두 "추천과 예측" 축이다.</li>
<li><b>1-6 (대사 agent가 ji_intention을 여는 때, 실행 보류):</b> 대사 agent가 없어 하위 agent의 의도 읽기는 못 잰다. 지금 "의도 읽기" 수는 옛 agent와 Brian 것이다.</li>
<li><b>1-2 (순서 바뀜):</b> A-1이 맨 앞으로 정해졌다(이 보고서). ji판 전 v1 예측은 아직 없다.</li>
</ul>
</section>

<section id="s10"><h2>10. 이해도를 올릴 다음 일과 Ji가 정할 것</h2>
<ol class="q">
<li><b>Q1. A-1 1판을 어떻게 확인할까.</b> 추천: 사례 {O['rows']}행을 다 보지 말고 6절 카드 8개의 원리 한 줄과 이해도 판정만 본다. 이의 있는 칸만 사례로 내려간다. 확인되면 최종판을 <code>baseline/</code>에 둔다. 이유: 행 대부분이 Brian 판정이라 전부 보면 판정 검토 R47·R48을 다시 하는 셈이다.</li>
<li><b>Q2. "OK에 Ji가 더함"은 무엇으로 셀까(지난 보고에서 이어짐).</b> 추천: 맞음. 이유: 추천의 핵심이 그대로 남았고 Ji가 그 위에 더했다(원리 가와 같은 줄). 이 질문이 수를 가장 크게 움직인다(통합 {pct(rg['통합']['Ji더함'][0])} ~ {pct(rg['통합']['Ji더함'][1])}, {O['open_n']['Ji더함']}행).</li>
<li><b>Q3. 다른 세션에서 뒤에 뒤집힌 추천도 틀림으로 셀까(원리 다를 넓힐까).</b> 추천: 넓히지 않는다. 그때의 판정을 두고, Ji가 "접근을 바꿨다"고 직접 판정한 것만 틀림으로 센다. 이유: 12-04 outline 2차 문단 칸, R23 Q4 같은 것은 뒤에 Ji가 새 정보(outline 한 번, Hangul-6 실패)로 바꾼 것이라 그때의 이해를 재는 데 맞지 않는다. 영향 {O['open_n']['원리다']}행.</li>
<li><b>Q4. 이 보고서의 옛 판정어 변환 규칙을 R46 Q1의 답으로 채택할까.</b> 추천: 채택. 영향 {O['open_n']['R46Q1']}행(통합 {pct(rg['통합']['R46Q1'][0])} ~ {pct(rg['통합']['R46Q1'][1])}). 특히 "다시 접근" 요청을 틀림으로 세는 것은 R48 Q7을 Brian이 넓힌 것이라 Ji 확인이 필요하다.</li>
<li><b>Q5. Hangul-1에서 Brian 예측을 어디에 먼저 남길까.</b> 추천: "brian을 통해"(지난 보고 Q1 (1), 답 대기)가 어느 쪽이든, Ji가 대사를 보기 전에 "처음부터 쓰는 영어"와 "안내" 두 범주에서 Ji가 고칠 곳을 예측해 남긴다. 자리는 brian.md 메모리 표대로 <code>patterns.md</code>(판단 패턴과 예측 적중 수)다. <code>revisions/</code>는 고친 기록 자리라 쓰지 않는다. 예측 목록이 길어져 따로 둘 필요가 생기면 그때 Ji에게 묻는다. 이유: 대사 step에서 가장 약하고, 2차 목적 완료 조건 B(맥락 없는 Agent가 처음부터 쓴 레슨)의 중심이며, 지금 예측 {P['n']}개는 모두 판정어 예측이라 대사 내용 예측은 0이다.</li>
</ol>
<p class="ess">본질 점검: 문제 = Ji가 이해도를 올릴 다음 자리를 고르게 하는 것. 핵심 전제 = 약한 범주부터 예측을 쌓으면 이해도가 가장 빨리 오른다, 출처 = R36 Q4(예측 적중률)와 이 보고서의 범주 수. 따진 결과 = 그대로. 단 Q5의 자리는 "brian을 통해"의 답에 달려 있어 그 답을 앞서지 않게 썼다.</p>
</section>

<section><h2>사례 표 전체</h2>
<details><summary>{O['rows']}행 펼치기 (같은 내용이 CSV에 있다)</summary><div class="scroll"><table><thead><tr><th>순서</th><th>id</th><th>날짜</th><th>누구</th><th>step</th><th>범주</th><th>종류</th><th>판정어</th><th>출처</th><th>방향</th><th>열린 질문</th><th>근거</th><th>메모</th></tr></thead><tbody>{case_rows}</tbody></table></div></details>
</section>
</main><div id="tip"></div>
<script>
(function(){{var t=document.getElementById('tip');
document.addEventListener('mousemove',function(e){{var el=e.target.closest?e.target.closest('[data-tip]'):null;
if(!el){{t.style.display='none';return;}}t.textContent=el.getAttribute('data-tip');t.style.display='block';
var x=e.clientX+12,y=e.clientY+12;if(x+330>innerWidth)x=e.clientX-330;t.style.left=x+'px';t.style.top=y+'px';}});}})();
</script></body></html>'''

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(doc)
bad = [ch for ch in ('—', '–') if ch in doc]
print('wrote', OUT, len(doc), 'bytes', '| dash:', bad or '없음')
