"""대시보드(index.html) 필수 수정을 다시 적용한다. 여러 번 실행해도 안전하다(이미 있으면 그대로 둠).

데이터 업데이트가 예전 코드를 덮어써서 통합 검색·결과 바꾸기가 반복해서 고장 났기 때문에,
GitHub Actions(.github/workflows/guard-fixes.yml)가 main에 push될 때마다 이 스크립트를 돌린다.
직접 실행: python3 tools/apply_fixes.py index.html
"""
import re
import sys

PATH = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(PATH, encoding="utf-8").read()
orig = s
notes = []

# 1) 새 형식(name/org/appliedDate/note) 항목을 기존 형식(title/date/detail)으로 정규화
NORM_MARK = "// [fix] ENTRIES 정규화"
if NORM_MARK not in s:
    m = re.search(r"\n(\s*)const SCHEDULES = ", s)
    if not m:
        sys.exit("SCHEDULES 선언을 찾지 못함")
    ind = m.group(1)
    norm = (
        "\n" + ind + NORM_MARK + " (title 없는 새 형식 항목 때문에 검색이 멈추지 않게)\n"
        + ind + "ENTRIES.forEach(function (e) {\n"
        + ind + "  if (typeof e.title !== 'string' || !e.title) e.title = (e.org ? '[' + e.org + '] ' : '') + (e.name || ('#' + e.id));\n"
        + ind + "  if (!e.date && e.appliedDate) e.date = e.appliedDate;\n"
        + ind + "  if (e.detail == null && e.note) e.detail = e.note;\n"
        + ind + "});"
    )
    s = s[: m.start()] + norm + s[m.start():]
    notes.append("ENTRIES 정규화")

# 2) 통합 검색: null 안전 + 기관·#번호·상품·여러 단어 검색
if "function entryMatch(" not in s:
    s, n = re.subn(r"(\n(\s*)function renderEntries\(\) \{)",
                   lambda m: "\n" + m.group(2) + "function entryMatch(e, q) {\n"
                   + m.group(2) + "  if (!q) return true;\n"
                   + m.group(2) + "  const hay = [e.title, e.detail, e.org, e.name, e.note, e.prize, e.cat, e.annNote, '#' + e.id]\n"
                   + m.group(2) + "    .map(function (v) { return v == null ? '' : String(v); }).join(' ').toLowerCase();\n"
                   + m.group(2) + "  return q.split(/\\s+/).every(function (t) { return hay.indexOf(t) !== -1; });\n"
                   + m.group(2) + "}\n" + m.group(1), s, count=1)
    if n:
        notes.append("entryMatch 추가")
s, n = re.subn(r"const matchQ = !q \|\|[^;\n]*;", "const matchQ = entryMatch(e, q);", s)
if n:
    notes.append("renderEntries 검색 교체")

# 3) 발표 대기 검색 null 안전
s, n = re.subn(r"const hay = \(e\.title \+ ' ' \+ \(e\.detail \|\| ''\) \+ ' ' \+ e\.cat \+",
               "const hay = ((e.title || '') + ' ' + (e.detail || '') + ' ' + (e.org || '') + ' ' + (e.cat || '') +", s)
if n:
    notes.append("pendMatch null 안전")

# 4) 미당첨 건도 '결과 바꾸기'로 당첨 체크
if "function canRecheck(" not in s:
    s, n = re.subn(r"(\n(\s*)let pendFilter = )",
                   lambda m: "\n" + m.group(2) + "// 미당첨(자동 처리 포함)도 당첨으로 다시 바꿀 수 있게\n"
                   + m.group(2) + "function canRecheck(e) {\n"
                   + m.group(2) + "  return isPendingTarget(e) || annOf(e) === '미당첨';\n"
                   + m.group(2) + "}" + m.group(1), s, count=1)
    if n:
        notes.append("canRecheck 추가")
s, n = re.subn(r"const canCheck = !sms && isPendingTarget\(e\);", "const canCheck = !sms && canRecheck(e);", s)
if n:
    notes.append("canCheck 교체")
s, n = re.subn(r"\(smsCheck\(e\) \? '📩 문자 체크 수정' : '📩 문자 체크'\)",
               "(smsCheck(e) ? '📩 문자 체크 수정' : (annOf(e) === '미당첨' ? '✏️ 결과 바꾸기' : '📩 문자 체크'))", s)
if n:
    notes.append("버튼 문구")

# 5) 안전망: 위 패턴이 코드 모양 변화로 안 맞아도, 페이지 끝에서 title 없는 항목을 채워 검색 오류를 막는다
NET_MARK = "<!-- [fix] safety-net -->"
if NET_MARK not in s and "</body>" in s:
    net = (NET_MARK + "\n<script>\n"
           "  try {\n"
           "    if (typeof ENTRIES !== 'undefined' && Array.isArray(ENTRIES)) {\n"
           "      ENTRIES.forEach(function (e) {\n"
           "        if (typeof e.title !== 'string' || !e.title) e.title = (e.org ? '[' + e.org + '] ' : '') + (e.name || ('#' + e.id));\n"
           "        if (!e.date && e.appliedDate) e.date = e.appliedDate;\n"
           "        if (e.detail == null && e.note) e.detail = e.note;\n"
           "        if (e.cat == null) e.cat = '';\n"
           "      });\n"
           "    }\n"
           "  } catch (err) {}\n"
           "</script>\n")
    i = s.rindex("</body>")
    s = s[:i] + net + s[i:]
    notes.append("안전망 스크립트")

if s != orig:
    open(PATH, "w", encoding="utf-8").write(s)
    print("수정 적용:", ", ".join(notes))
else:
    print("이미 모두 적용되어 있음")
