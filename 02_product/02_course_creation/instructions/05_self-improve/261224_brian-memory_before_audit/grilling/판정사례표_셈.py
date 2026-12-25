# 판정사례표.csv에서 모든 수를 센다. 다른 문서의 합계를 베끼지 않는다(CLAUDE.md §7).
# 쓰는 법: python 판정사례표_셈.py          -> 수를 찍고 확인 기준(anchor)을 검사
#          python 판정사례표_셈.py --json   -> 셈 결과를 JSON으로 찍음(보고서 생성기가 씀)
#          python 판정사례표_셈.py --lesson Hangul-2 --fate <판정 안이 든 예측 목록.md> --dwight <Dwight판.md> --brian <Brian판.md> [--write]
#              -> 그 레슨의 지표를 셈하고 불변식을 검사한다. --write면 레슨지표표.csv의 그 레슨 행에 이 셈의 칸을 쓴다(다른 칸은 둔다).
#              채택 판, 나단계 판 수와 단계·출처 칸은 출처표.py --write가 같은 행에 쓴다.
# 운명 표(brian_guide B2)는 예측 목록 파일 끝 "판정 안" 절의 마크다운 표다. 머리에 "운명" 칸이 있는 첫 표를 읽는다.
#   읽는 칸: 운명(A~F 한 글자), dwight 의도, Brian 의도(값: "맞음" = 의도 맞음·표현 빗나감 / "다름" = 의도 다름 / 빈칸).
#   행 하나 = dwight판 문장 하나. 문장 나눔은 아래 sentences() 하나로 한다(B2와 셈이 같은 나눔을 써야 불변식 1이 뜻이 있다).
# 2026-12-22(메인 세션, harness 파일정리 4단계): 판 이름 규칙 {L}_draft_v{N}_{담당}_{NN}.md(담당 dwight/brian/ji/ji_edit), 입력은 frontmatter 입력 목록에서 읽고, 문장 셈 전에 frontmatter를 뺀다.
# 2026-12-17(메인 세션, 빌드설계안_단계별출처표_261217 해야 5): 'Ji 수정 회차'를 'ji_session 판 수'로, 단계·출처 칸 아홉, write_metric은 행을 합친다, 짝 문턱을 출처 표와 같은 0.95로.
# 2026-12-14 빌드 5(메인 세션, 역설계 Q4): --lesson 출력에 기준별 표(주석 인용 근거마다 남음 A+D / 고침 B+C+E).
# 2026-12-14 빌드 2(메인 세션, 대사퀄리티 지속개선 grilling Round 13 Q2, 체계설계_최종안 5-4 #1~#6): 확인 기준 구간 좁힘, 칸 셋과 dwight·Hangul-N, 불변식 둘, 레슨 지표.
import csv, io, json, os, re, sys
from difflib import SequenceMatcher
from collections import defaultdict, OrderedDict
from pathlib import Path
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
import importlib.util as _iu
_lcs = _iu.spec_from_file_location('link_check', os.path.join(HERE, '..', '..', '..', '..', '..', '..', '.claude', 'scripts', 'link_check.py'))
LC = _iu.module_from_spec(_lcs); _lcs.loader.exec_module(LC)   # frontmatter 값 읽기(yaml_scalar)는 link_check 한 곳에
CSV = os.path.join(HERE, '판정사례표.csv')
COUNT = {'맞음', '부분', '틀림'}
STEPS = ['레슨 계획', 'outline', '대사', '화면 메모', '작업 방식']
CATS = ['흐름과 논리', '안내', '영어 다듬기', '처음부터 쓰는 영어', '레슨 구성', '사실과 뜻', '의도 읽기', '문서로 옮기기']
WHO = ['옛 agent', 'Brian 추천', 'Brian 예측', '메인 세션', 'dwight']
SHARE = ['Agent 몫', 'Ji 몫', 'Ji 몫(반복)']
MISSED = ['dwight', 'Brian', '둘 다']
LESSON_SEG = re.compile(r'^Hangul-\d+$')
METRICS = os.path.join(HERE, '레슨지표표.csv')
METRIC_COLS = ['레슨', 'Dwight 판', 'Brian 판', '나단계 판 수', 'Agent 몫', 'Ji 몫', '반복 Ji 몫', 'dwight 생존율', 'Brian 수정 수', 'Brian 적중률', 'dwight 의도 적중률', 'Brian 의도 적중률', 'Brian 문장 적중률', 'dwight 자리 적중률', 'Brian 자리 적중률',
               'dwight 유지율(가)', 'dwight 유지율(나)', 'dwight 유지율(다)', 'Brian판 그대로율(가)', 'Brian판 FINAL 그대로율',
               'FINAL agent 문장 그대로', 'FINAL agent 문장을 Ji가 고침', 'FINAL Ji 문장을 agent가 다듬음', 'FINAL Ji 자신의 문장', '비고']
