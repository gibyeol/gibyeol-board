# 독립 검토: 검색 고치기 2차 (seo/round2-2026-12-01)

- 대상: 작업 폴더 `scratchpad/seo2`, 브랜치 `seo/round2-2026-12-01`, 커밋 1fba7dc, `git diff origin/main..HEAD` 38개 파일
- 검토자: 독립 검토(작성자 아님). 파일은 고치지 않았고 판정만 함.
- 방법: diff 전체 읽기, 사진 4장 직접 열어 보기, 저장소 사본에서 `python3 build.py`를 이 브랜치와 origin/main 두 번 돌려 dist 161개 HTML을 기계 비교, 새 링크·문장마다 링크 대상 페이지 원문 대조.
- 판정 표기: 통과 / 불합격(공개 전에 고쳐야 함) / 지적(고치면 좋음, 막지는 않음)

## 요약

| 기준 | 판정 |
|---|---|
| A. 새 문장의 사실 근거 | 통과 (1건 지적: 제주 '가장 온화' 표현의 언어별 강도 차이) |
| B. 4개 언어 뜻·자연스러움 | 지적 3건 (en·ja winter 문장 어색, ja·zh 이름 예시 현지화) |
| C. 사진 대체 글(alt) | 통과 (1건 경미 지적) |
| D. 빌드·dist 검사 | **불합격 1건**: fetchpriority 바꾸기가 '본문 첫 사진'이 아니라 '첫 lazy 사진'을 바꿔서 40쪽에서 엉뚱한 사진, 8쪽에서 2개, 4쪽에서 접힌 상자 안 사진에 붙음. 나머지(빌드·링크·마크다운·robots·네이버 태그) 통과 |
| E. 억지 링크·광고 느낌 | 지적 1건 (이름 도구 문장, 특히 first-trip 위치) |
| F. 그 밖의 버그 | 지적 1건 (alt만 바꾼 쪽의 modified 날짜 처리 불일치, 영향 작음) |

---

## A. 새 문장의 사실 근거 — 통과 (지적 1)

| 새 문장 (ko 기준, 4개 언어 같은 줄) | 근거 위치 | 판정 |
|---|---|---|
| getting-around: "콘서트가 끝난 밤엔 수천 명이 한꺼번에 같은 역으로 가요" (content/ko/getting-around.md:87) | content/ko/concert-trip.md:83 "수천 명이 한꺼번에 같은 역으로 가요", 근거 수치 :67 KSPO돔 약 1만 5천 석, :69 고척 약 2만 명 | 통과 |
| getting-around: "KSPO돔에서 붐비는 역을 피해 돌아오는 길은 [서울 콘서트 가이드]에" | concert-trip.md:67 "NOL World 안내대로 한성백제역(걸어서 약 20분)이나 몽촌토성역(약 23분)으로 가면 올림픽공원역 인파를 피할 수 있어요", :30 | 통과 |
| seoul-areas: "공연장별 숙소와 가는 길, 외국인이 표를 사는 법은 [서울 콘서트 가이드]에" (seoul-areas.md:78) | concert-trip.md:87~90 '공연장별 숙소', :65~75 공연장 가는 법, :34~49 '외국인이 표를 사는 법' | 통과 |
| seoul-areas: "숙소를 정한 뒤 [첫 서울 여행 3박 4일]로 날짜별 일정" (seoul-areas.md:91) | first-trip은 날짜별 일정 페이지(first-trip.md:3 description) | 통과 |
| palaces: "궁과 북촌을 하루에 넣은 첫 서울 나흘 일정은 [첫 서울 여행 3박 4일]에" (palaces.md:94) | first-trip.md:12(2일차 창덕궁→북촌), :50~61(오전 궁궐, 늦은 오전 북촌) | 통과 |
| winter: "덜 추운 겨울을 원한다면 제주가 한국에서 겨울이 가장 온화한 편이에요. 서울 김포공항에서 비행기로 가요." (winter.md:37) | jeju.md:68 "제주는 겨울에 한국에서 가장 온화한 편이고" + 기상청 2025년 겨울 평균 최고기온(서귀포 13.6°C, 제주 11.2°C), :24~26 김포 출발 | 통과(ko). **지적**: 아래 참고 |
| winter: "가는 법과 차 없이 다니는 법은 [한국 여행에 제주 더하기]에" | jeju.md:24 '가는 법', :34 '차 없이 다니기' | 통과 |
| first-trip: "제주를 더하고 싶다면 김포에서 비행기로 가고, 서울 숙소를 잡을 때 비행기도 같이 예매하세요" (first-trip.md:89) | jeju.md:4 lede "김포에서 날아가고, 생각보다 일찍 예매하고", :80 "서울 숙소 예약하는 날 김포–제주 비행기도 같이 잡아요" (en/ja/zh도 :81에 같은 내용) | 통과 |
| first-trip·palaces: "[내 이름, 나라별로]에 Sophia처럼 '지혜'를 뜻하는 이름을 넣으면, 그 이름의 이야기가 경복궁까지 이어져요" (first-trip.md:59, palaces.md:18) | static/name-data.js:9 `sophia … m: wisdom … ch: 'wisdom'`, :105~110 wisdom 사슬 2번째 단계 "경복궁 수정전은 집현전이 있던 자리에 서 있어요"(link /palaces/), static/name-world.js:115 `r: 'KR', chain: 'wisdom'`, static/name.js:534~541(라틴 이름이면 세계 목록의 한국 항목에 이 사슬을 붙임) | 통과. 사슬은 경복궁 뒤 광화문·한글박물관·인사동까지 이어지므로 "경복궁까지"는 끝점이 아니라 '경복궁을 지나간다'는 뜻으로는 맞음 |
| about: "Nadri가 어디서 수수료를 받는지, 그 수수료가 바꾸지 않는 것은 [Nadri의 수익 구조]에" (about.md:27) | content/ko/disclosure.md '제휴 링크'(Travelpayouts→클룩·Yesim, Awin→스타일바나), '수수료가 바꾸지 않는 것' 절 | 통과 |
| privacy: "Nadri가 어느 파트너와 제휴하고 있는지는 [Nadri의 수익 구조]에" (privacy.md:22) | disclosure.md 같은 문단에 파트너 이름 나열 | 통과 |

