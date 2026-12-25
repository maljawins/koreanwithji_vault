import sys, os, re, collections, json
sys.stdout.reconfigure(encoding="utf-8")
os.chdir("C:/vault/koreanwithji_vault")
ROOTS = ["00_daily_worklog", "01_inbox/conversation_log", "_archive/261111_draft_reset", "_archive/261114_draft_reset", "_archive/261120_lessons정리"]
ROOTS += [d for d in (os.path.join("_archive", x).replace("\\", "/") for x in os.listdir("_archive")) if re.match(r"_archive/2611(11|14|20)", d) and d not in ROOTS]
L = re.compile(r"\]\((<[^>]+>|[^)\s]+)\)")
out = collections.defaultdict(list)
for root in sorted(set(ROOTS)):
    if not os.path.isdir(root): continue
    for d, ds, ns in os.walk(root):
        for nm in ns:
            if not nm.endswith(".md"): continue
            f = os.path.join(d, nm).replace("\\", "/")
            for i, line in enumerate(open(f, encoding="utf-8", errors="replace").read().split("\n")):
                for m in L.finditer(line):
                    u = m.group(1).strip("<>")
                    if re.match(r"[a-z]+:", u) or u.startswith("#"): continue
                    p = u.split("#")[0]
                    if not p: continue
                    from urllib.parse import unquote
                    tgt = os.path.normpath(os.path.join(d, unquote(p)))
                    if not os.path.exists(tgt): out[root].append((f, i + 1, u))
tot = 0
for r, v in out.items():
    print(r, len(v)); tot += len(v)
print("total", tot)
json.dump(out, open("r13_broken.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