SEG = ['12-04 outline grilling', '12-05 production 검토', '12-05 production 후속', '대사 퀄리티 R1-35', 'Brian 설계 R36-46', '판정 검토 R47-48', '세팅 계획 12-12']

# 판 이름: {L}_draft_v{N}_{담당}_{NN}.md. 담당 = dwight / brian / ji(Ji 혼자) / ji_edit(Ji + 메인 세션). production_guide_v3 §5.
SESSION_WRITER = {'ji': 'Ji', 'ji_edit': '메인'}  # 나단계 판의 담당 -> --session-by 값
SESSION_TAGS = set(SESSION_WRITER)
DRAFT = re.compile(r'^(?P<lesson>.+)_draft_v[1-9]\d*_(?P<tag>dwight|brian|ji_edit|ji)_\d{2}\.md$', re.I)
HANGUL_2_DRAFTS = {
    'Dwight 판': 'Hangul-2_draft_v1_dwight_01.md',
    'Brian 판': 'Hangul-2_draft_v2_brian_01.md',
}
FRONTMATTER = re.compile(r'\A---\n.*?\n---\n', re.S)


def strip_frontmatter(text):
    """판 머리의 frontmatter(작성 기록과 입력 목록)를 뺀다. 학생이 들을 말이 아니다."""
    return FRONTMATTER.sub('', text.replace('\r\n', '\n'), count=1)


def frontmatter_inputs(text):
    """frontmatter 입력 목록의 항목들(문자열). 목록이 없으면 빈 목록."""
    m = FRONTMATTER.match(text.replace('\r\n', '\n'))
    if not m:
        return []
    items, inside = [], False
    for line in m.group(0).splitlines():
        if re.match(r'^입력\s*:', line):
            inside = True
            continue
        if inside:
            if line.startswith('  - '):
                items.append(LC.yaml_scalar(line[4:]))
            else:
                inside = False
    return items


def draft_match(path):
    return DRAFT.fullmatch(Path(path).name)


def draft_tag(path):
    match = draft_match(path)
    return match['tag'].lower() if match else ''


def selected_drafts(lesson, dwight, brian):
    """집계에 쓸 판을 확인하고 지표표에 기록할 파일명을 돌려준다."""
    drafts = {}
    for column, path, tags in (
        ('Dwight 판', dwight, {'dwight'}),
        ('Brian 판', brian, {'brian'}),
    ):
        if not path:
            continue
        name = Path(path).name
        if lesson.casefold() == 'hangul-2' and name.casefold() != HANGUL_2_DRAFTS[column].casefold():
            raise SystemExit(f'Hangul-2 집계는 기존 Claude Code 판만 사용: {HANGUL_2_DRAFTS[column]} ({name} 제외)')
        match = draft_match(name)
        if match and (match['tag'].lower() not in tags or match['lesson'].casefold() != lesson.casefold()):
            raise SystemExit(f'{lesson} {column}과 파일명이 다르다: {name}')
        drafts[column] = name
    return drafts


def require_input(path, contents, expected):
    """frontmatter 입력 목록에 같은 이름의 다른 파일 대신 실제로 사용한 경로가 있어야 한다."""
    expected = Path(expected).resolve()
    for line in frontmatter_inputs(contents):
        for target in re.findall(r'\[[^\]\n]*\]\((<[^>\n]+>|[^)\s\n]+)\)', line):
            source = unquote(target.strip('<>').split('#', 1)[0])
            if source and (Path(path).parent / source).resolve() == expected:
                return
    raise SystemExit(f'{Path(path).name} frontmatter 입력 목록에서 {expected.name}을 찾지 못했다')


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
        assert r['세션'] in SEG or LESSON_SEG.match(r['세션']), r
        for k in ('레슨', '몫', '놓친쪽'):
            r[k] = r.get(k) or ''
        assert r['몫'] in SHARE + [''], r
        assert r['놓친쪽'] in MISSED + [''], r
        if LESSON_SEG.match(r['세션']):
            assert r['레슨'] == r['세션'] and r['몫'], ('레슨 판정 행은 레슨과 몫을 채운다', r['id'])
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
    segs = SEG + sorted({r['세션'] for r in rows if LESSON_SEG.match(r['세션'])}, key=lambda g: int(g.split('-')[1]))
    out['seg'] = {g: tally([r for r in rows if r['세션'] == g]) for g in segs}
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
    for w in WHO:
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
    # 2026-12-14 빌드 2: 레슨 예측 행이 더해져도 깨지지 않게 R47·R48 구간으로 좁힘(체계설계_최종안 5-4 #1)
    p = tally([r for r in o['_rows'] if r['누구'] == 'Brian 예측' and r['세션'] == '판정 검토 R47-48'])
    if (p['맞음'], p['부분'], p['틀림']) != (9, 3, 6) or round(p['rate'] * 100, 1) != 58.3:
        errs.append(f"Brian 예측 R47-R48 {p}")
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


