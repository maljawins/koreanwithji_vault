import zipfile,re,sys,os,glob
z=zipfile.ZipFile(sys.argv[1]); vault=sys.argv[2]
pat=re.compile(r'<!-- (?:claude|codex)-turn:[^>]*-->')
names=[n for n in z.namelist() if n.replace('\\','/').startswith(('00_daily_worklog/','01_inbox/conversation_log/'))]
bad=0;tb=ta=0
for n in names:
    old=z.read(n).decode('utf-8','replace'); p=os.path.join(vault,n)
    if not os.path.exists(p): print('missing',n); continue
    new=open(p,encoding='utf-8',errors='replace').read()
    mo=pat.findall(old); mn=pat.findall(new); tb+=len(mo); ta+=len(mn)
    # every old marker must still be present
    missing=[m for m in mo if m not in mn]
    if missing: bad+=1; print(n,len(missing),missing[:2])
print('files',len(names),'markers before',tb,'after',ta,'files w/ lost',bad)
