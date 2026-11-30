# 독립 검토·원문대조표: 개인정보 페이지 제휴 스크립트 쪽수 정정 (2026-11-30)
검토자: 작성자가 아닌 하위 작업(Claude). 외부 접속 없음.

## 독립 검토 결과 — 통과
1. 쪽수(확실): dist에서 tpembars 있는 페이지 en 13·ko 12·ja 13·zh-tw 13 = 원본 `disclosure: yes` 수와 같음. ko만 12인 이유: content/ko/ktx-busan.md에 disclosure 없음. en·ja·zh-tw ktx-busan은 bc4c17c(11/27)에서 disclosure yes → 11/27부터 실제 13, 페이지에는 12였음.
2. 예시(공항·eSIM·쇼핑)가 그 페이지들에 실제로 있음.
3. 번역 3개 뜻 같음(검토자 언어 판단, 원어민 검토 아님).
4. diff는 en·ja·zh-tw privacy.md 3개, 파일마다 updated·숫자·최종 변경 문장 3줄뿐.
5. 별도 확인: 자체 쿠키 없음·동의 후 불러오기·GPC·의견 양식 저장 항목·Turnstile·글꼴·Skimlinks 없음 — 코드와 맞음. Cloudflare Web Analytics 문장은 저장소에 토큰이 없어 코드로는 확인 못 함 → Claude가 공개 페이지에서 cloudflareinsights beacon 로드 확인(Pages 대시보드 주입).
   - 오해 소지(원두 판단, 이번 범위 밖): buy-from-home은 본문에 직접 쓴 광고 안내가 있으나 스크립트는 안 불러옴 → '안내가 있는 페이지'로 세면 14(ko 13).

## 원문대조표
| 원두 원문 | 반영 |
|---|---|
| "개인정보 페이지는 사실대로 수정해" [7eb4ec94#6701] | 반영 — 빌드 결과로 센 실제 쪽수로 en·ja·zh-tw 12→13, ko는 실제 12라 그대로 |