# ---------- 문장 나눔 (Brian 2026-12-14 빌드 2 출처 표와 같은 나눔, 협업보고_2 §5) ----------
def dialogue_lines(text):
    """대사 파일에서 학생이 들을 줄만. frontmatter, HTML 주석, 인용, 제목, 표, 화면 지시, 한국어 메모 줄을 뺀다."""
    text = re.sub(r'<!--.*?-->', '', strip_frontmatter(text), flags=re.S)
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith(('>', '#', '|', '---', '화면지시', '화면 지시')):
            continue
        s = re.sub(r'^\*\*[^*]{1,12}\*\*\s*:\s*', '', s)
        s = re.sub(r'\((화면|Ji 메모|메모)[^)]*\)', '', s)
        eng = len(re.findall(r'[A-Za-z]+', s)); kor = len(re.findall(r'[가-힣]+', s))
        if eng < 3 and kor > 3:
            continue
        out.append(s)
    return out


def is_memo(s):
    """한국어 글자가 영어 글자보다 많으면 Ji의 한국어 메모로 본다(대사 속 한국어는 낱말 몇 개뿐이다)."""
    return len(re.findall(r'[가-힣]', s)) > len(re.findall(r'[A-Za-z]', s))


def norm(s):
    s = s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").replace('\u2018', "'")
    return re.sub(r'\s+', ' ', re.sub(r'\*+', '', s)).strip().lower()


def sentences(text):
    res = []
    for l in dialogue_lines(text):
        for p in re.split(r'(?<=[.!?])["\']?\s+(?=["\'A-Z0-9가-힣])', l):
            p = p.strip()
            if len(re.findall(r'[A-Za-z가-힣]+', p)) >= 2 and not is_memo(p):
                res.append(p)
    return res


def sentence_parts(text):
    """sentences()와 같은 순서로, 문장마다 속한 부분(## 소제목)을 돌려준다."""
    text = re.sub(r'<!--.*?-->', '', strip_frontmatter(text), flags=re.S)
    chunks, cur, name = [], [], '(머리)'
    for line in text.splitlines():
        if line.startswith('## '):
            chunks.append((name, '\n'.join(cur))); cur, name = [], line[3:].strip()
        else:
            cur.append(line)
    chunks.append((name, '\n'.join(cur)))
    return [n for n, c in chunks for _ in sentences(c)]


CITE_RE = re.compile(r'(실례집\s*)?§\s?(\d+(?:-\d+)*)(\s?층\s?\d)?|(V4-\d{3})|(?<![§\d-])(?<!outline )(1-1|1-2|2-1)(?![\d-])|(Hangul-\d+ FINAL)|(기준 [세네] 편)')


NOT_GUIDE = ('outline', '보고', 'production_guide', 'display_guide', 'dwight_guide', 'brian_guide', 'revision_guide', 'self_check', 'CLAUDE', '계획', '지시서', 'humanizer', '프로필', '13', 'ji_intention', '과정_기록', 'grilling')


def cite_keys(comment):
    """주석 하나에서 근거 인용 이름들. 가이드 절(§), 실례집 §, v4 재료 행, 기준 편(1-1·1-2·2-1·Hangul-N FINAL)."""
    keys = set()
    for m in CITE_RE.finditer(comment):
        if m.group(2) and not m.group(1):
            # 가이드가 아닌 문서의 §(outline §4, 보고 §7 등)는 세지 않는다. 바로 앞 낱말로 가른다.
            prev = re.search(r'(\S+)\s*$', comment[max(0, m.start() - 30):m.start()])
            if prev and any(w in prev.group(1) for w in NOT_GUIDE):
                continue
        if m.group(2):
            keys.add(('실례집 §' if m.group(1) else '§') + m.group(2) + (' 층 ' + m.group(3)[-1] if m.group(3) else ''))
        elif m.group(4):
            keys.add(m.group(4))
        else:
            keys.add('기준 편 ' + (m.group(5) or m.group(6)) if (m.group(5) or m.group(6)) else '기준 편(묶어서)')
    return keys


