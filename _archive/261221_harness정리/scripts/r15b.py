import os,sys,zipfile,glob,re
P='02_product/02_course_creation/production/'
G='02_product/02_course_creation/instructions/production_guide_v3.md'
REC=P+'Level_1/2_Showing_Respect/수정기록/1-2_draft_v9_to_ji_03_수정기록.md'
IDX=P+'Level_1/2_Showing_Respect/2_Showing_Respect.md'
LPI=P+'lesson_plan_input.md'
JI='02_product/02_course_creation/instructions/05_self-improve/ji_intention.md'
LLF='.claude/scripts/lesson-link-fix.py'; LC='.claude/scripts/link_check.py'
OK='_archive/261221_harness정리/옮김표.md'
A='_archive/261205_lessons정리/Level_1/1_How_Korean_works/'
E={}  # file -> list of (old,new,count or None)
def add(f,a,b,cnt=1): E.setdefault(f,[]).append((a,b,cnt))
# guide §5
add(G,'| 수정기록 | `{L}_{산출물}_vNtovN+1_수정기록.md` |','| 수정기록 | `수정기록/{L}_{산출물}_vNtovN+1_수정기록.md`. ji판에서 Ji가 바꾼 대사를 모은 것은 `{L}_draft_v{N}_to_ji_{NN}_수정기록.md`(예: 1-2, harness 파일정리 grilling Round 15 Q1) |')
add(G,'      ├─ outline/     {L}_outline_v1.md, {L}_outline_v1tov2_수정기록.md ...','      ├─ outline/     {L}_outline_v1.md, {L}_outline_v2.md ...')
add(G,'      ├─ 지시서/      ','      ├─ 수정기록/    {L}_outline_v1tov2_수정기록.md ...   다음 판을 만들 때 거치는 기록. outline/·draft/에는 판만 둔다(Ji 2026-12-22, Round 15 Q2)\n      ├─ 지시서/      ')
add(G,'`outline/`과 `draft/`는 파일마다 한 행','`outline/`, `draft/`, `수정기록/`은 파일마다 한 행')
# 26 index trees
for f in glob.glob(P+'*/*/*.md'):
    f=f.replace('\\','/')
    if os.path.basename(f)[:-3]!=f.split('/')[-2]: continue
    t=open(f,encoding='utf-8').read()
    if '├─ outline/     outline 판과 수정기록' in t:
        add(f,'├─ outline/     outline 판과 수정기록','├─ outline/     outline 판')
        add(f,'├─ 지시서/ ','├─ 수정기록/   다음 판을 만들 때 거치는 수정기록(outline, draft)\n├─ 지시서/ ')
