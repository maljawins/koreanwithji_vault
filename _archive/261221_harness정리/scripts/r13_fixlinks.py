# Fix broken links in worklog, conversation_log, _archive 261111/261114/261120. DRY unless "go"
import sys, os, re, collections, json
from urllib.parse import unquote
sys.stdout.reconfigure(encoding="utf-8")
GO = len(sys.argv) > 1 and sys.argv[1] == "go"
V = "C:/vault/koreanwithji_vault"; os.chdir(V)
ROOTS = ["00_daily_worklog", "01_inbox/conversation_log", "_archive/261111_draft_reset", "_archive/261114_draft_reset", "_archive/261120_instruction_old"]
# index of all paths by basename
idx = collections.defaultdict(list)
for d, ds, ns in os.walk("."):
    ds[:] = [x for x in ds if x != ".git"]
    r = d.replace("\\", "/")[2:]
    for x in ns + ds:
        idx[x].append((r + "/" + x) if r else x)
# old-name map from frontmatter 옛이름 and 옮김표
old = {}
for d, ds, ns in os.walk("02_product/02_course_creation/production"):
    for nm in ns:
        if not nm.endswith(".md"): continue
        f = os.path.join(d, nm).replace("\\", "/")
        head = open(f, encoding="utf-8", errors="replace").read(3000)
        m = re.search(r'^옛이름:\s*"([^"]+)"', head, re.M)
        if m:
            for o in re.split(r",\s*", m.group(1)): old[os.path.basename(o.strip())] = f
for line in open("_archive/261221_harness정리/옮김표.md", encoding="utf-8"):
    c = [x.strip() for x in line.split("|")]
    if len(c) > 3 and "{" not in c[1] and c[1].endswith((".md", "/")) and os.path.exists(c[2].rstrip("/")):
        old[c[1].rstrip("/")] = c[2].rstrip("/"); old.setdefault(os.path.basename(c[1].rstrip("/")), c[2].rstrip("/"))
def norm(p): return os.path.normpath(p).replace("\\", "/")
def rel(target, src_dir): return os.path.relpath(target, src_dir).replace("\\", "/")
def resolve(u, d):
    p = unquote(u.split("#")[0]).strip("<>"); frag = u[len(u.split("#")[0]):]
    p2 = re.sub(r"^(?:[A-Za-z]:)?/?vault/koreanwithji_vault/", "", p.replace("\\", "/"))
    p2 = re.sub(r"^C:/vault/koreanwithji_vault/", "", p2)
    if p2 != p and os.path.exists(p2): return p2, frag, "abs"
    s = re.sub(r"^(\.\./)+|^\./", "", p2)
    for pre in ("", "02_product/", "02_product/02_course_creation/", "02_product/01_raw/"):
        if s and os.path.exists(pre + s): return pre + s, frag, "depth"
    full = norm(os.path.join(d, p2)) if not os.path.isabs(p2) else p2
    for k in (full, s.rstrip("/")):
        if k in old: return old[k], frag, "renamed"
    b = os.path.basename(s.rstrip("/"))
    if b in old: return old[b], frag, "renamed"
    c = idx.get(b, [])
    c = [x for x in c if not x.startswith("02_product/lessons")]
    if len(c) == 1: return c[0], frag, "basename"
    if len(c) > 1:
        segs = set(s.split("/")); par = s.rstrip("/").split("/")[-2] if "/" in s.rstrip("/") else ""
        best = max(c, key=lambda x: (par != "" and x.split("/")[-2:-1] == [par], len(segs & set(x.split("/"))), not x.startswith("_archive")))
        if b in ("SKILL.md", "README.md") and not (par and best.split("/")[-2:-1] == [par]): return None, frag, "none"
        return best, frag, "basename*"
    return None, frag, "none"
L = re.compile(r"\]\((<[^>]+>|[^)\s]+)\)")
stat = collections.Counter(); unres = []; amb = []; changed = 0
for root in ROOTS:
    for d, ds, ns in os.walk(root):
        for nm in ns:
            if not nm.endswith(".md"): continue
            f = os.path.join(d, nm).replace("\\", "/"); dd = os.path.dirname(f)
            t0 = open(f, encoding="utf-8", newline="").read()
            def rep(m):
                u = m.group(1); uu = u.strip("<>")
                if re.match(r"[a-z]+:", uu) or uu.startswith("#") or not uu.split("#")[0]: return m.group(0)
                if os.path.exists(norm(os.path.join(dd, unquote(uu.split("#")[0])))): return m.group(0)
                line_no = ""
                mm = re.match(r"^(.*\.\w+):(\d+)$", uu)
                if mm: uu, line_no = mm.group(1), " " + mm.group(2) + "행"
                tgt, frag, how = resolve(uu, dd); stat[how] += 1
                if not tgt:
                    unres.append((f, uu))
                    p = re.sub(r"^(?:%3C)?(?:<)?C(?::|%3A)/vault/koreanwithji_vault/", "", uu)
                    return "](#)" + "\x00" + p + line_no
                if how == "basename*": amb.append((f, uu, tgt))
                r = rel(tgt, dd) + frag
                if line_no: return "](" + (f"<{r}>" if " " in r else r) + ")" + line_no
                return "](" + (f"<{r}>" if " " in r else r) + ")"
            t = L.sub(rep, t0)
            # turn dead links into text: [txt](#)\x00path -> txt(지금 없는 파일: `path`)
            t = re.sub(r"\[([^\]]*)\]\(#\)\x00([^\s)]*)( \d+행)?", lambda m: (m.group(1) if m.group(1).strip("`") != m.group(2).split("/")[-1] else "") + "(지금 없는 파일: `" + unquote(m.group(2)) + "`" + (m.group(3) or "") + ")", t)
            assert "\x00" not in t, f
            if t != t0:
                changed += 1
                if GO: open(f, "w", encoding="utf-8", newline="").write(t)
print(dict(stat), "files", changed)
print("UNRESOLVED", len(unres)); [print("  ", f.split("/")[-1], u[:120]) for f, u in unres]
print("AMBIG", len(amb)); [print("  ", f.split("/")[-1], u[:70], "->", t[:110]) for f, u, t in amb[:40]]