def sentence_cites(text):
    """sentences()와 같은 순서로, 문장마다 그 문단에 붙은 주석의 인용 이름들(빌드 5 Q4, 기준별 표).
    문단 = 빈 줄로 나뉜 덩어리. 문장 없는 문단(주석, 화면 메모)의 주석은 바로 앞 문장 있는 문단에 붙인다.
    shortcut: 문단 주석의 인용을 그 문단 문장 모두에 준다(문장 하나에만 단 주석도 문단 전체로 퍼진다). Hangul-2 협업 보고 때 표가 판단에 쓸 만한지 다시 본다."""
    store = []
    def keep(m):
        store.append(cite_keys(m.group(0)))
        return f'\x00{len(store) - 1}\x00'
    marked = re.sub(r'<!--.*?-->', keep, strip_frontmatter(text), flags=re.S)
    groups = []
    for para in re.split(r'\n\s*\n', marked):
        ids = [int(x) for x in re.findall(r'\x00(\d+)\x00', para)]
        body = re.sub(r'\x00\d+\x00', '', para)
        ss = sentences(body)
        cites = set().union(*[store[i] for i in ids]) if ids else set()
        if ss:
            groups.append([len(ss), cites])
        elif groups:
            groups[-1][1] |= cites
    return [c for n, c in groups for _ in range(n)]


def same(a, b, cut=0.95):
    """짝짓기 문턱. 출처표.py의 유지 문턱과 같다(2026-12-17, 옛 0.9). shortcut: 추정 문턱, Hangul-3 뒤 다시 본다(brian_guide B2). 고른 뒤 손본 문장(0.75)을 놓친 예: 협업보고_2 §5-1."""
    return SequenceMatcher(None, norm(a), norm(b)).ratio() >= cut


# ---------- 레슨 지표 (brian_guide B4, 체계설계_최종안 5-2·5-4 #4·#6) ----------
def fate_rows(md_text):
    """판정 안의 운명 표(머리에 '운명' 칸이 있는 첫 마크다운 표)를 dict 목록으로."""
    lines = md_text.splitlines()
    for i, l in enumerate(lines):
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        if l.strip().startswith('|') and '운명' in cells and i + 1 < len(lines) and set(lines[i + 1].replace('|', '').strip()) <= set('-: '):
            rows = []
            for m in lines[i + 2:]:
                if not m.strip().startswith('|'):
                    break
                v = [c.strip() for c in m.strip().strip('|').split('|')]
                rows.append(dict(zip(cells, v + [''] * (len(cells) - len(v)))))
            return rows
    raise SystemExit('운명 표를 찾지 못함: 머리에 "운명" 칸이 있는 마크다운 표가 없다')


def rate(num, den):
    return None if not den else num / den


