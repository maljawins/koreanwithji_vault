import re,os,sys,zipfile
sys.stdout.reconfigure(encoding='utf-8')
rows=[l.split('|') for l in open('_archive/261221_harness정리/옮김표.md',encoding='utf-8') if l.startswith('| ') and '---' not in l and not l.startswith('| 옛 경로')]
olds={}
for r in rows:
    o=r[1].strip().rstrip('/'); n=r[2].strip().rstrip('/')
    bo=os.path.basename(o); bn=os.path.basename(n)
    if bo.endswith('.md') and bo!=bn and 'ji' in bo.lower(): olds[bo[:-3]]=bn[:-3]
olds['1-1_conti_ji_edit']='1-1_draft_v2_ji_01'
pat=re.compile(r'(?<![\w-])('+'|'.join(sorted(map(re.escape,olds),key=len,reverse=True))+r')(?!\w)')
mode=sys.argv[1]; ch={}
for r,ds,fs in os.walk('.'):
    rr=os.path.relpath(r,'.').replace('\\','/')
    if rr.startswith(('.git','02_product/01_raw','02_product/lessons')): ds[:]=[]; continue
    for f in fs:
        if not f.endswith(('.md','.html','.csv')): continue
        p=f if rr=='.' else rr+'/'+f
        if '옮김표' in p or 'grilling/261221' in p or '12-21_audit' in p: continue
        raw=open(p,'rb').read().decode('utf-8',errors='strict')
        out=[]; hit=False
        for i,l in enumerate(raw.splitlines(keepends=True),1):
            if l.startswith('옛이름:') or '[= ' in l or '옛이름' in l or '처음 이름' in l or 'Round 16으로' in l: out.append(l); continue
            def rep(m):
                o=m.group(1); before=l[:m.start()]
                if before.count('"')%2==1 and re.search(r'Ji (요청|답)[^"]*"',before):  # Ji 원문 인용 안: 다리
                    end=m.end(); ext='.md' if l[end:end+3]=='.md' else ''
                    return o+ext+' [= '+olds[o]+'.md]' if ext else o+' [= '+olds[o]+']'
                return olds[o]
            nl=pat.sub(rep,l)
            nl=re.sub(r'(\[= [^\]]+\.md\])\.md',r'\1',nl)
            nl=nl.replace('draft/261213_Hangul-1_','feedback/261213_Hangul-1_')
            if nl!=l:
                hit=True
                if mode=='dry': print(p.split('/')[-1][:30],i,'|',nl.strip()[:230])
            out.append(nl)
        if hit: ch[p]=(raw,''.join(out))
print('files',len(ch))
if mode=='dry': sys.exit()
with zipfile.ZipFile(sys.argv[2],'w') as z:
    for p in ch: z.write(p)
for p,(a,b) in ch.items(): open(p,'wb').write(b.encode('utf-8'))
print('done')
