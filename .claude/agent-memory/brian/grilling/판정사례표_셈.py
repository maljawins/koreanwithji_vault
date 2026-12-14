# 판정사례표.csv에서 모든 수를 센다. 다른 문서의 합계를 베끼지 않는다(CLAUDE.md §7).
# 쓰는 법: python 판정사례표_셈.py          -> 수를 찍고 확인 기준(anchor)을 검사
#          python 판정사례표_셈.py --json   -> 셈 결과를 JSON으로 찍음(보고서 생성기가 씀)
import csv, io, json, os, sys
from collections import defaultdict, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, '판정사례표.csv')
COUNT = {'맞음', '부분', '틀림'}
STEPS = ['레슨 계획', 'outline', '대사', '화면 메모', '작업 방식']
CATS = ['흐름과 논리', '안내', '영어 다듬기', '처음부터 쓰는 영어', '레슨 구성', '사실과 뜻', '의도 읽기', '문서로 옮기기']
WHO = ['옛 agent', 'Brian 추천', 'Brian 예측', '메인 세션']
SEG = ['12-04 outline grilling', '12-05 production 검토', '12-05 production 후속', '대사 퀄리티 R1-35', 'Brian 설계 R36-46', '판정 검토 R47-48', '세팅 계획 12-12']


def load():
    with open(CSV, encoding='utf-8') as f:
        lines = [l for l in f if not l.startswith('#')]
    rows = list(csv.DictReader(io.StringIO(''.join(lines))))
    for r in rows:
        r['순서'] = int(r['순서'])
        for k in ('step', '범주', '판정어', '누구', '세션'):
            assert r[k], (r['id'], k)
        assert r['step'] in STEPS, r
        assert r['범주'] in CATS, r
        assert r['누구'] in WHO, r
        assert r['세션'] in SEG, r
        assert r['판정어'] in COUNT | {'Ji 직접', '보류'}, r
        keys = [k for k in r['열린질문'].split('|') if k]
        alts = [a for a in r['다른판정'].split('|') if a] if r['다른판정'] else []
        assert len(keys) == len(alts), (r['id'], keys, alts)
        r['_open'] = list(zip(keys, [a.split('/') for a in alts]))
    ids = [r['id'] for r in rows]
    assert len(ids) == len(set(ids)), 'id 겹침'
    return rows


def tally(rows, verdict=lambda r: r['판정어']):
    c = {'맞음': 0, '부분': 0, '틀림': 0, 'Ji 직접': 0, '보류': 0}
    for r in rows:
        c[verdict(r)] += 1
    n = c['맞음'] + c['부분'] + c['틀림']
    rate = (c['맞음'] + 0.5 * c['부분']) / n if n else None
    return dict(c, n=n, rate=rate, rows=len(rows))


def options(r, keys=None):
    """이 행이 가질 수 있는 판정 전부. keys가 있으면 그 열린질문만 연다."""
    opts = {r['판정어']}
    for k, alts in r['_open']:
        if keys is None or k in keys:
            opts.update(alts)
    return opts


def extreme(rows, want, keys=None):
    """열린질문이 정해질 때 적중률이 갈 수 있는 끝(want='min'|'max'). Dinkelbach로 행마다 고른다."""
    choice = {r['id']: r['판정어'] for r in rows}
    val = {'맞음': (1, 1), '부분': (0.5, 1), '틀림': (0, 1), 'Ji 직접': (0, 0), '보류': (0, 0)}
    for _ in range(50):
        t = tally(rows, lambda r: choice[r['id']])
        q = t['rate'] or 0
        changed = False
        for r in rows:
            best = None
            for o in options(r, keys):
                a, d = val[o]
                s = a - q * d
                if best is None or (s < best[0] if want == 'min' else s > best[0]):
                    best = (s, o)
            if best[1] != choice[r['id']] and abs(best[0] - (val[choice[r['id']]][0] - q * val[choice[r['id']]][1])) > 1e-12:
                choice[r['id']] = best[1]
                changed = True
        if not changed:
            break
    return tally(rows, lambda r: choice[r['id']])


