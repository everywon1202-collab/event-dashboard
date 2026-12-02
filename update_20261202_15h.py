#!/usr/bin/env python3
"""2026-12-02 15:00 당첨자 발표 확인(1~3조) 결과를 index.html 에 반영한다.

- 확정 미당첨 12건(대시보드 13행 — 전통공연예술진흥재단은 #335·#892 두 행이 같은 이벤트)
- 상단 정적 숫자·기준일 갱신, SCHEDULES 에 12/02 확인 완료 이력 추가
"""
import json
import re
from collections import Counter

PATH = "index.html"

text = open(PATH, encoding="utf-8").read()
m = re.search(r"const ENTRIES = (\[.*?\]);", text, re.S)
entries = json.loads(m.group(1))
byid = {e["id"]: e for e in entries}

LOSE = {
    315: "12/02 15:00 확인 — 심평원 블로그 당첨자 100명 명단(이름 마스킹·뒷자리) 대조, 해당 이름·번호 없음 → 미당첨 (경품 개별 발송)",
    453: "12/02 15:00 확인 — 생생부천 공지 12-02 당첨자 발표 첨부(50명) 대조, 명단에 없음 → 미당첨 (쿠폰 12/06까지 개별 문자)",
    428: "12/02 15:00 확인 — 핸썹TV 유튜브 당첨자 발표 게시물 10명 핸들 대조, 해당 핸들 없음 → 미당첨",
    434: "12/02 15:00 확인 — 인천시 유튜브 당첨자 발표(50명·연락처 뒷자리) 전수 대조, 해당 번호 없음 → 미당첨",
    390: "12/02 15:00 확인 — 백호돌이TV 유튜브 당첨자 발표 30명 핸들 대조, 해당 핸들 없음 → 미당첨",
    609: "12/02 15:00 확인 — 산업통상부 유튜브 당첨자 발표 30명 핸들 전수 대조, 해당 핸들 없음 → 미당첨 (경품 12/11 발송 예정)",
    400: "12/02 15:00 확인 — 축사로 공지 12-02 당첨자 발표 100명(이름 마스킹·뒷자리) 대조, 해당 이름·번호 없음 → 미당첨",
    330: "12/02 15:00 확인 — 부산시보 11월호 결과발표(12/01 13시) 당첨자 30명 명단 대조, 해당 이름 없음 → 미당첨",
    325: "12/02 15:00 확인 — 군포시 유튜브 당첨자 발표 90명(상품권 20·버거세트 70) 핸들 대조, 해당 핸들 없음 → 미당첨",
    335: "12/02 15:00 확인 — 재단 유튜브 당첨자 발표 20명(핸들·번호 4자리) 대조, 해당 핸들·번호 없음 → 미당첨 (선물 12/01 발송)",
    892: "12/02 15:00 확인 — #335와 같은 이벤트 발표(20명) 명단 대조, 해당 핸들·번호 없음 → 미당첨",
    533: "12/02 15:00 확인 — 농식품정보누리 당첨자발표 56번(12-02) 40명 명단 대조, 해당 이름·번호 없음 → 미당첨 (쿠폰 12/04부터 발송)",
    424: "12/02 15:00 확인 — 8회 발표 게시물(당첨 10명) 핸들 대조, 해당 핸들 없음 → 미당첨 확정 (정보 제출 기한 12/09 대상 아님)",
}

ANN_NOTE = {
    315: "12/02 15:00 — 심평원 공식 블로그 【HIRA이벤트】SNS 만족도 조사 게시물 본문 당첨자 100명 명단 대조 → 미당첨 (blog.naver.com/ok_hira/224491072216)",
    453: "12/02 15:00 — 생생부천 공지 19번 「(이벤트 당첨자 발표) 스마트 안전 퀴즈!」 12-02 등록, 첨부 50명 명단 대조 → 미당첨 (news.bucheon.go.kr)",
    428: "12/02 15:00 — 핸썹TV 유튜브 커뮤니티 당첨자 발표(10명) → 미당첨 (youtube.com/@bucheoncity/posts)",
    434: "12/02 15:00 — 인천시 유튜브 커뮤니티 당첨자 발표(50명) → 미당첨 (youtube.com/@icncityhall/posts)",
    390: "12/02 15:00 — 백호돌이TV 유튜브 커뮤니티 당첨자 발표(30명) → 미당첨 (youtube.com/@kspotiger/posts)",
    609: "12/02 15:00 — 산업통상부 유튜브 커뮤니티 당첨자 발표(30명) → 미당첨 (youtube.com/@motirkorea/posts)",
    400: "12/02 15:00 — 축사로 공지 15번 「당첨자 발표」(12-02 등록, 100명) → 미당첨 (chuksaro.nias.go.kr)",
    330: "12/02 15:00 — 부산시보 11월호 이벤트 상태 '결과발표'(12-01 13:00), 상세 30명 명단 → 미당첨 (busan.go.kr/news/event)",
    325: "12/02 15:00 — 군포시 유튜브 커뮤니티 당첨자 발표(90명) → 미당첨 (youtube.com/@gunpocity/posts)",
    335: "12/02 15:00 — 전통공연예술진흥재단 유튜브 커뮤니티 당첨자 발표(20명) → 미당첨 (youtube.com/@gongzindan/posts)",
    892: "12/02 15:00 — #335와 같은 이벤트 발표(20명) 명단 대조 → 미당첨",
    533: "12/02 15:00 — 농식품정보누리 당첨자발표 56번(12-02 등록, 40명) → 미당첨 (foodnuri.go.kr)",
    424: "12/02 15:00 — 경남문화예술진흥원 유튜브 커뮤니티 8회 당첨자 발표(10명) → 미당첨 (youtube.com/@gcaf8600/posts)",
}

