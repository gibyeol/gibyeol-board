# 크리스마스 초안 — 빈칸 채우기 진행 기록 (2026-11-27 새벽, 하위 작업)

지시: review.md의 빈칸(랭킹·할인 코드·다이소 쏠림·A to Z 빈칸·데이터 파일 분리) 채우기. 원두 허용 [7eb4ec94#2712] "전부 허용해 아직 사용량 많이 남았어 작업 계속해".
시각은 서버 `TZ=Asia/Seoul date` 기준.

## 단계
- [x] 1. 원문 수집(01:31~01:36 KST): 새로 열린 호스트에서 텍스트 29건(기사·보도자료 28 + 다이소 재고 페이지 껍데기 1) → wondu-archive `staging/overnight-2026-11-27/raw/christmas/` (커밋 253fee7)
- [x] 2. 데이터 파일 `christmas-data.json` + 생성기 `gen_christmas_block.py` (트렌드 칸을 데이터에서 만듦)
- [x] 3. christmas.md 고침(트렌드 칸 = 생성기 출력, 코어·더 보기 칸 보강) + sources.md
- [x] 4. review.md 다시 판정, 원두 결정 목록

## 이번에 확인된 접근 상태 (01:3x KST)
- 열림: viva100, techm, news2day, shinsegaegroupnewsroom, biz.heraldcorp, www.sedaily(m.sedaily는 안 열림), segye, view.asiae(가끔 끊김), ajunews, etnews, edaily, prdm.daisomall(빈 껍데기 HTML).
- 안 열림(이번에): koreatimes, koreaherald, mediahub.seoul.go.kr, english.visitseoul.net, daiso.co.kr — 어젯밤엔 열렸던 곳. 어젯밤 받은 원문은 보관소에 있으므로 기존 숫자는 그대로 둠.
- 안 열림: 호텔·백화점·이마트·11번가·까사미아·롯데 공식 사이트(000), 올리브영 글로벌(사이트 자체 403 'Access restricted').

## 끝난 상태 (01:5x KST)
- 커밋: 01581f5(데이터·생성기), cad54cd(페이지), 45353f9(sources), 이 커밋(review·progress). 보관소: 253fee7(원문), 스크린숏 커밋.
- 남은 빈칸·원두 결정은 review.md 끝 두 절.

## 2026-12-01 사실 갱신 (하위 작업, 15:14~15:24 KST)
지시: 원두 "18. 가"(크리스마스 초안: 지금 검토 후 공개) [7eb4ec94#7307] — 한국어 초안 사실만 오늘 기준으로(번역·공개·사이트 통합 안 함). 브랜치 content/christmas-2026-12-01(초안 파일은 claude/determined-euler-xsz86i의 drafts/christmas/를 가져옴).
- [x] 1. 끝난 항목 정리: 11번가 띠·트레이더스 상품 줄·트레이더스 할인 팁 뺌, 풀만 예약 혜택 '끝남'. 뺀 줄은 데이터 `ended`에 기록
- [x] 2. 남은 행사 다시 확인(VISIT SEOUL·서울문화포털·한강공원·신세계그룹 뉴스룸·헤럴드경제·코리아헤럴드), 빈칸 일부 채움, 새 행사 2개(서울광장 트리·강남 미디어 윈터 페스타) — sources.md A3(S39~S52)
- [x] 3. 생성기 실행(오류 없음), review.md '2026-12-01 사실 갱신' 절
- 원문 텍스트: 작업 공간 scratchpad/xmas-raw-1201/ (세션 끝나면 사라짐, wondu-archive 보관은 아직 안 함)
- 남은 일: 12/2 이마트 할인 끝난 뒤 손으로 쓴 곳 고치기(review.md 해당 절), 독립 재검토

## 2026-12-01 공개 준비 (하위 작업, 4개 언어·사이트 통합, 공개 안 함)
지시: 원두 "1 가, 2가, 3가, 4. 판매순위 안나와" [7eb4ec94#7351], "PC 웹페이지 기준 한화면에 내용이 다끝나야된다고 생각해봐." [7eb4ec94#1722], 이마트 할인 12/2 끝 → 이마트 관련 손으로 쓴 4곳·상품 줄 뺌.
- [x] 데이터: 이마트 띠·상품 2줄·어드벤트 '첫 칸' 띠 → `ended`, 딸무크 상품 줄 → `moved_to_more`(케이크 표에만), 링크 2개 정리(`removed_links`), 읽기 문구
- [x] ko: content/ko/christmas.md(머리말 verified_note), draft <style> → static/proto.css, 사진 → static/photo + data/photos.json
- [x] build.py: verified_note(바이라인 문구 바꿈), GUIDE_GROUPS 쇼핑 묶음에 christmas
- [x] en·ja·zh-tw 번역(scratchpad/xshot/tr.py로 한국어판 조각 치환 — 링크·숫자 칸 그대로)
- [x] 빌드·링크·스크린숏·PC 한 화면 측정·다른 페이지 dist 비교 → 보고 scratchpad/rev5/X2-christmas.md
- 남은 일: 독립 검토, 원두 공개 승인(approved 줄은 승인 뒤)
- [x] 2차 수정(부모 지시): 2(가)는 '일부' → 딸무크 상품 줄을 첫 화면에 되돌림(moved_to_more 해제), 4개 언어 반영, 넘친 en·ja는 번역 문구만 줄여 1280×800 안(ko 724·en 793·ja 789·zh 734px)