**지적 A-1 (제주 '가장 온화' 강도 차이):** ko는 "가장 온화한 **편**"(완화 표현)인데 ja "冬の韓国で**いちばん**穏やかで"(content/ja/winter.md:37), zh-tw "韓國冬天**最溫和的地方**"(content/zh-tw/winter.md:37)는 단정, en "the mild corner of Korea"(content/en/winter.md:37)는 그 중간. 근거로 걸린 기상청 수치는 제주·서귀포 값뿐이고 다른 지역과 비교한 출처는 jeju 페이지에도 없음. 이 단정 표현은 ja/zh-tw jeju.md:69에 이미 있던 것을 그대로 가져온 것이지만, 이번에 새 페이지(winter)로 퍼짐. 원칙 "불확실한 정보를 확실하게 말하면 안 된다"[7eb4ec94#2931] 기준으로 ja·zh 새 문장은 ko처럼 완화("いちばん穏やかな方" / "算是韓國冬天最溫和的地方")하거나 비교 출처를 다는 것을 권함.

## B. 4개 언어 뜻·자연스러움 — 지적 3

뜻은 10개 문장 모두 4개 언어가 같음(위 A 표의 각 줄을 en/ja/zh-tw 같은 줄 번호에서 대조). 차이·어색한 곳:

- **B-1 en winter 어색** (content/en/winter.md:37): "If you would rather have a milder winter, Jeju is the mild corner of Korea in winter, a flight from Seoul's Gimpo Airport." — milder/mild, winter/winter 반복, 쉼표로 이어 붙인 문장. 예: "For a milder winter, Jeju is usually the mildest part of Korea, a short flight from Seoul's Gimpo Airport."(A-1 완화 표현도 같이 반영)
- **B-2 ja winter 어색** (content/ja/winter.md:37): "寒さを抑えたいなら" — '추위를 억누르고 싶다면'으로 읽혀 부자연스러움. "寒さを避けたいなら" 또는 "少しでも暖かい冬がいいなら"가 자연스러움.
- **B-3 ko winter 이중 주어** (content/ko/winter.md:37): "제주가 한국에서 겨울이 가장 온화한 편이에요" → "제주는 한국에서 겨울이 가장 온화한 편이에요"가 매끄러움(경미).
- **B-4 ja·zh-tw 이름 예시 현지화** (content/ja/first-trip.md:59, palaces.md:18; zh-tw 같은 줄): 일본어·중국어 독자에게도 서양 이름 Sophia만 예로 듦. 이름 도구는 한자 智·慧·賢·哲도 같은 wisdom 사슬로 잇는다(static/name-data.js:102 `NADRI_KANJI_CHAIN`). README "Language versions are not machine-translated copies" 기준으로 ja는 「智子」「慧」 같은 예, zh-tw는 「慧」「智」 같은 예를 쓰는 편이 독자에게 맞음. (경미, 막지 않음)
- 경미: zh-tw getting-around.md:87 "上千人"(천 명 넘게)은 ko "수천 명"보다 약함. "數千人"이 원문과 같음.

## C. 사진 대체 글(alt) — 통과 (경미 지적 1)

사진 4장을 직접 열어 봄(webp→png 변환해 확인). 24개 alt 모두 빈 값("")에서 채워짐, 4개 언어 같은 뜻.

| 사진 | 실제 내용 | alt (ko / en) | 판정 |
|---|---|---|---|
| static/photo/express-cabin.webp | 파란 좌석이 두 줄로 놓인 열차 객실, 머리 덮개에 '공항철도', 끝 문에 EXPRESS. 출처 파일명 "Nearly empty Incheon Airport Railroad Express" | 공항철도 직통열차 객실의 좌석 / Seats inside the AREX Express train | 통과 |
| static/photo/tmoney-card.webp | T-money 카드 앞면 | 티머니 교통카드 / A T-money transit card | 통과 |
| static/photo/arex-allstop-concourse.webp | 공항철도 띠 간판 "Opposite side for Express train", 개찰구·발매기가 있는 지하 대합실. data/photos.json:616 subject "AREX all-stop (local) train concourse, T1 Station, B1" | 공항철도 일반열차 타는 곳으로 가는 통로 / Concourse leading to the AREX all-stop train | 통과. 경미 지적: 사진은 '통로'보다 개찰구 앞 대합실. "공항철도 일반열차 개찰구 앞 대합실"이 더 정확 |
| static/photo/limousine-6010.webp | 노란 공항 리무진 버스, 옆면·앞면에 6010 | 공항 리무진 버스 6010번 / Airport limousine bus 6010 | 통과(사진에 보이는 그대로) |

위치: content/ko/airport-to-seoul.md:16(express-cabin), :19(arex-allstop-concourse, limousine-6010), :245(tmoney-card), :314(express-cabin), content/ko/seoul-subway.md:110(tmoney-card). en/ja/zh-tw 같은 줄.

## D. 빌드·dist 검사 — 불합격 1 (나머지 통과)

| 항목 | 결과 | 판정 |
|---|---|---|
| `python3 build.py` | "built 160 pages", 오류 없음 | 통과 |
| 새 링크가 모두 있는 페이지로 가는가 | 새 링크 대상 32개 경로(4개 언어 × concert-trip·first-trip·jeju·name·disclosure + 같은 문단의 기존 링크) 모두 dist에 index.html 있음. 페이지별 링크 수를 origin/main 빌드와 비교: 40개 (출발 페이지→대상) 쌍 모두 1개씩 늘어남 | 통과 |
| 마크다운 글자 그대로 남은 곳 | 바뀐 9종 × 4개 언어 = 36쪽 렌더 결과에서 `](/`, `**`, `{{`, `[..](` 0건 | 통과 |
| **첫 이미지 fetchpriority, 페이지당 최대 1개** | build.py:680 `re.sub(r'(<img\b[^>]*?) loading="lazy"', r'\1 fetchpriority="high"', body_html, count=1)` 은 '본문 첫 `<img>`'가 아니라 '**loading="lazy"가 붙은 첫 `<img>`**'를 바꿈. 본문 첫 사진이 원래 lazy가 아닌(즉시 로딩) 페이지에서는 그 뒤 사진에 붙음. 바뀐 108쪽 중: **8쪽은 fetchpriority="high"가 2개** (seoul-subway, seoul-bus × 4개 언어: 이미 `fetchpriority="high"`인 히어로 사진(content/ko/seoul-subway.md:12, seoul-bus.md:11)을 건너뛰고 아래 용산역 발매기 사진·정류장 안내 화면에도 붙음). **40쪽은 첫 사진이 아닌 사진에 붙음** (위 8쪽 + daiso, convenience-store, duty-free, kbeauty-how-to-choose, olive-young, shopping-streets, skin-clinic, tax-refund × 4개 언어. 예: ko/convenience-store는 편의점 정면 사진 3장 뒤의 티머니 카드 사진, ko/olive-young은 매장 입구 사진 뒤의 성수동 거리 사진). **4쪽은 접힌 `<details class="tr-more">` 안 그림에 붙음** (duty-free × 4개 언어, 'duty-free-4.svg'): 안 보이는 그림을 lazy 없이 높은 우선순위로 내려받게 됨 | **불합격** |
| 의도대로 첫 사진에 붙은 페이지의 위치 | 108쪽 중 60쪽은 첫 사진 앞에 h2 소제목이 2개 이상(예: ko/everyday 5개, ko/ktx-busan 4개). 주석(build.py:678 "usually on screen at load")과 달리 첫 화면 밖일 가능성이 큼. 해가 크지는 않지만 '첫 화면 사진 빨리 띄우기' 효과는 확인되지 않음 | 지적 |
| 사진 없는 페이지에 영향 | 본문에 `<img>`가 없는 페이지(about, privacy, disclosure, name, 홈 등)는 네이버 태그 외 변화 없음(origin/main 빌드와 비교). 단, 사진 없이 SVG 그림만 있는 페이지(jeju, emergency, winter, palaces 등)도 첫 SVG에 fetchpriority가 붙음 | 통과(참고) |
| robots.txt 형식 | 끝부분: `User-agent: *` / `Allow: /` / `Sitemap: https://nadri.net/sitemap.xml` / 빈 줄 / `#DaumWebMasterTool:…:…==` / 줄바꿈. 주석 줄이라 다른 크롤러 규칙에 영향 없음. build.py:818~819 | 통과 |
| 네이버 태그 | dist의 HTML 161개(404.html 포함) 모두 `</head>` 앞에 `naver-site-verification` 정확히 1개, 값 data/site.json과 같음 | 통과 |

## E. 억지 링크·광고 느낌 — 지적 1

- about·privacy→disclosure, getting-around·seoul-areas→concert-trip, palaces·seoul-areas→first-trip, first-trip·winter→jeju: 모두 앞 문장 주제(수수료·제휴, 막차·공연장 위치, 궁·북촌 순서, 일정 연장·추위)에 이어져 자연스러움. 통과.
- **지적 E-1 이름 도구 문장** (content/*/first-trip.md:59, content/*/palaces.md:18): 4개 언어 모두 같은 문장을 두 페이지에 넣음. first-trip에서는 '오전: 궁궐 하나'(:50) 그림 바로 뒤, '늦은 오전: 북촌'(:61) 앞에 끼어 시간순 일정 흐름을 끊음. 이름이 '지혜' 뜻인 일부 독자에게만 해당되는 문장이라 일정 안에서는 홍보 문장처럼 읽힘. palaces에서는 경복궁 문 그림(:16) 뒤라 주제는 맞지만 갑작스러움. 권고: first-trip은 2일차 끝이나 '더 보기' 위치로 옮기고, palaces는 경복궁 수정전(집현전 자리) 이야기와 묶어 "경복궁 수정전은 집현전 자리예요. 이름이 '지혜'를 뜻한다면 …"처럼 맥락을 주면 억지스러움이 줄어듦.

## F. 그 밖의 버그 — 지적 1

- **F-1 modified 날짜 처리 불일치**: alt만 바뀐 파일 중 ko/ja/zh-tw airport-to-seoul은 `modified: 2026-11-28` 그대로, ko seoul-subway는 modified 없음, en airport·seoul-subway와 ja·zh-tw seoul-subway는 원래부터 2026-12-01. 본문 문장을 바꾼 28개 파일은 모두 2026-12-01. alt만 바꾼 것은 날짜를 안 올린 것으로 보이며 결과적으로 sitemap lastmod 영향은 작음. 막지 않음.
- 빌드 영향 범위: build.py 변경은 4개 언어 전 페이지에 적용되어 이번 diff의 콘텐츠 파일 밖 페이지(daiso, duty-free 등 108쪽)의 HTML도 바뀜. 작성자 설명 2번("본문 첫 <img>")보다 영향이 넓다는 점을 공개 기록에 같이 적어야 함.

---

## 공개 전 반드시 고칠 것

1. **build.py:680 fetchpriority 바꾸기 고치기.** '본문의 첫 `<img>`'를 찾아, 그 태그에 `loading="lazy"`가 있을 때만 바꾸고, 이미 `fetchpriority`가 있거나 lazy가 없으면(즉시 로딩) 아무것도 하지 않게. `<details>` 안의 사진은 제외. 고친 뒤 확인할 것: 페이지당 `fetchpriority="high"` 최대 1개(seoul-subway·seoul-bus 8쪽), daiso·convenience-store·duty-free·kbeauty-how-to-choose·olive-young·shopping-streets·skin-clinic·tax-refund 32쪽은 변화 없음(첫 사진이 이미 즉시 로딩), duty-free 접힌 그림은 lazy 유지.
2. **ja·zh-tw winter 새 문장의 단정 표현 완화**(A-1): "いちばん穏やか"/"最溫和的地方"를 ko "가장 온화한 편"과 같은 강도로, 또는 비교 출처 추가. en 문장도 함께 다듬기(B-1).

고치면 좋은 것(막지 않음): B-2 ja "寒さを抑えたいなら", B-3 ko 이중 주어, B-4 ja·zh 이름 예시 현지화, C arex 사진 alt '통로'→'개찰구 앞 대합실', E-1 이름 도구 문장 위치, zh "上千人"→"數千人".

## 검토자 작업 기록 (숨기지 않음)

- 비교 빌드를 위해 `seo2` 폴더를 통째로 복사한 뒤 복사본에서 `git checkout origin/main`을 실행함. `seo2`는 git worktree라서 복사본의 `.git` 파일이 같은 worktree 정보를 가리켰고, 이 때문에 **`seo2` worktree의 HEAD가 잠시 origin/main(분리 상태)으로 바뀜**. 작업 파일(내용)은 바뀌지 않았음. 바로 `git symbolic-ref HEAD refs/heads/seo/round2-2026-12-01` + `git reset`(색인만, 파일 안 건드림)으로 되돌렸고, 확인 결과 브랜치 `seo/round2-2026-12-01`, HEAD 1fba7dc, `nothing to commit, working tree clean`. 브랜치 자체(1fba7dc)는 움직이지 않음. worktree의 HEAD 기록(reflog)에 이 이동이 남아 있음. 복사본 두 개의 `.git` 파일은 지움.
- 만든 임시 파일: scratchpad 아래 `seo2-review-build/`, `seo2-review-base/`(빌드 비교용 사본), `seo2-review-png/`(사진 확인용). 저장소에는 이 검토 파일 하나만 새로 만듦.

## 작성자 반영 (Claude, 2026-12-01, 커밋 65f76c0) — 재검토는 Claude 자체 점검
- 반드시 고칠 것 1 (build.py): 본문의 맨 첫 <img>가 lazy이고, 그 페이지에 fetchpriority가 아직 없고, 접힌 <details> 밖이며, 앞에 h2가 1개 이하일 때만 바꿈. 재빌드 결과: fetchpriority="high"가 2개 이상인 쪽 0, <details> 안 0, 1개인 쪽 32.
- 반드시 고칠 것 2 (winter 4개 언어): "가장 온화" 단정을 빼고 "남쪽 섬 제주도 생각해 보세요 … 제주의 겨울 날씨는 [제주]에" 식으로 바꿈(새 사실 없음).
- E: first-trip의 이름 도구 링크는 일정 흐름을 끊어서 4개 언어 모두 뺌. 이름 도구로 가는 본문 링크는 홈 + 궁궐 2곳이 됨.
- B: zh-tw getting-around "上千人" → "數千人".
- 안 고친 것: alt '통로'→'대합실'(경미), jeju 페이지 자체의 "가장 온화한 편"(이번 변경 전부터 있던 문장, 비교 출처 없음 → 다음에 고칠 것), en·ja 문장 원어민 검수 없음.

## 원문대조표
| 원두 원문 | 반영 |
|---|---|
| "가로 해 그리고 저 목표가 달성될때까지 모든 작업은 저 방향으로 움직여" [7eb4ec94#7115] | 반영: 검색 노출·검색 방문용 수정 |
| "해 번역도 그렇게 해" [7eb4ec94#7098] (검색 고치기 먼저) | 반영 |
| 불확실한 정보 금지 [7eb4ec94#2954] | 반영: 새 사실 없음, 제주 단정 문장 고침 |
| 공개 승인 "공개해" [7eb4ec94#7228] | 이 게이트 |