for eid, note in LOSE.items():
    e = byid[eid]
    e["status"] = "미당첨"
    e["ann"] = "미당첨"
    e["annStatus"] = "미당첨"
    e["annNote"] = ANN_NOTE[eid]
    base = (e.get("detail") or "").rstrip()
    if "12/02 15:00 확인" not in base:
        e["detail"] = (base + " | " if base else "") + note

text = text[: m.start(1)] + json.dumps(entries, ensure_ascii=False) + text[m.end(1):]

# ── SCHEDULES: 12/02 확인 완료 이력 추가 ──────────────────────
sm = re.search(r"(    const SCHEDULES = )(\[.*?\])(;\n)", text, re.S)
scheds = json.loads(sm.group(2))
new_1202 = {
    "date": "2026-12-02 (수) 15:00 확인 완료 — 미당첨 12 · 개별 문자 5 · 미게시 9",
    "items": [
        "건강보험심사평가원 SNS 채널 만족도 조사 → 미당첨 (명단 100명 대조)",
        "부천시 생생부천 스마트 안전 퀴즈 → 미당첨 (명단 50명 대조)",
        "부천시 핸썹TV 수능 금지곡 월드컵 → 미당첨 (당첨 10명 핸들)",
        "인천광역시 영상미디어 시민 만족도 조사 → 미당첨 (명단 50명 대조)",
        "국민체육진흥공단 백호돌이TV 국립스포츠박물관 원픽 유물 → 미당첨 (30명 핸들)",
        "산업통상부 수출코리아 쇼츠 몰아보기 → 미당첨 (30명 핸들)",
        "국립축산과학원 축사로 낱말퍼즐 → 미당첨 (명단 100명 대조)",
        "부산광역시 부산시보 11월호 다른그림 찾기 → 미당첨 (명단 30명 대조)",
        "군포시 유튜브 '최애 코너를 찾아라' → 미당첨 (90명 핸들)",
        "전통공연예술진흥재단 릴레이 한판! 퀴즈 → 미당첨 (20명 대조)",
        "농식품정보누리 2026 이용자 만족도 조사 → 미당첨 (명단 40명 대조)",
        "경남문화예술진흥원 문화ON마당 8회 → 미당첨 (10명 핸들)",
        "경기연구원·국립인천해양박물관·대구 북구·한국고용정보원·한국마사회 KRBC → 개별 문자·메일 미수신(공개 명단 없음)",
        "K-water 히어로BANG 네컷사진 → 유튜브 대댓글 방식, 확인 불가",
        "미게시 9건(단양군·당진시·한국화학연구원·투어고인사이트 4호·한강유역환경청·한국어촌어항공단·대구 남구청·경남교육청·한국임업진흥원) → 12/03 15:00 이월",
        "인천 미추홀구시설관리공단·괴산군장애인복지관 → 공식 발표·쿠폰 발송 12/04",
    ],
}
idx = next((i for i, s in enumerate(scheds) if str(s.get("date", "")).startswith("2026-12-03")), len(scheds))
scheds.insert(idx, new_1202)
text = text[: sm.start(2)] + json.dumps(scheds, ensure_ascii=False) + text[sm.end(2):]

# ── 상단 정적 숫자 갱신 ───────────────────────────────────────
entries2 = json.loads(re.search(r"const ENTRIES = (\[.*?\]);", text, re.S).group(1))


def ann_of(e):
    if e.get("status") == "예정":
        return "예정"
    if e.get("ann"):
        return e["ann"]
    s = e.get("status")
    if s == "제외":
        return "제외"
    if s == "마감":
        return "마감"
    return "배송대기" if s == "배송 대기" else "발표대기"


c = Counter(ann_of(e) for e in entries2)
checked = c["당첨"] + c["미당첨"] + c["발표연기"] + c["개별문자"]
sub_all = [e for e in entries2 if e.get("status") not in ("예정", "제외", "마감")]
today_all = [e for e in sub_all if e.get("date") == "2026-12-02"]
partial = [e for e in entries2 if e.get("status") == "부분 완료"]
cat = lambda arr, k: sum(1 for e in arr if e.get("cat") == k)
print("counts", dict(c), "checked", checked, "총제출", len(sub_all), "오늘", len(today_all))


def sub1(pattern, value, count=1):
    global text
    text2, n = re.subn(pattern, value, text, count=count)
    if n < 1:
        print("WARN anchor miss:", pattern[:70])
    text = text2


