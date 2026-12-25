import os,re,sys,zipfile,posixpath,urllib.parse
dry=sys.argv[1] in ('dry','diff')
P='02_product/02_course_creation/production/'
MV={P+'Level_1/2_Showing_Respect/draft/1-2_draft_v9tov10_수정기록.md':P+'Level_1/2_Showing_Respect/수정기록/1-2_draft_v9_to_ji_03_수정기록.md',
    P+'02_Hangul/1_Introduction_to_Hangul/outline/Hangul-1_outline_v2tov3_수정기록.md':P+'02_Hangul/1_Introduction_to_Hangul/수정기록/Hangul-1_outline_v2tov3_수정기록.md',
    P+'02_Hangul/2_Consonants/outline/Hangul-2_outline_v1tov2_수정기록.md':P+'02_Hangul/2_Consonants/수정기록/Hangul-2_outline_v1tov2_수정기록.md',
    P+'02_Hangul/4_Consonant_types_Batchim/outline/Hangul-4_outline_v1tov2_수정기록.md':P+'02_Hangul/4_Consonant_types_Batchim/수정기록/Hangul-4_outline_v1tov2_수정기록.md'}
TXT=[('draft/1-2_draft_v9tov10_수정기록','수정기록/1-2_draft_v9_to_ji_03_수정기록'),
     ('1-2_draft_v9tov10_수정기록','1-2_draft_v9_to_ji_03_수정기록')]+[
     ('outline/'+os.path.basename(o)[:-3], '수정기록/'+os.path.basename(o)[:-3]) for o in list(MV)[1:]]
SKIP=('.git/','02_product/01_raw/','02_product/lessons/')
OKT='_archive/261221_harness정리/옮김표.md'
EXT=('.md','.py','.csv','.html','.json')
LINK=re.compile(r'(\]\()(<[^>]+>|[^)\s]+)(\))')
def norm(p): return posixpath.normpath(p)
def resolve(base,t):
    t2=t[1:-1] if t.startswith('<') else t
    if re.match(r'^[a-z]+:',t2) or t2.startswith('#'): return None,None
    path=t2.split('#')[0]; path=re.sub(r':\d+(-\d+)?$','',path)
    path=urllib.parse.unquote(path)
    return norm(posixpath.join(base,path)), t2[len(t2.split('#')[0]):]
def rel(frm,to): return posixpath.relpath(to,frm)
def wrap(s): return '<'+s+'>' if ' ' in s else s
changed={}
files=[]
for r,ds,fs in os.walk('.'):
    rr=os.path.relpath(r,'.').replace(chr(92),'/'); rr='' if rr=='.' else rr
    if (rr+'/').startswith(SKIP): ds[:]=[]; continue
    for f in fs:
        if f.endswith(EXT): files.append(posixpath.join(rr,f) if rr else f)
for f in files:
    if f.startswith(SKIP): continue
    try: raw=open(f,'rb').read().decode('utf-8')
    except: continue
    cur_dir=posixpath.dirname(f)
    src_dir=posixpath.dirname([o for o,n in MV.items() if n==f][0]) if f in MV.values() else None
    moved_old=[o for o in MV if o==f]
    if moved_old: src_dir=posixpath.dirname(f); new_dir=posixpath.dirname(MV[f])
    else: new_dir=cur_dir
    base=src_dir or cur_dir
    n=0
    def sub(m):
        t=m.group(2); tgt,anchor=resolve(base,t)
        if tgt is None: return m.group(0)
        tgt2=MV.get(tgt,tgt)
        if tgt2==tgt and new_dir==base: return m.group(0)
        if not os.path.exists(tgt) and tgt not in MV: return m.group(0)
        new=rel(new_dir,tgt2)+anchor
        if new==(t[1:-1] if t.startswith('<') else t): return m.group(0)
        return m.group(1)+wrap(new)+m.group(3)
    t2=LINK.sub(sub,raw)
    if f!=OKT:
        for a,b in TXT: t2=t2.replace(a,b)
    if t2!=raw: changed[f]=(raw,t2)
print('files changed',len(changed))
for f in sorted(changed): print(' ',f)
if sys.argv[1]=='diff':
    import difflib
    for f,(a,b) in sorted(changed.items()):
        for l in difflib.unified_diff(a.splitlines(),b.splitlines(),lineterm='',n=0):
            if l.startswith(('+','-')) and not l.startswith(('+++','---')): print(f.split('/')[-1][:40],'|',l[:330])
if dry: sys.exit()
with zipfile.ZipFile(sys.argv[2],'w') as z:
    for f in changed: z.write(f)
for f,(a,b) in changed.items(): open(f,'wb').write(b.encode('utf-8'))
for o,nw in MV.items():
    os.makedirs(posixpath.dirname(nw),exist_ok=True); os.rename(o,nw)
print('moved',len(MV))
