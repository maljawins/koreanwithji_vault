import sys, os, re
sys.stdout.reconfigure(encoding="utf-8")
os.chdir("C:/vault/koreanwithji_vault")
n = 0
for root in ["00_daily_worklog", "01_inbox/conversation_log", "_archive/261111_draft_reset", "_archive/261114_draft_reset", "_archive/261120_instruction_old"]:
    for d, ds, ns in os.walk(root):
        for nm in ns:
            if not nm.endswith(".md"): continue
            f = os.path.join(d, nm)
            t0 = open(f, encoding="utf-8", newline="").read()
            t = re.sub(r"(^|[\s|(])\(지금 없는 파일: `([^`]+)`", lambda m: m.group(1) + "`" + m.group(2).rstrip("/").split("/")[-1] + "`(지금 없는 파일: `" + m.group(2) + "`", t0, flags=re.M)
            if t != t0: open(f, "w", encoding="utf-8", newline="").write(t); n += t0.count("(지금 없는 파일") 
print(n)
