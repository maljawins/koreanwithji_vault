import zipfile,sys
E=[('00_daily_worklog/261215_log/261215_log.md','draft/Hangul-2_draft_v1_ji_edit_완성.md 새로 씀','draft/Hangul-2_draft_v4_ji_edit_01.md 새로 씀'),
 ('00_daily_worklog/261216_log/261216_log.md','"Hangul-2_draft_v1_ji_edit_완성_2.md를','"Hangul-2_draft_v1_ji_edit_완성_2.md [= Hangul-2_draft_v5_ji_02.md]를'),
 ('_archive/261201_대사_프로세스_update/ji_intention_설계_prompt.md','`v8_ji_edit`, `v8_ji_edit_수정제안`, `v9_ji_edit`','`1-2_draft_v8_ji_02`, `1-2_draft_v8_ji_02_수정제안`, `1-2_draft_v9_ji_03`'),
 ('_archive/261205_lessons정리/Level_1/1_How_Korean_works/before_대사_guide_v1/_edit/03_agent_edit_approach/1-1_agent_edit_approach_v4tov5.md','[`ji_edit_analysis_v5tov6.md`]','[`1-1_draft_v5_ji_03_analysis.md`]'),
 ('.claude/agent-memory/brian/raw/261205_cf4d96b2_production_guide_후속_grilling_agent전체.md','작성_prompt, ji_edit_analysis는','작성_prompt, ji_analysis는')]
with zipfile.ZipFile(sys.argv[1],'w') as z:
    for f in {e[0] for e in E}: z.write(f)
for f,a,b in E:
    t=open(f,'rb').read().decode('utf-8'); assert t.count(a)==1,(f,t.count(a)); open(f,'wb').write(t.replace(a,b).encode('utf-8')); print('ok',f.split('/')[-1][:40])