def compute():
    rows = load()
    out = OrderedDict()
    out['rows'] = len(rows)
    out['all'] = tally(rows)
    gijun = [r for r in rows if r['종류'] == '기준']
    out['기준'] = tally(gijun)
    out['작업방식종류'] = tally([r for r in rows if r['종류'] == '작업 방식'])
    out['who'] = {w: tally([r for r in rows if r['누구'] == w]) for w in WHO}
    # 이름대로 R36-R45 구간만 센다(2026-12-12: 세팅 구간에도 Brian 추천 행이 생겨 세션으로 좁힘)
    out['brian_rec_36_45'] = tally([r for r in rows if r['누구'] == 'Brian 추천' and r['세션'] == 'Brian 설계 R36-46'])
    out['step'] = {}
    for s in STEPS:
        rs = [r for r in rows if r['step'] == s]
        t = tally(rs)
        cnt = [r for r in rs if r['판정어'] in COUNT]
        t['ji_src'] = sum(1 for r in cnt if r['판정출처'] == 'Ji')
        t['brian_src'] = sum(1 for r in cnt if r['판정출처'] == 'Brian')
        t['who'] = {w: tally([r for r in rs if r['누구'] == w]) for w in WHO}
        out['step'][s] = t
    # 예측 행(Brian 예측)은 Ji의 판정을 읽는 일이라 범주 표에서 따로 본다
    nonpred = [r for r in rows if r['누구'] != 'Brian 예측']
    out['cat'] = {c: tally([r for r in nonpred if r['범주'] == c]) for c in CATS}
    out['cat_pred'] = {c: tally([r for r in rows if r['누구'] == 'Brian 예측' and r['범주'] == c]) for c in CATS}
    out['cat_gijun'] = {c: tally([r for r in nonpred if r['범주'] == c and r['종류'] == '기준']) for c in CATS}
    out['heat'] = {s: {c: tally([r for r in nonpred if r['step'] == s and r['범주'] == c]) for c in CATS} for s in STEPS}
    out['seg'] = {g: tally([r for r in rows if r['세션'] == g]) for g in SEG}
    # 누적 적중률(순서대로)
    cum, m, p, t_ = [], 0, 0, 0
    for r in sorted(rows, key=lambda r: r['순서']):
        v = r['판정어']
        if v in COUNT:
            m += v == '맞음'; p += v == '부분'; t_ += v == '틀림'
            n = m + p + t_
            cum.append({'i': n, 'id': r['id'], 'seg': r['세션'], 'rate': (m + 0.5 * p) / n})
    out['cum'] = cum
    # 빗나간 방향(틀림과 부분)
    miss = [r for r in rows if r['판정어'] in ('틀림', '부분')]
    out['miss'] = {}
    for w in ['옛 agent', 'Brian 추천', 'Brian 예측', '메인 세션']:
        d = defaultdict(int)
        for r in miss:
            if r['누구'] == w:
                d[r['빗나간방향'] or '(없음)'] += 1
        out['miss'][w] = dict(d)
    dcat = defaultdict(lambda: defaultdict(int))
    for r in miss:
        if r['누구'] == '옛 agent':
            dcat[r['범주']][r['빗나간방향'] or '(없음)'] += 1
    out['miss_cat_old'] = {k: dict(v) for k, v in dcat.items()}
    # 판정 출처
    cnt = [r for r in rows if r['판정어'] in COUNT]
    out['src'] = {'Ji': sum(1 for r in cnt if r['판정출처'] == 'Ji'), 'Brian': sum(1 for r in cnt if r['판정출처'] == 'Brian')}
    out['ji_only'] = tally([r for r in rows if r['판정출처'] == 'Ji'])
    # 열린질문이 정해질 때의 폭
    keys = ['R1Q2', 'Ji더함', 'R46Q1', '원리다']
    out['open_n'] = {k: sum(1 for r in rows if any(kk == k for kk, _ in r['_open'])) for k in keys}
    out['range'] = {}
    for label, rs in [('통합', rows), ('기준', gijun), ('대사', [r for r in rows if r['step'] == '대사']), ('outline', [r for r in rows if r['step'] == 'outline'])]:
        d = {'base': tally(rs)['rate']}
        for k in keys:
            d[k] = (extreme(rs, 'min', {k})['rate'], extreme(rs, 'max', {k})['rate'])
        d['전부'] = (extreme(rs, 'min')['rate'], extreme(rs, 'max')['rate'])
        out['range'][label] = d
    out['_rows'] = [{k: v for k, v in r.items() if not k.startswith('_')} for r in rows]
    return out


