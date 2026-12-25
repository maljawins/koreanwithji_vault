# 출처 표: 가·나·다 단계마다 dwight·Brian(과 메인 세션) 문장이 FINAL까지 어떻게 왔는지 문장 단위로 센다.
# 설계: 02_product/셀프지속개선계획/빌드설계안_단계별출처표_261217.html (Ji 2026-12-16 결정, 2026-12-17 "설계안 전부 Yes").
# 2026-12-17 메인 세션 작성. 셈 방법은 2026-12-16 Hangul-2 시험(scratchpad lineage.py·stages.py)을 옮기되, 단계마다 짝을 하나씩만 준다
#   (시험은 여러 문장이 한 문장에 짝지어져 ㄱ→ㅍ, 각·랄→핳, 밥→캌 같은 가짜 고침이 났다. 그래서 dwight 가단계가 19/23/32에서 19/18/37로 바뀜).
#
# 쓰는 법(vault 맨 위에서):
#   python 02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/출처표.py --lesson Hangul-3 \
#       --dwight <dwight판> --brian <Brian판> --ji <ji판> \
#       --session <나단계 첫 판> <나단계 다음 판> ... --session-by 메인 메인 ... \
#       --final <FINAL> [--restore <되살림.json>] [--write]
#   FINAL에서 frontmatter 입력 링크를 따라 찾은 판만 차례로 넣는다. Hangul-2는 기존 Claude Code v1_dwight_01·v2_brian_01만 집계한다.
#   --session-by: 나단계 판마다 쓴 이(메인 / Ji). 담당 ji_edit 판은 메인, ji 판은 Ji다. 기존 --ji-session 명령도 실행된다.
#   --restore: agent가 읽은 뒤 Ji가 고친 판을 그때 모양으로 되살리는 명세(JSON, 줄 번호는 frontmatter를 포함해 1부터 센다). 원본 파일은 고치지 않는다.
#   --write: 레슨 폴더 self-check/{YYMMDD}_{L}_출처표.md를 쓰고 레슨지표표.csv의 그 레슨 행에 출처 칸을 쓴다.
#   2026-12-22(메인 세션, harness 파일정리 4단계): 새 판 이름 규칙과 frontmatter(작성담당, 입력)에 맞춤.
#
# 판정(문턱): 다음 판에서 가장 가까운 문장과의 비슷한 정도가 0.95 이상이면 유지, 0.6 이상이면 고침, 그 아래면 빠짐.
#   앞 단계에서 빠진 문장은 "-". 유지·고침이면 다음 단계는 그 문장의 지금 모양으로 따라간다.
#   shortcut: 0.95와 0.6은 추정 문턱, Hangul-3 뒤 다시 본다(Ji OK 2026-12-16).
#   같은 제목·소제목에서 짝을 찾는다. 단계별 경로는 각 문장을 한 번만 연결하고, FINAL 출처는 판별 가장 가까운 문장을 본다.
#   --session-by는 파일명의 담당(ji -> Ji, ji_edit -> 메인)과 frontmatter 작성담당(Ji -> Ji, 세션 -> 메인)에 맞아야 한다.
# 운명 후보(3절): FINAL 기준으로 dwight 문장마다 A~E를 찍는다(brian_guide B2 운명 표). F(Ji 몫), 자리, 의도는 Brian이 B2에서 매긴다.
# 자체 확인: 단계마다 유지 + 고침 + 빠짐 + "-" = 따라간 문장 수, 단계 k의 유지 + 고침 = 단계 k+1에 들어간 수,
#   FINAL 갈래 합 = FINAL 문장 수, 운명 후보 합 = dwight 문장 수. 어긋나면 멈춘다.
import argparse, csv, io, json, os, re, sys
from collections import Counter, OrderedDict
from datetime import date
from difflib import SequenceMatcher
from typing import NamedTuple

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib.util
_spec = importlib.util.spec_from_file_location('sem', os.path.join(HERE, '판정사례표_셈.py'))
S = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(S)

