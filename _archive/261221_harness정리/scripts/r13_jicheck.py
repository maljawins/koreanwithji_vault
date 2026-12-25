import sys, os, re, zipfile, difflib
sys.stdout.reconfigure(encoding="utf-8")
Z = zipfile.ZipFile("C:/Users/Jigyo/AppData/Local/Temp/claude/s/581764776694/scratchpad/backup_before_r13_261222.zip")
names = {n.replace("\\", "/").lstrip("./"): n for n in Z.namelist()}
os.chdir("C:/vault/koreanwithji_vault")
A1 = "_archive/261205_lessons정리/Level_1/1_How_Korean_works/before_대사_guide_v1/_edit/"
A2 = "_archive/261205_lessons정리/Level_1/2_Showing_Respect/"
pairs = [(A1 + "01_ji_edit/1-1_ji_edit_v2tov3.md", A1 + "01_ji/1-1_draft_v2_ji_01.md"), (A1 + "01_ji_edit/1-1_ji_edit_v3tov4.md", A1 + "01_ji/1-1_draft_v3_ji_02.md"),
 (A1 + "01_ji_edit/1-1_ji_edit_v5tov6.md", A1 + "01_ji/1-1_draft_v5_ji_03.md"), (A2 + "1-2_v7/1-2_draft_v7_ji_edit.md", A2 + "1-2_v7/1-2_draft_v7_ji_01.md"),
 (A2 + "1-2_v8/1-2_draft_v8_ji_edit.md", A2 + "1-2_v8/1-2_draft_v8_ji_02.md")]
P = "02_product/02_course_creation/production/"
G = re.compile(r"_draft_v\d+_ji(_edit)?_\d\d\.md$|_draft_FINAL\.md$|_draft_ji_\d\d\.md$")
for d, ds, ns in os.walk(P):
    for n in ns:
        f = os.path.join(d, n).replace("\\", "/")
        if G.search(n) and "ji_04" not in n: pairs.append((f.replace("draft/2-1_draft_ji_01.md", "draft/2-1_draft_ji_01.md"), f))
def strip(t):
    t = t.replace("\r\n", "\n")
    if t.startswith("---\n"):
        e = t.find("\n---\n", 4); t = t[e + 5:] if e > 0 else t
    return re.sub(r"<!--.*?-->", "", t, flags=re.S)
bad = 0
for o, n in pairs:
    if o not in names: print("no backup", o); continue
    a = strip(Z.read(names[o]).decode("utf-8")); b = strip(open(n, encoding="utf-8").read())
    if a != b:
        bad += 1; print("DIFF", n)
        for l in [l for l in difflib.unified_diff(a.split("\n"), b.split("\n"), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")][:6]: print("   ", l[:200])
print("checked", len(pairs), "diff", bad)
