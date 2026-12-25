import re,os,collections
rows=[l.split('|') for l in open('_archive/261221_harness정리/옮김표.md',encoding='utf-8') if l.startswith('| ') and '---' not in l and not l.startswith('| 옛 경로')]
olds={}
for r in rows:
    o=r[1].strip().rstrip('/'); n=r[2].strip().rstrip('/')
    bo=os.path.basename(o); bn=os.path.basename(n)
    if bo.endswith('.md') and bo!=bn and ('ji' in bo.lower()): olds[bo[:-3]]=bn[:-3]
olds['1-1_conti_ji_edit']='1-1_draft_v2_ji_01'
cnt=collections.Counter(); where=collections.Counter()
for r,ds,fs in os.walk('.'):
    rr=os.path.relpath(r,'.').replace('\\','/')
    if rr.startswith(('.git','02_product/01_raw','02_product/lessons')): ds[:]=[]; continue
    for f in fs:
        if not f.endswith(('.md','.html','.csv')): continue
        p=(rr+'/'+f).lstrip('./') if rr!='.' else f
        if '옮김표' in p or 'grilling/261221' in p: continue
        if '12-21_audit' in p: continue
        t=''.join(l for l in open(os.path.join(r,f),encoding='utf-8',errors='replace') if not l.startswith('옛이름:') and '[= ' not in l)
        for o in olds:
            k=len(re.findall(r'(?<![\w-])'+re.escape(o)+r'(?![\w])',t))
            if k: cnt[o]+=k; where[p.split('/')[0] if not p.startswith('00_daily') else '00_daily_worklog']+=k
print(len(olds),'old ji names;',sum(cnt.values()),'mentions')
for o,k in cnt.most_common(12): print(k,o,'->',olds[o])
print(dict(where))