SAME, NEAR = 0.95, 0.6
VAULT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', '..', '..'))


class Sentence(NamedTuple):
    text: str
    section: tuple[str, ...]


def section_sentences(text):
    """원래 문장 번호를 유지하며 각 문장이 속한 제목·소제목을 붙인다."""
    text = S.strip_frontmatter(text)
    cleaned = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    headings = {}
    lines = []
    result = []
    for line in cleaned.splitlines():
        heading = re.match(r'^(#{1,6})\s+(.+?)\s*#*$', line)
        if not heading:
            lines.append(line)
            continue
        result.extend(Sentence(s, tuple(headings.values())) for s in S.sentences('\n'.join(lines)))
        lines.clear()
        level = len(heading[1])
        headings = {k: v for k, v in headings.items() if k < level}
        title = S.norm(heading[2])
        ordinal = re.match(r'^(\d+)[.)]\s+', title)
        headings[level] = ordinal[1] if ordinal else title
    result.extend(Sentence(s, tuple(headings.values())) for s in S.sentences('\n'.join(lines)))
    assert [sentence.text for sentence in result] == S.sentences(text), '제목을 붙이는 중 원래 문장 번호가 달라졌다'
    return result


def sim(a, b):
    if a.section != b.section:
        return 0.0
    return SequenceMatcher(None, S.norm(a.text), S.norm(b.text)).ratio()


def best(s, sents):
    options = ((sim(s, b), b) for b in sents if b.section == s.section)
    return max(options, key=lambda pair: pair[0], default=(0.0, None))


def mark(r):
    return '유지' if r >= SAME else '고침' if r >= NEAR else '빠짐'


def restore(text, spec, role):
    """되살림 명세대로 그 판을 agent가 읽은 때의 모양으로 되돌린다. 이미 원래 모양이면 멈춘다."""
    sp = spec.get(role)
    if not sp:
        return text, []
    done = []
    lines = text.split('\n')
    for k, orig in sp.get('lines', {}).items():
        i = int(k) - 1
        if lines[i].strip() == orig.strip():
            raise SystemExit(f'되살림 멈춤: {role} {k}줄이 이미 원래 문장이다(파일이 바뀌었나 확인)')
        if not lines[i].strip():
            raise SystemExit(f'되살림 멈춤: {role} {k}줄이 비었다(줄 번호가 밀렸나 확인)')
        lines[i] = orig
        done.append(f'{k}줄')
    text = '\n'.join(lines)
    for now, orig in sp.get('replace', []):
        n = text.count(now)
        if n != 1:
            raise SystemExit(f'되살림 멈춤: {role}에서 "{now[:40]}"가 {n}번 나온다(1번이어야 함)')
        text = text.replace(now, orig)
        done.append(f'"{now[:30]}..." 되돌림')
    return text, done


def assign(curs, ver):
    """한 단계의 짝짓기. 살아 있는 문장(curs: 번호 -> 지금 모양)마다 다음 판의 문장 하나를 준다.
    비슷한 쌍부터 차례로 짝짓고, 다음 판의 한 문장은 한 번만 준다(한 문장에 두 경로가 닿지 않게).
    shortcut: Ji가 두 문장을 하나로 합치면 하나만 이어지고 다른 하나는 빠짐으로 센다, Hangul-3 뒤 다시 본다."""
    pairs = sorted(((sim(c, v), i, j) for i, c in curs.items() for j, v in enumerate(ver)
                    if c.section == v.section), reverse=True)
    got, used = {}, set()
    for r, i, j in pairs:
        if i in got or j in used or r < NEAR:
            continue
        got[i] = (r, ver[j]); used.add(j)
    return {i: got.get(i, (0.0, '')) for i in curs}


