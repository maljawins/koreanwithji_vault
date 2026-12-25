import zipfile,sys
L='02_product/02_course_creation/production/'
I=L+'Level_1/2_Showing_Respect/2_Showing_Respect.md'
P=L+'lesson_plan_input.md'
J=L+'Level_1/2_Showing_Respect/draft/1-2_draft_v9_ji_03.md'
R=[(I,'를 고치는 중이고, 끝나면 FINAL이다(Ji 2026-12-22).','를 2026-12-22 다 고쳤다. FINAL 확정은 Ji가 한다(Ji 2026-12-22).'),
   (I,'| Ji, 2026-12-22~ | v9_ji_03 사본 | Ji가 고치는 중 | 끝나면 FINAL(Ji 2026-12-22) |','| Ji, 2026-12-22 | v9_ji_03 사본 | Ji가 혼자 고친 판, 편집 완료 2026-12-22 | FINAL 확정 전(Ji가 확정) |'),
   (I,'frontmatter는 Ji 편집이 끝난 뒤 단다 |','파일 머리 주석은 v8 때 것(2026-11-27)이라 이름과 다르다(옛 경로만 2026-12-22 고침) |'),
   (P,'(Ji가 고치는 중. 끝나면 FINAL, Ji 2026-12-22)','(Ji가 2026-12-22 다 고침. FINAL 확정 전)'),
   (J,'같은 내용의 사본을 v10_ji_04로 고치는 중(끝나면 FINAL)','같은 내용의 사본을 v10_ji_04로 고쳤다(2026-12-22 완료, FINAL 확정 전)')]
with zipfile.ZipFile(sys.argv[1],'w') as z:
    for p in {I,P,J}: z.write(p)
for p,a,b in R:
    raw=open(p,'rb').read().decode('utf-8'); assert raw.count(a)==1,(p,a,raw.count(a))
    open(p,'wb').write(raw.replace(a,b).encode('utf-8')); print('ok',p.split('/')[-1])