def lesson_metrics(lesson, fate_md, dwight_md, rows=None):
    """레슨 지표 한 행과 불변식 결과. 불변식이 깨지면 errs에 적고 행은 쓰지 않는다."""
    rows = load() if rows is None else rows
    fr = fate_rows(fate_md)
    errs = []
    fate = [r.get('운명', '').strip() for r in fr]
    bad = [f for f in fate if f not in list('ABCDEF')]
    if bad:
        errs.append(f'운명 칸 값이 A~F가 아님: {bad}')
    c = {k: fate.count(k) for k in 'ABCDEF'}
    n_sent = len(sentences(dwight_md))
    # 불변식 1: 운명 A~F 합 = dwight판 문장 수
    if sum(c.values()) != n_sent:
        errs.append(f'불변식 1 깨짐: 운명 A~F 합 {sum(c.values())} != dwight판 문장 수 {n_sent}')
    lr = [r for r in rows if r['레슨'] == lesson]
    share = {k: sum(1 for r in lr if r['몫'] == k) for k in SHARE}
    # 불변식 2: Agent 몫 + Ji 몫 = 판정 행 수
    if share['Agent 몫'] + share['Ji 몫'] + share['Ji 몫(반복)'] != len(lr):
        errs.append(f'불변식 2 깨짐: Agent 몫 {share["Agent 몫"]} + Ji 몫 {share["Ji 몫"] + share["Ji 몫(반복)"]} != 판정 행 {len(lr)}')
    ae = c['A'] + c['B'] + c['C'] + c['D'] + c['E']
    pred = tally([r for r in lr if r['누구'] == 'Brian 예측'])
    def intent(col):
        v = [r.get(col, '').strip() for r, f in zip(fr, fate) if f in 'BCDE']
        v = [x for x in v if x]
        return rate(v.count('맞음'), len(v)), [x for x in v if x not in ('맞음', '다름')]
    di, dbad = intent('dwight 의도')
    bi, bbad = intent('Brian 의도')
    if dbad or bbad:
        errs.append(f'의도 칸 값은 맞음/다름/빈칸: {dbad + bbad}')
    # 자리 적중률(Ji 2026-12-14 빌드 4): B~E 행을 자리 칸으로 묶어, 같은 자리에서 두 agent를 똑같이 매긴다.
    # 행 점수 dwight: D=1, B·C·E=0. Brian: C=1, E=0.5, B·D=0. 자리 점수 = 행 평균, 1이면 맞음, 0이면 틀림, 사이면 부분.
    # shortcut: E를 Brian 부분(0.5)으로 센다(판정 안에 Brian 판정어 칸이 없어서), Hangul-2 판정 뒤 다시 본다.
    place = {}
    for r, f in zip(fr, fate):
        k = r.get('자리', '').strip()
        if f in 'BCDE':
            if not k:
                errs.append(f'운명 {f} 행에 자리 칸이 비었다: {r}')
                continue
            place.setdefault(k, []).append(f)
        elif k:
            errs.append(f'운명 {f} 행에는 자리 칸을 비운다: {r}')
    # 조용히 맞은 자리(Ji 2026-12-14): 같은 부분 안에서 이어진 운명 A 문장 묶음 하나 = 자리 하나, 두 agent 모두 맞음.
    parts = sentence_parts(dwight_md)
    if len(parts) != len(fate):
        errs.append(f'부분 나눔 {len(parts)} != 운명 행 {len(fate)}')
        parts = [''] * len(fate)
    quiet, prev = 0, None
    for f, pt in zip(fate, parts):
        if f == 'A' and prev != ('A', pt):
            quiet += 1
        prev = (f, pt) if f == 'A' else None
    def place_rate(score):
        v = [sum(score[x] for x in fs) / len(fs) for fs in place.values()] + [1] * quiet
        if not v:
            return None
        return sum(1 if s == 1 else 0 if s == 0 else 0.5 for s in v) / len(v)
    # 맞은 곳 지도: 부분마다 운명 수와 두 agent가 맞은 문장 수(dwight A+D, Brian A+C).
    mp = {}
    for f, pt in zip(fate, parts):
        m = mp.setdefault(pt, {k: 0 for k in 'ABCDEF'})
        if f in m:
            m[f] += 1
    themap = ['| 부분 | A | B | C | D | E | F | dwight 맞음(A+D) | Brian 맞음(A+C) |', '|---|---|---|---|---|---|---|---|---|']
    for pt, m in mp.items():
        themap.append(f"| {pt} | {m['A']} | {m['B']} | {m['C']} | {m['D']} | {m['E']} | {m['F']} | {m['A'] + m['D']} | {m['A'] + m['C']} |")
    dp = place_rate({'B': 0, 'C': 0, 'D': 1, 'E': 0})
    bp = place_rate({'B': 0, 'C': 1, 'D': 0, 'E': 0.5})
    pc = lambda x: '' if x is None else f'{x * 100:.1f}'
    row = {'레슨': lesson, 'Agent 몫': str(share['Agent 몫']),
           'Ji 몫': str(share['Ji 몫'] + share['Ji 몫(반복)']), '반복 Ji 몫': str(share['Ji 몫(반복)']),
           'dwight 생존율': pc(rate(c['A'] + c['D'], ae)), 'Brian 수정 수': str(c['C'] + c['D'] + c['E']),
           'Brian 적중률': pc(pred['rate']), 'dwight 의도 적중률': pc(di), 'Brian 의도 적중률': pc(bi),
           'Brian 문장 적중률': pc(rate(c['A'] + c['C'] + 0.5 * c['E'], ae)),
           'dwight 자리 적중률': pc(dp), 'Brian 자리 적중률': pc(bp),
           '비고': f"운명 A{c['A']} B{c['B']} C{c['C']} D{c['D']} E{c['E']} F{c['F']}, 문장 {n_sent}, 결정 자리 {len(place)}, 조용히 맞은 자리 {quiet}"}
    row['_map'] = '\n'.join(themap)
    # 기준별 표(빌드 5 Q4): 주석이 인용한 근거마다 남음(A+D)과 고침(B+C+E). 조용히 맞은 데이터를 개선 고리에 넣는 길.
    cites = sentence_cites(dwight_md)
    if len(cites) != len(fate):
        row['_cites'] = f'기준별 표 못 냄: 주석 붙임 문장 {len(cites)} != 운명 행 {len(fate)}'
    else:
        tb = {}
        for f, ks in zip(fate, cites):
            if f == 'F':
                continue
            for k in (ks or {'(인용 없음)'}):
                t = tb.setdefault(k, [0, 0])
                t[0 if f in 'AD' else 1] += 1
        out = ['| 근거 | 남음(A+D) | 고침(B+C+E) | 남음 비율 |', '|---|---|---|---|']
        for k, (a, b) in sorted(tb.items(), key=lambda x: (-(x[1][0] + x[1][1]), x[0])):
            out.append(f'| {k} | {a} | {b} | {a / (a + b) * 100:.0f}% |')
        row['_cites'] = '\n'.join(out)
    return row, errs