# record title and 새 판
add(REC,'# 1-2 v9 → v10 edit_log','# 1-2 draft v9 → v9_ji_03 수정기록')
add(REC,'/ 새 판: 1-2_draft_v10.md(아직 없음)','/ 다음 Agent 판을 쓸 때 보려고 만든 기록(2026-11-30). Agent v10은 쓰지 않았고, v10은 Ji가 v9_ji_03 사본을 고친 [1-2_draft_v10_ji_04.md](../draft/1-2_draft_v10_ji_04.md)다(2026-12-22)')
# index row 27, lesson plan
add(IDX,'v10을 쓸 때 Ji가 v9에서 무엇을 고쳤는지 본다(Ji 2026-12-05)','다음 Agent 판을 쓸 때 Ji가 Agent v9에서 무엇을 고쳤는지 본다(Ji 2026-12-05)')
add(IDX,'| 옛이름 1-2_v9tov10_edit_log.md. Ji가 고친','| 옛이름 1-2_v9tov10_edit_log.md(그 뒤 이름은 옮김표). Ji가 고친')
add(LPI,'(Ji가 v9에서 무엇을 고쳤는지. v10을 아직 쓰지 않아 남김, Ji 2026-12-05)','(Ji가 Agent v9에서 무엇을 고쳤는지. 다음 Agent 판을 쓸 때 보려고 남김, Ji 2026-12-05)')
# ji_intention
add(JI,'1-2_draft_v9_ji_03, 1-2_draft_v9_to_ji_03_수정기록은 [production/](../../production/)의 그 레슨 폴더 `draft/`에 있다.','1-2_draft_v9_ji_03은 [production/](../../production/)의 그 레슨 폴더 `draft/`에, 1-2_draft_v9_to_ji_03_수정기록은 `수정기록/`에 있다.')
add(JI,'어긋난 사례: v9→v10 edit_log에','어긋난 사례: v9 → v9_ji_03 수정기록에')
# scripts
add(LLF,'draft/·outline/은 파일마다 행','draft/·outline/·수정기록/은 파일마다 행')
add(LLF,'for sub in ("draft", "outline") if','for sub in ("draft", "outline", "수정기록") if')
add(LLF,'and sub not in ("draft", "outline")}','and sub not in ("draft", "outline", "수정기록")}')
add(LC,'for sub in ("draft", "outline", "지시서"','for sub in ("draft", "outline", "수정기록", "지시서"')
add(LC,'production 레슨 폴더의 draft, outline, 지시서','production 레슨 폴더의 draft, outline, 수정기록, 지시서')
# Ji_edit label remnants (Round 15 Q3 + Ji: 처음부터 지금 양식처럼)
add('00_daily_worklog/261201_log/261201_log.md','`**Ji_edit**:`','`**_ji**:`')
add('00_daily_worklog/261120_log/261120_log.md','Ji_edit·수정메모','_ji 표시·수정메모')
add('00_daily_worklog/261121_log/261121_log.md','v5 원문, Ji_edit, 수정메모','v5 원문, _ji 표시, 수정메모')
add(A+'1-1_index.md','Ji_edit와 수정메모','_ji 표시와 수정메모',2)
add(A+'after_대사_guide_v1/1-1_v6/1-1_v6_agent_approach.md','Ji_edit와 수정메모','_ji 표시와 수정메모',2)
add(A+'after_대사_guide_v1/1-1_v6/1-1_v6_agent_approach.md','Ji_edit 표시 없이','_ji 표시 없이')
add(A+'before_대사_guide_v1/_edit/02_ji_analysis/1-1_draft_v2_ji_01_analysis.md','Ji_edit와','_ji 표시와')
# 옮김표
rows=[('02_product/02_course_creation/production/Level_1/2_Showing_Respect/draft/1-2_draft_v9tov10_수정기록.md',REC,'Round 15 Q1·Q2(2026-12-22). 비교한 것(Agent v9 → v9_ji_03)대로 이름, 수정기록/로'),
 (P+'02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v2tov3_수정기록.md',P+'02_Hangul/1_Introduction_to_Hangul/수정기록/Hangul-1_outline_v2tov3_수정기록.md','Round 15 Q2(2026-12-22). outline/에는 판만'),
 (P+'02_Hangul/2_Consonants/outline/Hangul-2_outline_v1tov2_수정기록.md',P+'02_Hangul/2_Consonants/수정기록/Hangul-2_outline_v1tov2_수정기록.md','Round 15 Q2(2026-12-22)'),
 (P+'02_Hangul/4_Consonant_types_Batchim/outline/Hangul-4_outline_v1tov2_수정기록.md',P+'02_Hangul/4_Consonant_types_Batchim/수정기록/Hangul-4_outline_v1tov2_수정기록.md','Round 15 Q2(2026-12-22)')]
dry=sys.argv[1]=='dry'
new={}
for f,eds in E.items():
    t=open(f,'rb').read().decode('utf-8'); crlf='\r\n' in t
    for a,b,c in eds:
        if crlf: a2,b2=a.replace('\n','\r\n'),b.replace('\n','\r\n')
        else: a2,b2=a,b
        n=t.count(a2); assert n==c,(f,a,n)
        t=t.replace(a2,b2)
    new[f]=t
ok=open(OK,encoding='utf-8').read().rstrip('\n')+'\n'+''.join(f'| {o} | {n} | {w} |\n' for o,n,w in rows)
print('files',len(new)+1); [print(' ',f) for f in sorted(new)]
if dry: sys.exit()
with zipfile.ZipFile(sys.argv[2],'w') as z:
    for f in list(new)+[OK]: z.write(f)
for f,t in new.items(): open(f,'wb').write(t.encode('utf-8'))
open(OK,'w',encoding='utf-8',newline='\n').write(ok)
print('done')
