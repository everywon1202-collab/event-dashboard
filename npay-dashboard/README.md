# 네이버페이 포인트 현황판

네이버페이 클릭·체류 포인트 적립 내역을 보여 주는 정적 대시보드입니다.
GitHub Pages: https://everywon1202-collab.github.io/npay-dashboard/ (전용 저장소) 또는
https://everywon1202-collab.github.io/event-dashboard/npay-dashboard/ (event-dashboard 저장소 내 사본)

- `index.html` — 화면 (요약 카드 · 일별 막대 차트 · 월 캘린더 · 필터/검색 · 상세 시트)
- `data.json` — 표시할 데이터. 매일 적립 루틴이 이 파일의 `days` 배열에 하루치를 추가하고 커밋·푸시하면 현황판에 반영됩니다.

## data.json 구조

```json
{
  "meta": {
    "account": "buttercup10",
    "updatedAt": "2026-12-01 07:44 KST",
    "routine": "매일 오전 10:30 클릭·체류 포인트 적립 루틴",
    "note": "총계는 실제 적립 완료된 건만 집계"
  },
  "days": [
    {
      "date": "YYYY-MM-DD",
      "opening": { "point": 3304, "money": 6552, "time": "07:29" },
      "closing": { "point": 3553, "money": 6552, "time": "07:44" },
      "items": [
        { "time": "07:31", "title": "항목명", "category": "포인트 쉽게 받기 (N클릭)", "amount": 15, "status": "적립" }
      ],
      "excluded": [
        { "title": "항목명", "status": "제외", "amount": 100, "reason": "제외 사유" }
      ],
      "unvisited": ["연금 혜택"]
    }
  ]
}
```

### 작성 규칙
1. **실제 적립 완료된 건만** `items`에 넣습니다. `items`의 `amount` 합계가 그날의 적립액이며, 화면의 총계는 `items`만 더해 자동 계산됩니다.
2. `excluded`(제외·미적립)는 `items`에 넣지 않습니다. 합계에 포함되지 않고, 화면의 "제외·미적립 항목 보기"와 상태 필터에만 나옵니다.
3. `time`은 포인트 내역에서 확인된 시각만 문자열로 적고, 모르면 `null`로 둡니다(화면에 "시각 미기록"으로 표시). 추정 시각을 적지 않습니다.
4. `status`는 `"적립"` / `"제외"` / `"미적립"` 중 하나입니다.
5. 새 날짜는 `days` 배열에 추가하면 날짜 오름차순으로 자동 정렬됩니다.
6. `meta.updatedAt`을 그날 작업 종료 시각(`YYYY-MM-DD HH:MM KST`)으로 갱신합니다.
7. 커밋 후 1~2분 안에 Pages에 반영됩니다.

## 확인
- JSON 문법 검사: `python3 -c "import json;json.load(open('data.json'))"`
