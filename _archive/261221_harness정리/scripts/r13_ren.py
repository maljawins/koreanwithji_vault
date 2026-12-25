# Round 13 Q4: rename old-meaning ji_edit names (archive + grilling + diff) and rewrite every reference. DRY unless "go"
import sys, os, re, collections
sys.stdout.reconfigure(encoding="utf-8")
os.chdir("C:/vault/koreanwithji_vault")
GO = len(sys.argv) > 1 and sys.argv[1] == "go"
A1 = "_archive/261205_lessons정리/Level_1/1_How_Korean_works/before_대사_guide_v1/_edit/"
A2 = "_archive/261205_lessons정리/Level_1/2_Showing_Respect/"
G = ".claude/agent-memory/brian/grilling/"
DF = "02_product/02_course_creation/instructions/05_self-improve/재료/이해과정_노트/diff/"
# file moves (old path -> new path); folders renamed after files
MOVES = [
 (A1 + "01_ji_edit/1-1_ji_edit_v2tov3.md", A1 + "01_ji/1-1_draft_v2_ji_01.md"),
 (A1 + "01_ji_edit/1-1_ji_edit_v3tov4.md", A1 + "01_ji/1-1_draft_v3_ji_02.md"),
 (A1 + "01_ji_edit/1-1_ji_edit_v5tov6.md", A1 + "01_ji/1-1_draft_v5_ji_03.md"),
 (A1 + "02_ji_edit_analysis/1-1_ji_edit_analysis_v2tov3.md", A1 + "02_ji_analysis/1-1_draft_v2_ji_01_analysis.md"),
 (A1 + "02_ji_edit_analysis/1-1_ji_edit_analysis_v3tov4.md", A1 + "02_ji_analysis/1-1_draft_v3_ji_02_analysis.md"),
 (A1 + "02_ji_edit_analysis/1-1_ji_edit_analysis_v5tov6.md", A1 + "02_ji_analysis/1-1_draft_v5_ji_03_analysis.md"),
 (A2 + "1-2_v7/1-2_draft_v7_ji_edit.md", A2 + "1-2_v7/1-2_draft_v7_ji_01.md"),
 (A2 + "1-2_v8/1-2_draft_v8_ji_edit.md", A2 + "1-2_v8/1-2_draft_v8_ji_02.md"),
 (A2 + "1-2_v8/1-2_draft_v8_ji_edit_수정제안.md", A2 + "1-2_v8/1-2_draft_v8_ji_02_수정제안.md"),
 (G + "261213_Hangul-1_ji_edit_grilling.md", G + "261213_Hangul-1_ji_01_grilling.md"),
 (DF + "1-1_v2_to_ji.md", DF + "1-1_v2_to_ji_01.md"),
 (DF + "1-1_ji_v3tov4_to_v4.md", DF + "1-1_ji_02_to_v4.md"),
 (DF + "1-1_v5_to_ji.md", DF + "1-1_v5_to_ji_03.md"),
 (DF + "1-2_v7_to_ji.md", DF + "1-2_v7_to_ji_01.md"),
 (DF + "1-2_v8_to_ji.md", DF + "1-2_v8_to_ji_02.md"),
 (DF + "1-2_v9_to_ji.md", DF + "1-2_v9_to_ji_03.md"),
]
# text substitutions, applied in order (longest first). Word-guarded with regex.
SUB = [
 ("1-1_ji_edit_analysis_v2tov3", "1-1_draft_v2_ji_01_analysis"), ("1-1_ji_edit_analysis_v3tov4", "1-1_draft_v3_ji_02_analysis"),
 ("1-1_ji_edit_analysis_v5tov6", "1-1_draft_v5_ji_03_analysis"), ("1-1_ji_edit_analysis_*", "1-1_draft_v*_ji_*_analysis"),
 ("1-1_ji_edit_v3tov4_to_v4", "1-1_ji_02_to_v4"),
 ("1-1_ji_edit_v2tov3", "1-1_draft_v2_ji_01"), ("1-1_ji_edit_v3tov4", "1-1_draft_v3_ji_02"), ("1-1_ji_edit_v5tov6", "1-1_draft_v5_ji_03"),
 ("02_ji_edit_analysis", "02_ji_analysis"), ("01_ji_edit/", "01_ji/"), ("01_ji_edit`", "01_ji`"),
 ("1-2_draft_v8_ji_edit_수정제안", "1-2_draft_v8_ji_02_수정제안"), ("1-2_draft_v7_ji_edit", "1-2_draft_v7_ji_01"), ("1-2_draft_v8_ji_edit", "1-2_draft_v8_ji_02"),
 ("261213_Hangul-1_ji_edit_grilling", "261213_Hangul-1_ji_01_grilling"),
 ("1-1_ji_v3tov4_to_v4", "1-1_ji_02_to_v4"),
]
RX = [(re.compile(r"(?<![\w-])ji_edit_v2tov3"), "1-1_draft_v2_ji_01"), (re.compile(r"(?<![\w-])ji_edit_v3tov4"), "1-1_draft_v3_ji_02"),
      (re.compile(r"(?<![\w-])ji_edit_v5tov6"), "1-1_draft_v5_ji_03"), (re.compile(r"(?<![\w-])ji_edit_analysis(?![\w])"), "ji_analysis")]
for o, n in [("1-1_v2_to_ji", "1-1_v2_to_ji_01"), ("1-1_v5_to_ji", "1-1_v5_to_ji_03"), ("1-2_v7_to_ji", "1-2_v7_to_ji_01"), ("1-2_v8_to_ji", "1-2_v8_to_ji_02"), ("1-2_v9_to_ji", "1-2_v9_to_ji_03")]:
    RX.append((re.compile(re.escape(o) + r"(?![_\w])"), n))
SKIP = (".git", "02_product/01_raw", "02_product/lessons")
cnt = collections.Counter(); files = 0
for d, ds, ns in os.walk("."):
    r = d.replace("\\", "/")[2:]
    ds[:] = [x for x in ds if not any(((r + "/" + x) if r else x).startswith(s) for s in SKIP)]
    for nm in ns:
        if not nm.endswith((".md", ".py", ".csv", ".json", ".html", ".txt")): continue
        f = (r + "/" + nm) if r else nm
        try: t0 = open(f, encoding="utf-8", newline="").read()
        except Exception: continue
        t = t0
        for o, n in SUB: t = t.replace(o, n)
        for rx, n in RX: t = rx.sub(n, t)
        if t != t0:
            k = sum(1 for a, b in zip(t0.split("\n"), t.split("\n")) if a != b)
            top = f.split("/")[0] if not f.startswith("02_product") else "/".join(f.split("/")[:3])
            cnt[top] += k; files += 1
            if GO: open(f, "w", encoding="utf-8", newline="").write(t)
for k, v in cnt.most_common(): print(v, k)
print("files", files)
if GO:
    for o, n in MOVES:
        os.makedirs(os.path.dirname(n), exist_ok=True); os.rename(o, n)
    for fo in (A1 + "01_ji_edit", A1 + "02_ji_edit_analysis"): os.rmdir(fo)
    print("moved", len(MOVES))
else:
    print("missing:", [o for o, n in MOVES if not os.path.exists(o)])
