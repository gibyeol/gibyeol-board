# Skimlinks 문구·스크립트 삭제 (2026-11-29)

계기: Skimlinks 심사 거절 메일(원두 화면) — "decided that your website is not suitable for Skimlinks at this time".
원두 결정: Claude 안 "(가) 문구와 스크립트를 지우기" → "가로 진행해" [7eb4ec94#6328]

## 바꾼 것
- data/site.json: 쿠키 안내 문구 4개 언어에서 Skimlinks 삭제, defer_scripts.disclosure에서 skimlinks.js 삭제
- content/{ko,en,ja,zh-tw}/disclosure.md: "Travelpayouts와 Skimlinks의 스크립트" → "Travelpayouts의 스크립트", updated 2026-11-29
- content/{ko,en,ja,zh-tw}/privacy.md: 쇼핑 제휴 스크립트(Skimlinks) 줄 삭제, 마지막 변경 줄 갱신, updated 2026-11-29, en "These affiliate scripts"→"This affiliate script"

## 독립 검토 (작성자 아님, 2026-11-29 23:3x) — 판정: 통과
- 저장소·빌드 결과 전체에 skimlinks·skimresources 남은 곳 없음, 동의 뒤 불러오는 스크립트는 tpembars.com(Travelpayouts) 하나
- 4개 언어 같은 뜻·앞뒤 문장 맞음. 다듬을 것 2개(en 복수형, ja 一部の旅行関連リンク)와 privacy 마지막 변경 줄 → 반영(반영 뒤 재검토는 안 함, Claude 빌드 확인)
- 이번 범위 밖(원두 판단): privacy의 '12개 페이지'가 실제(en·ja·zh-tw 13쪽, ko 12쪽)와 다름

## 원문대조표
| 원두 원문 | 반영 |
|---|---|
| "가로 진행해" [7eb4ec94#6328] — (가) 문구와 스크립트를 지우기 | 반영: 스크립트 목록·쿠키 안내·수익 구조·개인정보 4개 언어에서 삭제 |
| "1. 불확실한 정보를 올리면 안돼는건 모든 곳에 적용이야." [7eb4ec94#2954] | 반영: 거절된 Skimlinks를 쓰는 것처럼 적힌 문장 삭제 |