STAMP = "2026-12-02 15:20 (KST)"
sub1(r'<span class="date" id="headerDate">기준일 [^<]*</span>',
     f'<span class="date" id="headerDate">기준일 {STAMP}</span>')
sub1(r"setText\('headerDate', '기준일 [^']*'\)", f"setText('headerDate', '기준일 {STAMP}')")

sub1(r'<div class="num c-green" id="allTotal">\d+</div>',
     f'<div class="num c-green" id="allTotal">{len(sub_all)}</div>')
sub1(r'<div class="sub1" id="allSub1">[^<]*</div>',
     f'<div class="sub1" id="allSub1">설문·투표 {cat(sub_all, "설문·투표")} · 이벤트 {cat(sub_all, "이벤트")} · 공모전 {cat(sub_all, "공모전")}</div>')
sub1(r'<div class="sub2" id="allSub2">[^<]*</div>',
     f'<div class="sub2" id="allSub2">무료샘플 {cat(sub_all, "무료샘플")} · 삼성닷컴 {cat(sub_all, "삼성닷컴")}' + (f' · 부분 완료 {len(partial)}' if partial else '') + '</div>')
sub1(r'<div class="num c-green" id="todayTotal">\d+</div>',
     f'<div class="num c-green" id="todayTotal">{len(today_all)}</div>')
sub1(r'<div class="sub1" id="todaySub1">[^<]*</div>',
     f'<div class="sub1" id="todaySub1">설문·투표 {cat(today_all, "설문·투표")} · 이벤트 {cat(today_all, "이벤트")} · 공모전 {cat(today_all, "공모전")}</div>')
sub1(r'<div class="num c-orange" id="pendingTotal">\d+</div>',
     f'<div class="num c-orange" id="pendingTotal">{c["발표대기"]}</div>')
sub1(r'<div class="sub1" id="pendingSub1">[^<]*</div>',
     '<div class="sub1" id="pendingSub1">다음 확인 12/03 15:00 (오늘 미게시 9건 이월) · 12/04 15:00 (미추홀·괴산)</div>')
sub1(r'<div class="num c-blue" id="annTotal">\d+</div>',
     f'<div class="num c-blue" id="annTotal">{checked}</div>')
sub1(r'<div class="sub1" id="annSub1">[^<]*</div>',
     f'<div class="sub1" id="annSub1">당첨 {c["당첨"]} · 미당첨 {c["미당첨"]} · 연기 {c["발표연기"]} · 개별문자 {c["개별문자"]}</div>')
sub1(r'<span id="annResultTitle">발표 확인 결과 \(\d+건\)</span>',
     f'<span id="annResultTitle">발표 확인 결과 ({checked}건)</span>')
sub1(r"(<button class=\"chip\" data-ann=\"확인완료\" onclick=\"setAnn\('확인완료', this\)\">확인 완료 )\d+",
     r"\g<1>" + str(checked))
for key, label in [("당첨", "🎉 당첨 "), ("미당첨", "미당첨 "), ("발표연기", "발표연기 "), ("개별문자", "개별문자 "), ("발표대기", "발표대기 ")]:
    sub1(r"(<button class=\"chip\" data-ann=\"" + key + r"\" onclick=\"setAnn\('" + key + r"', this\)\">" + re.escape(label) + r")\d+",
         r"\g<1>" + str(c[key]))

# ── 12/02 미니 이력 행 ─────────────────────────────────────────
sub1(r'<div class="mini-row"><span class="mini-tag c-blue">12/02\(수\)</span><span class="mini-desc">[^<]*</span></div>',
     '<div class="mini-row"><span class="mini-tag c-green">12/02(수) 15:00 확인</span><span class="mini-desc">미당첨 12건 확정(심평원·생생부천·핸썹TV·인천시·백호돌이·수출코리아·축사로·부산시보·군포·전통공연·농식품누리·경남문화) · 개별 문자·대댓글 6건 · 미게시 9건 → 12/03 이월</span></div>')
sub1(r'<div class="mini-row"><span class="mini-tag c-blue">12/03\(목\)</span><span class="mini-desc">[^<]*</span></div>',
     '<div class="mini-row"><span class="mini-tag c-blue">12/03(목)</span><span class="mini-desc">한국관광공사 DMZ 평화관광 테마관 (올리브영 1만원 100명) · 12/02 미게시 9건 이월(단양군·당진시·화학연구원·투어고4호·한강유역환경청·어촌어항공단·대구남구·경남교육청·임업진흥원)</span></div>')
sub1(r'<div class="mini-row"><span class="mini-tag c-blue">12/04\(금\)</span><span class="mini-desc">[^<]*</span></div>',
     '<div class="mini-row"><span class="mini-tag c-blue">12/04(금)</span><span class="mini-desc">미추홀구시설관리공단(공식 발표일) · 괴산군장애인복지관(쿠폰 문자) · 청년정책 홍보 캠페인(문상 1만원 등) · 부산 영도구 SNS(배민 2만원 20명) · 전남도박 퀴즈(개별 연락) · 동대문오락실·BHC 치킨</span></div>')

open(PATH, "w", encoding="utf-8").write(text)
print("written", len(text))