def track(src, chain):
    """문장마다 단계별 표시와 단계마다의 모양. chain = [(단계 이름, 문장 목록)]."""
    cur = dict(enumerate(src))
    marks = {i: [] for i in cur}; forms = {i: [] for i in cur}
    for _, ver in chain:
        got = assign(cur, ver)
        for i in marks:
            if i not in cur:
                marks[i].append('-'); forms[i].append(''); continue
            r, b = got[i]
            m = mark(r)
            marks[i].append(m)
            forms[i].append('' if m == '빠짐' else b)
        cur = {i: got[i][1] for i in cur if mark(got[i][0]) != '빠짐'}
    return [(s, marks[i], forms[i]) for i, s in enumerate(src)]


def stage_counts(rows, names):
    per = OrderedDict((n, Counter()) for n in names)
    for _, marks, _ in rows:
        for n, m in zip(names, marks):
            per[n][m] += 1
    return per


def check_chain(label, per, n_src, errs):
    alive = n_src
    for n, c in per.items():
        tot = c['유지'] + c['고침'] + c['빠짐'] + c['-']
        if tot != n_src:
            errs.append(f'{label} {n}: 유지+고침+빠짐+"-" {tot} != {n_src}')
        if c['유지'] + c['고침'] + c['빠짐'] != alive:
            errs.append(f'{label} {n}: 들어온 수 {c["유지"] + c["고침"] + c["빠짐"]} != 앞 단계에서 남은 수 {alive}')
        alive = c['유지'] + c['고침']


def final_source(final, versions):
    """FINAL 문장마다 출처 갈래. versions = [(이름, 쓴 이, 문장 목록)] 판 차례. 쓴 이: dwight / Brian / 메인 / Ji."""
    rows = []
    for s in final:
        bs = [(n, a, *best(s, ss)) for n, a, ss in versions]
        k = next((j for j, (_, _, r, _) in enumerate(bs) if r >= SAME), None)
        polish = ''
        if k is None:  # 기존 네 갈래 집계는 직전 판에 배정한다. 이 경우 작성자는 확인할 수 없다.
            k = len(bs) - 1; polish = ' (출처 미확인, 직전 판에 임시 배정)'
        n, a, r, _ = bs[k]
        if a != 'Ji':
            cat = f'{NAME[a]} 문장 그대로'
            if k > 0:
                pb = max(bs[:k], key=lambda x: x[2])
                if pb[1] == 'Ji' and pb[2] >= NEAR:
                    cat = f'Ji 문장을 {WHO[a]} 다듬음'
        else:
            prev = [(bn, ba, br) for bn, ba, br, _ in bs[:k] if ba != 'Ji']
            bn, ba, br = max(prev, key=lambda x: x[2]) if prev else ('', '', 0)
            cat = f'{NAME[ba]} 문장을 Ji가 골라 고침' if br >= NEAR else 'Ji 자신의 문장'
        path = ' → '.join(f'{n} {r:.2f}' for n, _, r, _ in bs)
        rows.append((s, cat, polish, path))
    return rows


NAME = {'dwight': 'dwight', 'Brian': 'Brian', '메인': '메인 세션'}
WHO = {'dwight': 'dwight가', 'Brian': 'Brian이', '메인': '메인 세션이'}
FOUR = OrderedDict([('agent 문장 그대로', lambda c: c.endswith(' 그대로')),
                    ('agent 문장을 Ji가 고침', lambda c: 'Ji가 골라 고침' in c),
                    ('Ji 문장을 agent가 다듬음', lambda c: c.startswith('Ji 문장을 ')),
                    ('Ji 자신의 문장', lambda c: c == 'Ji 자신의 문장')])


def fate(dw, br_sents, end):
    """FINAL 기준 운명 후보 A~E(brian_guide B2). F는 Brian이 매긴다.
    end = 3절 경로가 닿은 FINAL 모양(빠졌으면 ''). FINAL 전체와 따로 짝짓지 않고 경로를 쓴다:
    한 문장에 판정이 둘 나오지 않게 하려는 것이다(Hangul-2 S45 ㅊ 문장이 FINAL의 ㅎ 문장과 0.97로 잘못 짝지어진 예)."""
    rb, b = best(dw, br_sents)
    keep = bool(end) and sim(dw, end) >= SAME  # FINAL이 dwight 원문 그대로
    if rb >= SAME:  # Brian 안 고침
        return 'A' if keep else 'B'
    if rb < NEAR:  # Brian이 뺌
        return 'C' if not end else 'D' if keep else 'E'
    if end and sim(b, end) >= SAME:  # Brian이 고친 모양이 FINAL
        return 'C'
    return 'D' if keep else 'E'


