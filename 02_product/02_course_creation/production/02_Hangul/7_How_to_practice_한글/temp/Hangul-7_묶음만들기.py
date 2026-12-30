import re,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
C='02_product/02_course_creation/'; H=C+'production/02_Hangul/'; I=C+'instructions/'
def rd(p): return open(p,encoding='utf-8').read().replace('\r\n','\n')
def fm(t): return re.sub(r'\A\s*---\n.*?\n---\n','',t,flags=re.S)
def nc(t): return re.sub(r'\n{3,}','\n\n',re.sub(r'<!--.*?-->','',fm(t),flags=re.S)).strip()
def g(p): r=glob.glob(p); assert len(r)==1,(p,r); return r[0]
def sect(t,a,b): i=t.index(a); j=t.index(b,i+5); return t[i:j].strip()
lp=rd(C+'production/lesson_plan_input.md'); ev=rd(C+'draft_qc/261230/261230_대사_평가기준_제안.md')
parts=[('1. 확정 outline (Hangul-7 outline v3, Ji 확정 2026-12-30)',fm(rd(H+'7_How_to_practice_한글/outline/Hangul-7_outline_v3.md'))),
('2. Ji가 직접 쓴 outline_ji (본문은 raw Ji_draft와 같은 글)',rd(H+'7_How_to_practice_한글/outline/outline_ji/Hangul-7_outline_ji.md')),
('3. 레슨 계획의 Hangul-7 항목',sect(lp,'#### Hangul-7','### Level 1')),
('4. 이 레슨 outline의 수정기록 (Ji의 까닭)',fm(rd(H+'7_How_to_practice_한글/수정기록/Hangul-7_outline_v1tov2_수정기록.md'))+'\n\n'+fm(rd(H+'7_How_to_practice_한글/수정기록/Hangul-7_outline_v2tov3_수정기록.md'))),
('5. 대사 기준: 대사_guide_v4',rd(I+'03_draft/대사_guide_v4.md')),
('6. Ji_romanization (화면의 한국어 예시 단어)',rd(H+'Ji_romanization.md')),
('7. 학생이 이미 들은 대사: Hangul-2 FINAL',nc(rd(g(H+'2_*/draft/*FINAL.md')))),
('8. 학생이 이미 들은 대사: Hangul-3 FINAL',nc(rd(g(H+'3_*/draft/*FINAL.md')))),
('9. 학생이 이미 들은 대사: Hangul-4 FINAL',nc(rd(g(H+'4_*/draft/*FINAL.md')))),
('10. 학생이 이미 들은 대사: Hangul-5 FINAL',nc(rd(g(H+'5_*/draft/*FINAL.md')))),
('11. 학생이 이미 들은 대사: Hangul-6 FINAL (바로 앞 레슨)',nc(rd(g(H+'6_*/draft/*FINAL.md')))),
('12. Hangul-5·6 대사 수정기록 (Ji가 왜 고쳤나)','\n\n'.join('### '+p.split('/')[-1].split('\\')[-1]+'\n'+fm(rd(p)) for k in '56' for p in sorted(glob.glob(H+k+'_*/수정기록/*draft*.md')))),
('13. 2026-12-30 Ji의 지적 12건과 까닭',sect(ev,'## 4. 이번','## 5. 한계')+'\n\n꽃·밭: 뜻이나 this로 가리키는 것은 소리가 바뀐 말을 읽을 때만의 방법이다. 원래 단어는 한국어로 말한다(Ji 2026-12-30).'),
('14. 실례집',rd(I+'05_self-improve/15_실례집.md')),
('15. humanizer (다 쓴 뒤 점검)',fm(rd('.claude/skills/humanizer/SKILL.md'))),
('16. 기준 네 편: 1-1',nc(rd(C+'production/Level_1/1_How_Korean_works/draft/1-1_draft_FINAL.md'))),
('17. 기준 네 편: 1-2',nc(rd(C+'production/Level_1/2_Showing_Respect/draft/1-2_draft_v9_ji_03.md'))),
('18. 기준 네 편: 2-1 (conti 형식, 대사만 본다)',nc(rd(C+'production/Level_2/1_은는_이가/draft/2-1_draft_ji_01.md'))),
('19. 기준 네 편: Hangul-1 (이 섹션의 첫 레슨, 학생이 이미 들었다)',nc(rd(g(H+'1_*/draft/*FINAL.md')))),
('20. Ji 목소리 프로필 (쓰기 바로 전에 읽는다)',rd(I+'05_self-improve/Ji_목소리_프로필.md'))]
out='\n\n'.join('######## %s ########\n\n%s'%(a,b.strip()) for a,b in parts)+'\n'
open(sys.argv[1],'w',encoding='utf-8',newline='\n').write(out)
print(len(out),len(out.encode()),out.count('\n'))
for a,b in parts: print(a[:50],len(b))
for i,l in enumerate(out.split('\n'),1):
    if l.startswith('########'): print(i,l[:60])