def check(o):
    """확인 기준. 실패하면 CSV를 고친다(검사를 고치지 않는다)."""
    errs = []
    b = o['brian_rec_36_45']
    # 2026-12-12 메인 세션: 2026-12-11 잠정 결정 답으로 매긴 R45 Q1-B를 보류로 되돌림(decisions.md D-261212-3). 1판은 (16, 1, 5, 3) 75.0%
    if (b['맞음'], b['부분'], b['틀림'], b['보류']) != (15, 1, 5, 4) or round(b['rate'] * 100, 1) != 73.8:
        errs.append(f"Brian 추천 R36-R45 {b}")
    p = o['who']['Brian 예측']
    if (p['맞음'], p['부분'], p['틀림']) != (9, 3, 6) or round(p['rate'] * 100, 1) != 58.3:
        errs.append(f"Brian 예측 {p}")
    old = [r for r in o['_rows'] if r['세션'] == '대사 퀄리티 R1-35']
    if len(old) != 133:
        errs.append(f"R01-R35 행 수 {len(old)} (129 + 나눔 4 = 133이어야)")
    base_q = {r['id'].split('-')[0] + ('' if '-' not in r['id'][3:] else '') for r in old}
    jiq = sorted({r['id'][3:].split('-')[0] for r in old if r['판정출처'] == 'Ji'})
    if len(jiq) != 25:
        errs.append(f"R01-R35 Ji 판정 질문 수 {len(jiq)} (25여야): {jiq}")
    s8 = [r for r in o['_rows'] if r['세션'] == '세팅 계획 12-12']
    if len(s8) != 2:
        errs.append(f"세팅 행 {len(s8)}(2여야)")
    r1q2 = [r for r in old if r['id'] == 'S4-R1Q2'][0]
    if r1q2['판정어'] != '보류' or 'R1Q2' not in r1q2['열린질문']:
        errs.append('R1 Q2가 열림이 아님')
    return errs


if __name__ == '__main__':
    o = compute()
    errs = check(o)
    if '--json' in sys.argv:
        print(json.dumps(o, ensure_ascii=False))
        sys.exit(1 if errs else 0)
    pct = lambda x: '-' if x is None else f"{x*100:.1f}%"
    print('행', o['rows'], '| 통합', pct(o['all']['rate']), 'n', o['all']['n'], '| 기준만', pct(o['기준']['rate']), 'n', o['기준']['n'], '| 작업방식', pct(o['작업방식종류']['rate']), 'n', o['작업방식종류']['n'])
    print('Ji 판정만', pct(o['ji_only']['rate']), 'n', o['ji_only']['n'], '| 출처', o['src'])
    for w, t in o['who'].items():
        print(' 누구', w, pct(t['rate']), {k: t[k] for k in ('맞음', '부분', '틀림', 'Ji 직접', '보류', 'n')})
    for s, t in o['step'].items():
        print(' step', s, pct(t['rate']), 'n', t['n'], '행', t['rows'], 'Ji', t['ji_src'], 'Brian', t['brian_src'], {k: t[k] for k in ('맞음', '부분', '틀림', 'Ji 직접', '보류')})
    for c, t in o['cat'].items():
        print(' 범주', c, pct(t['rate']), 'n', t['n'], '| 기준', pct(o['cat_gijun'][c]['rate']), o['cat_gijun'][c]['n'], '| 예측', pct(o['cat_pred'][c]['rate']), o['cat_pred'][c]['n'])
    for g, t in o['seg'].items():
        print(' 구간', g, pct(t['rate']), 'n', t['n'])
    print('빗나감', json.dumps(o['miss'], ensure_ascii=False))
    print('빗나감 범주(옛)', json.dumps(o['miss_cat_old'], ensure_ascii=False))
    print('열린질문 행', o['open_n'])
    for k, d in o['range'].items():
        print(' 폭', k, {kk: (pct(v) if not isinstance(v, tuple) else f"{pct(v[0])}~{pct(v[1])}") for kk, v in d.items()})
    print('heat')
    for s in STEPS:
        print('  ', s, ' | '.join(f"{c}:{pct(o['heat'][s][c]['rate'])}({o['heat'][s][c]['n']})" for c in CATS if o['heat'][s][c]['n']))
    print('확인 기준:', '통과' if not errs else errs)
    sys.exit(1 if errs else 0)