def kept_rate(src, nxt):
    """판 src의 문장 가운데 nxt에서 그대로(0.95 이상) 쓰인 비율."""
    if not src:
        return None
    return sum(1 for s in src if best(s, nxt)[0] >= SAME) / len(src)


def rel(x):
    """vault 안 경로는 vault 맨 위에서 본 경로로, 밖이면 그대로."""
    if not os.path.exists(x):
        return x
    ab = os.path.abspath(x)
    inside = os.path.normcase(ab).startswith(os.path.normcase(VAULT) + os.sep)
    return os.path.relpath(ab, VAULT).replace(os.sep, '/') if inside else x.replace(os.sep, '/')


def cut(s, n=90):
    s = s.text.replace('|', '/')
    return s if len(s) <= n else s[:n] + '...'


def source_link(path, report_dir):
    absolute = os.path.abspath(path)
    try:
        target = os.path.relpath(absolute, report_dir)
    except ValueError:  # Windows에서 출력이 다른 드라이브에 있는 경우
        target = absolute
    target = target.replace(os.sep, '/')
    return f'[{os.path.basename(path)}](<{target}>)'


def plain_link(path, report_dir):
    """표 안의 판 이름 링크. 경로에 빈칸이 없으면 <>를 쓰지 않는다."""
    link = source_link(path, report_dir)
    return link if ' ' in link.split('](', 1)[1] else link.replace('](<', '](').replace('>)', ')')


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('--lesson', required=True)
    p.add_argument('--dwight', required=True)
    p.add_argument('--brian', required=True)
    p.add_argument('--ji', dest='ji', required=True)  # 가단계: Ji 혼자 고친 판(담당 ji)
    p.add_argument('--session', '--ji-session', dest='session', nargs='*', default=[])
    p.add_argument('--session-by', nargs='*', default=[])
    p.add_argument('--final', required=True)
    p.add_argument('--restore')
    p.add_argument('--write', action='store_true')
    p.add_argument('--out')
    p.add_argument('--metrics')
    a = p.parse_args(argv)
    drafts = S.selected_drafts(a.lesson, a.dwight, a.brian)
    if len(a.session) != len(a.session_by):
        raise SystemExit('--session 판 수와 --session-by 쓴 이 수가 같아야 한다')
    bad = [w for w in a.session_by if w not in ('메인', 'Ji')]
    if bad:
        raise SystemExit(f'--session-by 값은 메인 또는 Ji: {bad}')
    # 레슨 폴더 = FINAL이 든 draft/의 부모. 출처표는 그 레슨의 self-check/에 둔다(production_guide_v3 §5).
    lesson_dir = os.path.dirname(os.path.dirname(os.path.abspath(a.final)))
    out = a.out or os.path.join(lesson_dir, 'self-check', f'{date.today():%y%m%d}_{a.lesson}_출처표.md')
    report_dir = os.path.dirname(os.path.abspath(out))
    rd = lambda x: open(x, encoding='utf-8').read()
    spec = json.loads(rd(a.restore)) if a.restore else {}
    roles = [('dwight', a.dwight, 'dwight'), ('Brian', a.brian, 'Brian'), ('ji판', a.ji, 'Ji')]
    # 기존 되살림 명세와 출처표 재현 명령에서 쓰는 이름.
    roles += [(f'ji_session_{i + 1}', x, w) for i, (x, w) in enumerate(zip(a.session, a.session_by))]
    original = {role: rd(path) for role, path, _ in roles}
    final_text = rd(a.final)
    if S.draft_tag(a.dwight) or S.draft_tag(a.brian):
        for (_, previous, _), (role, path, _) in zip(roles, roles[1:]):
            S.require_input(path, original[role], previous)
        S.require_input(a.final, final_text, roles[-1][1])
    elif any(S.draft_tag(path) for path in a.session):
        # 옛 agent판에서 출발해도 새 세션판부터는 이어진 입력 링크를 확인한다.
        for (_, previous, _), (role, path, _) in zip(roles[2:], roles[3:]):
            if S.draft_tag(previous) or S.draft_tag(path):
                S.require_input(path, original[role], previous)
        S.require_input(a.final, final_text, roles[-1][1])
    texts, restored = {}, {}
    for role, path, w in roles:
        tag = S.draft_tag(path)
        if role.startswith('ji_session') and tag and S.SESSION_WRITER.get(tag) != w:
            raise SystemExit(f'{os.path.basename(path)}의 담당 표시와 --session-by가 다르다')
        fm = S.FRONTMATTER.match(original[role].replace('\r\n', '\n'))
        m = re.search(r'^작성담당:[ \t]*(.+)$', fm.group(0), re.M) if fm else None
        m = re.fullmatch(r'(Ji|세션|subagent)', S.LC.yaml_scalar(m.group(1))) if m else None
        if m and role.startswith('ji_session') and {'Ji': 'Ji', '세션': '메인'}.get(m.group(1)) != w:
            raise SystemExit(f'멈춤: {os.path.basename(path)} frontmatter 작성담당 "{m.group(1)}"와 --session-by "{w}"가 다르다')
        t, done = restore(original[role], spec, role)
        texts[role] = t
        if done:
            restored[role] = done
    sents = {role: section_sentences(texts[role]) for role, _, _ in roles}
    final = section_sentences(final_text)

    stage_names = ['가'] + [f'나-{i + 1}' for i in range(len(a.session))] + ['다']
    chain = [('가', sents['ji판'])] + [(f'나-{i + 1}', sents[f'ji_session_{i + 1}']) for i in range(len(a.session))] + [('다', final)]
    dw = sents['dwight']
    brian_new = [s for s in sents['Brian'] if best(s, dw)[0] < SAME]
    groups = [('dwight', dw, 0), ('Brian 새 문장', brian_new, 0)]
    # 메인 세션이 쓴 ji_session의 새 문장(앞 판에 0.95 이상 짝이 없는 문장)도 그다음 단계부터 따라간다(Ji 2026-12-16 질문 4).
    for i, w in enumerate(a.session_by):
        if w == '메인':
            prev = sents['ji판'] if i == 0 else sents[f'ji_session_{i}']
            new = [s for s in sents[f'ji_session_{i + 1}'] if best(s, prev)[0] < SAME]
            groups.append((f'메인 세션 새 문장(나-{i + 1})', new, i + 2))
    errs = []
    tracked = {}
    for label, src, start in groups:
        rows = track(src, chain[start:])
        per = stage_counts(rows, stage_names[start:])
        check_chain(label, per, len(src), errs)
        tracked[label] = (src, rows, per, start)

    versions = [('dwight', 'dwight', dw), ('Brian', 'Brian', sents['Brian']), ('ji판', 'Ji', sents['ji판'])]
    session_labels = {
        role: plain_link(path, report_dir) if S.draft_tag(path) else role
        for role, path, _ in roles[3:]
    }
    versions += [(session_labels[role], w, sents[role]) for role, _, w in roles[3:]]
    fs = final_source(final, versions)
    cats = Counter(c for _, c, _, _ in fs)
    if sum(cats.values()) != len(final):
        errs.append(f'FINAL 갈래 합 {sum(cats.values())} != FINAL 문장 수 {len(final)}')
    four = OrderedDict((k, sum(v for c, v in cats.items() if f(c))) for k, f in FOUR.items())
    if sum(four.values()) != len(final):
        errs.append(f'네 갈래 합 {sum(four.values())} != FINAL 문장 수 {len(final)}: {dict(cats)}')
    fates = [fate(s, sents['Brian'], forms[-1]) for s, marks, forms in tracked['dwight'][1]]
    fc = Counter(fates)
    if sum(fc.values()) != len(dw):
        errs.append('운명 후보 합 != dwight 문장 수')

    # 판마다 다음 단계에서 그대로 쓰인 비율, FINAL까지 그대로인 비율(2절, Brian 목표 지표 후보)
    order = [('dwight', 'dwight', dw), ('Brian', 'Brian', sents['Brian']), ('ji판', 'Ji', sents['ji판'])]
    order += [(f'ji_session_{i + 1}', w, sents[f'ji_session_{i + 1}']) for i, w in enumerate(a.session_by)]
    nxt = {'dwight': sents['Brian'], 'Brian': sents['ji판']}
    seq = ['ji판'] + [f'ji_session_{i + 1}' for i in range(len(a.session))]
    for i, r in enumerate(seq):
        nxt[r] = sents[seq[i + 1]] if i + 1 < len(seq) else final
    kept = [(n, w, len(ss), kept_rate(ss, nxt[n]), kept_rate(ss, final)) for n, w, ss in order]

    pc = lambda x: '' if x is None else f'{x * 100:.1f}'
    L = []
    L.append(f'# {a.lesson} 출처 표')
    L.append('')
    L.append(f'만든 것: 출처표.py(02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/), {date.today().isoformat()}. 양식: 빌드설계안_단계별출처표_261217 §3(Ji OK 2026-12-16).')
    L.append('읽는 이: Brian(B2 판정 안, B4, B3), dwight(협업 보고 "dwight 몫"이 가리키는 1·3·4절의 dwight 행).')
    L.append('')
    L.append('## 0. 머리')
    L.append('')
    L.append('| 단계 | 판 | 쓴 이 | 문장 수 | 되살림 |')
    L.append('|---|---|---|---|---|')
    stage_of = {'dwight': 'agent판', 'Brian': 'agent판', 'ji판': '가'}
    for i in range(len(a.session)):
        stage_of[f'ji_session_{i + 1}'] = f'나-{i + 1}'
    for role, path, w in roles:
        L.append(f'| {stage_of[role]} | {source_link(path, report_dir)} | {w} | {len(sents[role])} | {", ".join(restored.get(role, [])) or "-"} |')
    L.append(f'| 다 | {source_link(a.final, report_dir)} | Ji 확정, 메인 저장 | {len(final)} | - |')
    L.append('')
    if a.lesson.casefold() == 'hangul-2':
        L.append('- 집계 범위: 기존 Claude Code v1_dwight_01·v2_brian_01의 경로.')
    L.append(f'- 문턱: 유지 {SAME} 이상, 고침 {NEAR} 이상, 그 아래 빠짐. shortcut: 0.95와 0.6은 추정 문턱, Hangul-3 뒤 다시 봄(Ji OK 2026-12-16).')
    L.append('- 같은 제목·소제목(번호가 있으면 같은 번호) 안에서 짝짓는다. Hangul-2 S27의 ㅁ→ㄴ, S45의 ㅊ→ㄹ처럼 다른 설명을 잇는 일을 막는다.')
    L.append('- shortcut: 소제목 사이로 옮긴 문장이나 크게 다시 쓴 문장은 새 문장 또는 빠짐으로 잡힐 수 있다. Brian이 B2에서 원문을 대조하고, Hangul-3 출처표에 다시 적용할 때 확인한다.')
    if a.restore:
        L.append(f'- 되살림 명세: {source_link(a.restore, report_dir)}. agent가 읽은 뒤 Ji가 고친 판을 계산 중에 그때 모양으로 되돌렸다.')
    L.append('- 명령(vault 맨 위에서): `python 02_product/02_course_creation/instructions/05_self-improve/261224_brian-memory_before_audit/grilling/출처표.py ' + ' '.join(map(rel, argv or sys.argv[1:])) + '`')
    L.append('')
    L.append('## 1. 단계 요약 (쓴 이 x 단계)')
    L.append('')
    L.append('칸마다 유지 / 고침 / 빠짐. "-"는 앞 단계에서 이미 빠진 수.')
    L.append('')
    L.append('| 따라간 문장 | 수 | ' + ' | '.join(stage_names) + ' |')
    L.append('|---|---|' + '---|' * len(stage_names))
    for label, (src, rows, per, start) in tracked.items():
        cells = []
        for n in stage_names:
            if n not in per:
                cells.append(''); continue
            c = per[n]
            cells.append(f'{c["유지"]} / {c["고침"]} / {c["빠짐"]}' + (f' (-{c["-"]})' if c['-'] else ''))
        L.append(f'| {label} | {len(src)} | ' + ' | '.join(cells) + ' |')
    L.append('')
    L.append('단계마다 고친 이: ' + ', '.join(['가 = Ji(ji판)', *(f'나-{i + 1} = {w}' for i, w in enumerate(a.session_by)), '다 = Ji 확정']) + '.')
    L.append('')
    L.append('## 2. FINAL 출처')
    L.append('')
    L.append(f'FINAL {len(final)}문장마다, 지금 모양을 처음 쓴 판과 그 바탕. 차례대로 같은 제목·소제목에서 0.95 이상 짝이 처음 나온 판이 출처 후보다.')
    unmatched = sum(bool(note) for _, _, note, _ in fs)
    if unmatched:
        L.append(f'네 갈래 집계에는 어느 판과도 0.95 이상 일치하지 않은 {unmatched}문장이 포함된다. 이 문장들은 계산상 직전 판에 배정하며, 실제 작성자와 채택 여부는 원문을 대조해야 한다(§5 출처 미확인).')
    L.append('')
    L.append('| 네 갈래 | 수 | 비율 | 자세히 |')
    L.append('|---|---|---|---|')
    for k, f in FOUR.items():
        det = ', '.join(f'{c} {v}' for c, v in sorted(cats.items()) if f(c))
        L.append(f'| {k} | {four[k]} | {pc(four[k] / len(final) if final else None)}% | {det} |')
    L.append(f'| 합 | {sum(four.values())} | | FINAL 문장 수 {len(final)} |')
    L.append('')
    L.append('판마다 그대로 쓰인 비율(Brian 목표 지표 후보는 Brian판 줄: Ji가 "그대로" 쓰는 판, Ji 2026-12-16):')
    L.append('')
    L.append('| 판 | 쓴 이 | 문장 수 | 다음 단계에서 그대로 | FINAL까지 그대로 |')
    L.append('|---|---|---|---|---|')
    for n, w, k, r1, r2 in kept:
        L.append(f'| {session_labels.get(n, n)} | {w} | {k} | {pc(r1)}% | {pc(r2)}% |')
    L.append('')
    L.append('## 3. 문장 경로 표')
    L.append('')
    L.append('dwight 문장 한 줄마다 단계 표시와 FINAL 모양. 운명 후보는 FINAL 기준 A~E(brian_guide B2). Brian은 B2에서 이 칸을 받아 F(Ji 몫), 자리, 의도를 더한다.')
    L.append('')
    L.append('| S | 운명 후보 | 원문 | ' + ' | '.join(stage_names) + ' | FINAL 모양 |')
    L.append('|---|---|---|' + '---|' * len(stage_names) + '---|')
    src, rows, per, start = tracked['dwight']
    for i, ((s, marks, forms), f) in enumerate(zip(rows, fates), 1):
        L.append(f'| {i} | {f} | {cut(s)} | ' + ' | '.join(marks) + f' | {cut(forms[-1]) if forms[-1] else "-"} |')
    L.append('')
    L.append(f'운명 후보 수: ' + ', '.join(f'{k} {fc.get(k, 0)}' for k in 'ABCDE') + f' (합 {sum(fc.values())} = dwight 문장 {len(dw)})')
    for label, (src, rows, per, start) in tracked.items():
        if label == 'dwight' or not rows:
            continue
        L.append('')
        L.append(f'### {label}')
        L.append('')
        names = stage_names[start:]
        L.append('| # | 원문 | ' + ' | '.join(names) + ' | FINAL 모양 |')
        L.append('|---|---|' + '---|' * len(names) + '---|')
        for i, (s, marks, forms) in enumerate(rows, 1):
            L.append(f'| {i} | {cut(s)} | ' + ' | '.join(marks) + f' | {cut(forms[-1]) if forms[-1] else "-"} |')
    L.append('')
    L.append('## 4. 고친 짝')
    L.append('')
    L.append('단계마다 "고침"이 난 문장의 전 → 후. 묶음은 따라간 문장의 쓴 이.')
    by = {'가': 'Ji'}
    by.update({f'나-{i + 1}': w for i, w in enumerate(a.session_by)})
    by['다'] = 'Ji 확정'
    for n in stage_names:
        pairs = []
        for label, (src, rows, per, start) in tracked.items():
            names = stage_names[start:]
            if n not in names:
                continue
            j = names.index(n)
            for s, marks, forms in rows:
                if marks[j] == '고침':
                    before = s if j == 0 else forms[j - 1]
                    pairs.append((label, before, forms[j]))
        L.append('')
        L.append(f'### {n} (고친 이: {by[n]}) {len(pairs)}짝')
        if pairs:
            L.append('')
            L.append('| 따라간 문장 | 전 | 후 |')
            L.append('|---|---|---|')
            for label, b4, af in pairs:
                L.append(f'| {label} | {cut(b4, 140)} | {cut(af, 140)} |')
    L.append('')
    L.append('## 5. FINAL 문장별 출처')
    L.append('')
    L.append('| # | 출처 | 판마다 가장 가까운 문장 유사도 | FINAL 문장 |')
    L.append('|---|---|---|---|')
    for i, (s, c, pol, path) in enumerate(fs, 1):
        L.append(f'| {i} | {c}{pol} | {path} | {cut(s, 70)} |')
    L.append('')
    L.append('## 자체 확인')
    L.append('')
    L.append('- 단계마다 유지 + 고침 + 빠짐 + "-" = 따라간 문장 수, 단계 k의 유지 + 고침 = 단계 k+1에 들어간 수: ' + ('맞음' if not errs else '어긋남'))
    L.append(f'- FINAL 네 갈래 합 {sum(four.values())} = FINAL 문장 수 {len(final)}, 운명 후보 합 {sum(fc.values())} = dwight 문장 수 {len(dw)}')
    md = '\n'.join(L) + '\n'

    sys.stdout.reconfigure(encoding='utf-8')
    print(md)
    if errs:
        print('멈춤:', errs)
        sys.exit(1)
    if a.write:
        dpc = lambda n: pc(per_rate(tracked['dwight'][2], n))
        row = {'레슨': a.lesson, **drafts, '나단계 판 수': str(len(a.session)),
               'dwight 유지율(가)': dpc('가'),
               'dwight 유지율(나)': pc(rate_over(tracked['dwight'][2], [n for n in stage_names if n.startswith('나')])),
               'dwight 유지율(다)': dpc('다'),
               'Brian판 그대로율(가)': pc(kept[1][3]), 'Brian판 FINAL 그대로율': pc(kept[1][4])}
        for k in FOUR:
            row[f'FINAL {k}'] = pc(four[k] / len(final))
        S.write_metric(row, a.metrics or S.METRICS)
        os.makedirs(report_dir, exist_ok=True)
        with open(out, 'w', encoding='utf-8', newline='\n') as f:
            f.write(md)
        print('썼음:', out, '/', a.metrics or S.METRICS)


def per_rate(per, n):
    c = per.get(n)
    if not c:
        return None
    den = c['유지'] + c['고침'] + c['빠짐']
    return c['유지'] / den if den else None


def rate_over(per, names):
    """여러 단계를 한 률로: 단계마다 들어온 문장 가운데 유지한 수의 합 / 들어온 수의 합."""
    num = sum(per[n]['유지'] for n in names if n in per)
    den = sum(per[n]['유지'] + per[n]['고침'] + per[n]['빠짐'] for n in names if n in per)
    return num / den if den else None


if __name__ == '__main__':
    main()
