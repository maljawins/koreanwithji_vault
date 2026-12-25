"""Ji가 고치는 사본과 나단계 대사 판을 agent가 덮어쓰지 않게 막는 PreToolUse hook.

Ji 결정 2026-12-16: "agent가 ji_edit판을 덮어쓰지 않게만 해줘. 난 이제부터 agent 결과물을
직접 수정하지 않을게(_ji_edit 만들어서 수정)." [그때 이름 ji_edit = 지금 ji판 `_ji_NN`]

- 막는 파일: draft 판 이름 {L}_draft_v{N}_{담당}_{NN}.md(production_guide_v3 §5)에서 담당이
  ji(Ji 혼자 고친 사본, ji판)와 ji_edit(Ji와 메인 세션이 이어 고친 나단계 판)인 판.
  2026-12-17 나단계 판을 더함(빌드설계안_단계별출처표_261217 꼭 2, Ji 2026-12-16 결정 6): 단계를 재려면
  판마다 그때의 파일이 남아 있어야 한다. 나단계 판은 Ji와 메인 세션이 쓴다(Ji 2026-12-17).
  메인 세션도 만든 뒤에는 고치지 않고 다음 판 번호를 만든다.
  2026-12-22 harness 파일정리 4단계: 새 이름 규칙을 더함. 옛 이름(`_ji_edit`, `_ji_session_N`, `모델_chat`) 패턴은 남긴다(harness 파일정리 grilling Round 3 Q3).
- 새로 만들기(아직 없는 파일에 Write, cp/Copy-Item)는 막지 않는다. Brian판을 복사해 ji판 사본을
  Ji에게 주는 일, 마지막 판을 다음 번호 판으로 복사하는 일(production_guide_v3 step 3)이 이것이다.
- 막는 것: 있는 Ji 파일에 Write, Edit/MultiEdit/NotebookEdit, 셸에서 그 파일로 쓰기·옮기기·지우기.
- 막히면 agent는 고치지 않고 Ji에게 알린다. Ji가 그 자리에서 승인하면 Ji가 직접 고치거나
  이 hook을 잠시 끈다.
"""
import json
import os
import re
import sys

SUFFIX = (r'(?:_draft_v[1-9]\d*_ji(?:_edit)?_\d{2}|_draft_ji_\d{2}'                   # 지금 이름: ji판, ji_edit판, v 없는 Ji 판(2-1_draft_ji_01, harness 파일정리 grilling Round 14 Q2)
          r'|_ji_(?:edit(?:_v?\d+)?|session_\d+)|_draft_(?:ast|sol|opu|son|gpt)_chat_v[1-9]\d*)\.md')  # 옛 이름(Round 3 Q3: 남김)
NAME = re.compile(SUFFIX + r'$', re.I)
JI = r'(?:[^\s"\'<>|;]*|"[^"\n]*|\'[^\'\n]*)' + SUFFIX

SHELL_WRITE = [
    re.compile(r'(?:>>?|\btee\b(?:\s+-a)?)\s*' + JI, re.I),
    re.compile(r'\bsed\s+(?:-[a-zA-Z]*i|--in-place)[^|;&\n]*' + JI, re.I),
    re.compile(r'\b(?:rm|mv|truncate|Remove-Item|Move-Item|Rename-Item|Set-Content|Out-File|Add-Content|Clear-Content)\b[^|;&\n]*' + JI, re.I),
    re.compile(r'open\(\s*[^)]*' + JI + r'[^)]*,\s*["\'][wax+]', re.I),
    re.compile(r'\.write_text\(|\.write_bytes\('),  # 아래에서 Ji 파일 이름과 같이 나올 때만 본다
]
COPY = re.compile(r'\b(?:cp|copy|Copy-Item)\b[^|;&\n]*?(' + JI + r')\s*["\']?\s*(?:$|[|;&\n])', re.I)


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason}}))
    sys.exit(0)


MSG = ("ji판과 ji_edit판(나단계 판)은 agent가 고치거나 덮어쓰지 않는다. "
       "다음 번호의 나단계 판을 새로 만들고, 해당 파일을 고쳐야 한다면 Ji에게 알린다: {}")


def main():
    try:
        data = json.load(sys.stdin.buffer)
    except Exception:
        sys.exit(0)
    tool = data.get('tool_name', '')
    inp = data.get('tool_input', {}) or {}
    cwd = data.get('cwd') or os.getcwd()

    if tool in ('Write', 'Edit', 'MultiEdit', 'NotebookEdit'):
        p = inp.get('file_path') or inp.get('notebook_path') or ''
        if NAME.search(os.path.basename(p)):
            if tool == 'Write' and not os.path.exists(os.path.join(cwd, p)):
                sys.exit(0)  # 사본 새로 만들기는 된다
            deny(MSG.format(os.path.basename(p)))
        sys.exit(0)

    if tool == 'apply_patch':
        for line in inp.get('command', '').splitlines():
            header = re.match(r'^\*\*\* (Add File|Update File|Delete File|Move to): (.+)$', line)
            if not header:
                continue
            action, path = header.groups()
            if NAME.search(path):
                if action == 'Add File' and not os.path.exists(os.path.join(cwd, path)):
                    continue
                deny(MSG.format(os.path.basename(path)))
        return

    if tool in ('Bash', 'PowerShell'):
        cmd = inp.get('command', '') or ''
        if not re.search(SUFFIX, cmd, re.I):
            sys.exit(0)
        # 아직 없는 Ji 파일로 복사(사본 만들기)는 된다
        m = COPY.search(cmd)
        if m:
            target = m.group(1).lstrip('"\'')
            path = target if os.path.isabs(target) else os.path.join(cwd, target)
            if not os.path.exists(path):
                rest = cmd.replace(m.group(0), ' ')
                if not any(r.search(rest) for r in SHELL_WRITE[:4]):
                    sys.exit(0)
            else:
                deny(MSG.format(os.path.basename(target)))
        for r in SHELL_WRITE[:4]:
            hit = r.search(cmd)
            if hit:
                deny(MSG.format(hit.group(0)[:120]))
        if SHELL_WRITE[4].search(cmd):
            deny(MSG.format('write_text/write_bytes와 Ji 파일 이름이 같은 명령에 있음'))
    sys.exit(0)


if __name__ == '__main__':
    main()