def write_metric(row, path=METRICS):
    with open(path, encoding='utf-8', newline='') as f:
        lines = f.read().splitlines()
    head = [l for l in lines if l.startswith('#')]
    body = list(csv.DictReader(io.StringIO('\n'.join(l for l in lines if not l.startswith('#')))))
    if body:
        assert list(body[0].keys()) == METRIC_COLS, ('레슨지표표 칸이 다름', list(body[0].keys()))
    old = next((r for r in body if r['레슨'] == row['레슨']), {})
    for col in ('Dwight 판', 'Brian 판'):
        if old.get(col) and row.get(col) and old[col] != row[col]:
            raise SystemExit(f'{row["레슨"]} 지표표의 {col}이 다른 판을 가리킨다: {old[col]} / {row[col]}')
    unknown = [k for k in row if k not in METRIC_COLS]
    assert not unknown, ('레슨지표표에 없는 칸', unknown)
    merged = {k: old.get(k, '') for k in METRIC_COLS}
    merged.update(row)  # 이 셈이 쓰는 칸만 바꾸고 다른 셈(출처표.py)이 쓴 칸은 둔다
    body = [r for r in body if r['레슨'] != row['레슨']] + [merged]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=METRIC_COLS, lineterminator='\n')
    w.writeheader(); w.writerows(body)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(head) + '\n' + buf.getvalue())


def lesson_main(argv):
    def arg(k):
        return argv[argv.index(k) + 1] if k in argv else None
    lesson, fate_p, dw_p, br_p = arg('--lesson'), arg('--fate'), arg('--dwight'), arg('--brian')
    if not (lesson and fate_p and dw_p):
        raise SystemExit('--lesson, --fate, --dwight 가 다 있어야 한다')
    drafts = selected_drafts(lesson, dw_p, br_p)
    if (lesson.casefold() == 'hangul-2' or draft_tag(dw_p)) and not br_p:
        raise SystemExit('출처 표에 적힌 --brian 판을 함께 지정한다')
    rd = lambda p: open(p, encoding='utf-8').read()
    fate_text = rd(fate_p)
    if br_p and (draft_tag(dw_p) or draft_tag(br_p)):
        require_input(br_p, rd(br_p), dw_p)
        require_input(fate_p, fate_text, dw_p)
    row, errs = lesson_metrics(lesson, fate_text, rd(dw_p))
    themap = row.pop('_map')
    cites = row.pop('_cites')
    print(json.dumps(row, ensure_ascii=False))
    print('맞은 곳 지도(협업 보고에 붙인다, brian_guide B3)')
    print(themap)
    print('기준별 표(협업 보고에 붙인다, brian_guide B3. 남음이 몰린 근거는 지킬 것, 고침이 몰린 근거는 v4 재료 후보)')
    print(cites)
    if errs:
        print('멈춤:', errs)
        sys.exit(1)
    if '--write' in argv:
        write_metric({**row, **drafts}, arg('--metrics') or METRICS)
        print('썼음', arg('--metrics') or METRICS)


if __name__ == '__main__':
    if '--lesson' in sys.argv:
        lesson_main(sys.argv)
        sys.exit(0)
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
