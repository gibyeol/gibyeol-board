# T1 번역 대조 보고 (10개 주제 × en·ja·zh-tw)

작업 폴더: /tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/trwt (브랜치 review/translations-2026-12-01), commit 안 함.
방법: ① 줄 단위로 숫자·링크를 기계 대조(스크립트) ② ko와 en·ja·zh-tw를 같은 줄끼리 나란히 놓고 처음부터 끝까지 읽음(머리말 title·description 포함, `updated`·`modified`·`approved` 줄은 손대지 않음).
판정자: Claude 자체 대조(독립 검토 아님). 한국어판(content/ko)은 한 글자도 고치지 않음(git diff 결과 ko 변경 0건).

## 파일별 고친 곳 (전 → 후)

### money
- ja: '카드가 통하지 않을 때' 끝에 ko "그 밖의 곳에서는 다른 브랜드 카드를 먼저, 그다음 현금이에요."가 없음 → 「それ以外の場所では、まず別ブランドのカード、それでもだめなら現金です。」 추가
- ja: 남은 원화 인용 「紙幣は次の旅行まで取っておくのもひとつの手です」(하나의 방법 — 약해짐) → 「紙幣は次の旅行用に取っておいてください」(ko "다음 여행용으로 두세요")
- zh-tw: 출처의 地球の歩き方 항목에 링크 없음 → ko와 같은 arukikata 기사 링크 추가(「換匯・ATM」)

### getting-around
- en·ja·zh 공통:
  - 첫 탑승 끝 "처음이라면 이 순서 그대로 해 보세요." 없음 → 추가
  - "이 페이지는 서울 교통이 처음이거나, 오랜만에 서울에 와서 바뀐 걸 확인하려는 분을 위해 썼어요." 없음 → 추가
  - "참고로 2026년 9월에 나온 기후동행패스(모두의카드)는 K-패스 기반 서울 주민용 제도라, 여행으로 온 사람에겐 해당이 없어요." 문단 통째로 없음 → 추가
  - 출처 '다시 열지 못한 것'에 "기후동행패스 출시(2026년 8월 27일)" 없음 → 추가
  - 현금 없는 버스: ko "한국 은행 계좌가 없다면 현실적이지 않아요" → 번역 "대부분 여행자에게 도움 안 됨/여행자에겐 현실적이지 않음"(조건 바뀜) → "한국 은행 계좌가 없으면 현실적이지 않음"
  - 택시 앱: ko "한국 번호와 국내 카드가 있다면 카카오 T 그대로, 해외 카드가 계속 막힌다면 k.ride" → 번역 "카카오 T는 한국용 본 앱, 카드 안 되면 k.ride"(조건 빠짐) → ko 조건대로
- en만:
  - 표 "Fast, signposted in English"(ko에 없는 '영어로') → "Fast and well signposted"
  - 외국인관광택시 "fixed fares from Incheon Airport" → "between Incheon Airport and Seoul"(ko 인천공항↔서울)

### e-arrival-card
- en·ja·zh 공통: 가짜 사이트 절 "같이 오는 사람에게 알려 줄 때도 이 주소를 그대로 보내 주는 게 가장 안전해요." 없음 → 추가
- ja·zh: STEP 5 "이름 = 여권의 이름(Given name), 중간 이름까지" → '중간 이름까지' 없음 → 「ミドルネームも含めて」/「中間名也要填」 추가
- en:
  - 종이 신고서 "Incheon Airport describes the arrival card as required, in principle, for all foreigners who are not exempt"(ko에 없는 '면제 아닌') → "Incheon Airport says that, in principle, all foreigners must fill in an arrival card."
  - K-ETA와의 관계: ko 첫 문장 "서로 다른 제도예요" 없음 → "They are separate systems." 추가
  - "does not replace a customs or quarantine declaration"(ko에 없는 검역) → "a customs declaration"

### essentials
- ja·zh:
  - 전자입국신고서 "72시간 동안 유효하니, 항공편이 그보다 더 많이 바뀌면 다시 제출" → ja「フライトが大きく変わったら」/zh「航班如果大幅延誤」(기준 흐려짐) → ja「それ以上ずれたら」/zh「變動超過這個時間」
  - 기후동행카드 "서울 전용이니 주로 다른 지역에 머문다면 건너뛰세요" → 번역은 "서울 밖에서는 못 씀"만 → '주로 다른 지역에 머물면 건너뛰기' 추가
- en: 고친 곳 없음

### seoul-subway
- en:
  - 결제 방법 3가지 "1회용 승차권은 비상용이에요" 없음 → "a single ticket is for emergencies" 추가
  - 첫날 실수 "기후동행카드로 서울 밖이나 신분당선을 탐" → en "out of Seoul"만 → "or onto the Shinbundang Line" 추가
  - 첫날 실수 "막차 시각을 외워 두고 믿음. 그날그날 확인해요" → '그날그날 확인' 없음 → "Check it each day." 추가
  - 직통열차 "타기 전에 승차권을 따로 사요" 없음 → "buy a separate ticket before boarding" 추가
  - 더 자세히 "'하차 태그'와 '현금 충전'은 위 단계에서 따로 표시했어요" 없음 → 추가(ja·zh도 같은 문장 추가)
  - 기후동행카드 "인천공항1·2터미널역에서 내리는 건 돼요(그 역에서 타는 건 안 돼요)" → 괄호 없음 → "(but not board there)" 추가
  - 요금 "요금 계산은 지도 앱에 맡기고, 카드가 왜 싼지만 알면 돼요" → 뒷부분 없음 → 추가
  - 막차 "코레일 구간은 다를 수 있어요" → "differ"(단정) → "may differ"
- ja: 위 '더 자세히' 메타 문장 추가
- zh-tw: 위 메타 문장 추가 / 티머니 환불 "그보다 많으면 수도권 지하철역 고객안내소" → 「首爾地鐵站務室」(수도권→서울로 좁아짐) → 「首都圈地鐵站的旅客服務中心」, "티머니타운" → 「T-money總公司」(본사) → 「T-money Town」

### seoul-bus
- 고친 곳 없음

### tax-refund
- 고친 곳 없음

### olive-young
- ja: 회원·쿠폰 ko "한국에 살고 본인 이름의 연락처가 있어야 가입하고 포인트를 쓸 수 있어요"(필요조건) → ja「…があれば、登録してポイントを使えます」(충분조건처럼 바뀜) → 「登録してポイントを使うには、韓国に住んでいて本人名義の連絡先が必要です」
- en·zh: 고친 곳 없음

### duty-free
- en·ja·zh 공통:
  - 머리말 description: ko "(한국 800달러·술 2L)" → 번역 "(한국 800달러, 일본, 대만, 미국)"으로 술 2L 빠짐 → 술 2L 추가(일본·대만·미국은 본문에 있어 그대로 둠)
  - 일본·대만·미국 표 아래 "일본·한국 모두 20세(한국은 만 19세) 미만은 술·담배 면세가 없어요" → 번역은 일본만 → 한국(만 19세 미만) 추가
- en: 환승 "경유 후 도착지가 미국령·호주령·캐나다·버진아일랜드면" → "a US territory, Australia (or its territories)…"(호주 본토까지 넓어짐) → "a US or Australian territory, Canada or the Virgin Islands"

### airport-to-seoul
- en:
  - 고르기 카드·비교표 "명동·강남·잠실 등 노선에서 먼 곳" → "…most hotels away from the line"(ko에 없는 '대부분') 2곳 → "and other places away from the line"
  - 리무진버스 "공항철도 노선에서 먼 숙소라면" → "For most hotels away from the AREX line" → "If your hotel is away from the AREX line"
  - 택시 "인천공항↔서울 정액 요금" → "fixed fares from Incheon to Seoul" → "between Incheon Airport and Seoul"
- ja·zh: 고친 곳 없음(시각·요금·층·출구·게이트·정류장 번호·전화번호 모두 일치)

## 보고만 한 곳 (고치지 않음, 원두 판단)

### 확인이 필요해 보이는 번역본 쪽 추가 내용
- olive-young zh-tw: ko "여러 나라로 배송, 내 나라 배송 여부는 결제 단계에서 확인" → zh「有配送到台灣,新客常有首購優惠」로 대만 배송·첫 구매 혜택을 단정(본문 + 표 마지막 줄). zh 출처 줄에 "대만 배송 조건과 첫 구매 혜택(이전 판 내용), 오늘 다시 열지 못함"이라고 적혀 있어 의도적 현지화로 보이지만, 오늘 확인 안 된 내용을 단정형으로 쓴 상태. 원칙("불확실한 정보는 올리지 않음")과 충돌할 수 있음.
- seoul-subway ja: 요금 줄에 "이전 1,400원(1회용 1,500원)에서 올랐으니 재방문자 주의" 추가 — '1회용 1,500원'은 ko 어디에도 없음. 사실 여부 확인 안 함.
- getting-around en·ja·zh: "KTX(별도 페이지 있음)" 추가 — ko는 "KTX는 일부러 뺐어요"만. ktx-busan 페이지가 실제로 있어 사실이라 둠.
- seoul-bus ja·zh: '타기 전에 해 둘 것' 끝 "네이버 지도로 경로를 열어 두면 타는 동안 현재 위치가 나와요", '환승 규칙 전체' 앞 "규칙은 하나: 탈 때·내릴 때 태그, 두 번째를 잊기 쉬워요" 추가 — 뜻 충돌은 없음.
- seoul-subway ja·zh: 보증금 환급기에 "일본어 표시 있음 / 기계에 중국어 있음" 추가 — 사진 판독인지 확인 안 함.

### 한국어판이 틀려 보이는 곳
- 이번 대조에서 번역본 쪽 사실이 더 맞아 보이는 곳은 찾지 못함.
- 참고(번역 문제 아님): olive-young 다음 세일 예상 "11/29(일)~12/5(토)"는 요일이 맞음(2026-11-29 일요일). 다만 오늘(11/30) 기준 이미 시작일이 지났으므로 '예상' 표현이 최신인지는 원두·담당 작업에서 볼 일.

### 의도적 차이로 보임 (나라별 현지화)
- money ja: JCB 절, 엔화 현금, 일본 vs 한국 환전, ATM 인출 시 '카드 회사 소정 이자'(일본 신용카드 캐싱), 카드 회사 앱 설정 확인 단계, 와우패스 엔화 지폐, 미쓰비시UFJ·한국경제 출처 추가
- money zh-tw: 대만은행 환율표, 대만달러 환전, DCC(원화 결제 선택) 조언, 와우패스 대만달러 지폐, Money101·한국경제·MUFG 출처 추가
- getting-around ja: 해외 카드 무인기 "서울시 발표는 Visa·Mastercard, JCB 언급 없음", 티머니 버스 결제 "JCB도 제휴", 출처에 서울시 지하철 무인기 해외카드(2026-03-16) 추가 / zh: 티머니 버스 결제 제휴 카드(Visa·Mastercard·JCB·銀聯) / ja·zh: T-money를 Suica·悠遊卡에 빗댐
- seoul-subway ja: 무인기 "JCB 가능 여부 확인 못 함" 추가
- e-arrival-card ja·zh: '누가 내나'·K-ETA 면제 줄을 자국(일본·대만) 여권 기준으로 씀, "화면 7개 언어" 대신 "일본어/중국어 화면 있음", zh 간체 화면 설명, ja 주소 조회 탭 이름 설명·재방문자 문장
- essentials ja·zh: K-ETA 행·절 제목 자국 기준, 네이버 지도 지원 언어를 자국어만 적음, 출처의 Apple·Samsung·WOWPASS 링크가 언어별 지역판. ko 출처 끝 "삼성전자서비스(samsungsvc.co.kr)는 점검 중이었어요"는 번역 3개에 없음(한국 삼성 사이트 메모라 번역본엔 해당 없음으로 보임)
- olive-young ja: 일본 배송·조건은 주문 시 확인
- tax-refund·olive-young·duty-free: 올리브영 FAQ·CC 라이선스 링크가 언어별 판
- duty-free: 현대면세점 온라인몰 ko www.hddfs.com → 번역 en.hddfs.com(영문판), 고객센터 번호에 "(한국어)" 표시
- airport-to-seoul: 인천공항 링크 ko ap_ko/972·975·976·979·982 → 번역 ap_en/1502·1503·1504·1507·1510, 와우패스 링크 언어판 — 같은 내용의 언어판인지는 외부 접속 금지라 확인 못 함

## 못 한 것·약한 것
- 외부 사이트를 열지 않았으므로, 언어판 링크(ap_ko↔ap_en 등)가 같은 내용인지, 번역본에만 있는 사실(위 '보고만')이 맞는지는 확인하지 않음.
- 문체·자연스러움은 일부러 보지 않음. 뜻이 '약간' 다른 정도(예: ja 공손형으로 권유 강도가 약간 낮아진 문장)는 사실·조건·단계가 같으면 고치지 않음.
- 판정은 Claude 한 명이 함(독립 검토 아님).

## 고친 파일 목록 (18개)
- en: getting-around, e-arrival-card, seoul-subway, duty-free, airport-to-seoul
- ja: money, getting-around, e-arrival-card, essentials, seoul-subway, olive-young, duty-free
- zh-tw: money, getting-around, e-arrival-card, essentials, seoul-subway, duty-free
- (고친 곳 없음: seoul-bus·tax-refund 전 언어, en money·essentials·olive-young, ja/zh airport-to-seoul, zh olive-young)

## build 결과
- `python3 build.py` → exit 0, "built 160 pages", 오류·경고 없음. 고친 문장이 dist에 들어간 것 확인(예: dist/getting-around/index.html 'Modu Card', dist/ja/getting-around/index.html '気候同行パス').
- 같은 작업 폴더에서 다른 작업자가 다른 주제 파일을 고친 흔적(about·emergency·health 등)이 git diff에 보임. 내 10개 주제 밖 파일은 건드리지 않음.
# T2 번역 대조 보고 (10개 주제: convenience-store, daiso, shopping-streets, kbeauty-how-to-choose, buy-from-home, abroad-esim, skin-clinic, health, emergency, food)

작업 폴더: /tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/trwt (브랜치 review/translations-2026-12-01), commit 안 함.
방법: 주제마다 ko 전문을 읽고 en·ja·zh-tw 전문을 줄 단위로 대조. 링크 주소·제휴 단축코드({{aff:...}})는 스크립트로 기계 대조(언어 접두사·CC 라이선스 언어판·Apple 지역 주소만 정규화). 숫자는 스크립트로 보조 대조.
판정자: Claude 자체 점검(독립 검토 아님). 외부 사이트는 열지 않음. ko 파일과 머리말 updated·approved 줄은 건드리지 않음.

## 1. 고친 곳 (전 → 후)

### health
- en lede: "English-speaking help with a booking" → "foreign-language help with a booking" (ko: 외국어 지원)
- en 첫 문단: ko 둘째 문장 누락 → "It is for when you fall ill on a trip or without Korean national health insurance." 추가
- en 표(국제진료센터): "can estimate costs first" → "can estimate costs first if you ask" (ko: 요청하면)
- en 장면(다음 날 아침): "an itemized receipt in English" → "a receipt plus an itemized statement of charges" (ko에 '영어' 없음)
- en 약국: "These are built for Korean users (...). Our honest advice: ... call 1339 or ask your hotel front desk." → "The government's emergency app is Korean-only. If Korean is hard for you, call 1339." (호텔 프런트는 ko에 없음)
- en 비용: "ask for an itemized one in English for your claim" → "For your insurance claim, be sure to get both the receipt and an itemized statement of charges."
- en 가져오는 약: "The UK government also suggests carrying an English prescription." 삭제 (ko에 없음)
- ja 첫 문단: ko 둘째 문장 추가 "旅行中や、韓国の健康保険がない状態で体調を崩したときに役立ちます。"
- ja 약국: "どれも韓国の人向けの作りで…1339かホテルのフロントに頼るのが早いと思います。" → "政府の救急医療アプリは韓国語のみです。韓国語が難しければ、1339に電話してください。"
- ja 가져오는 약: "(コリアヘラルドは米国の一部の風邪薬を例に…)。英国政府は英文の処方箋を…" → "(コリアヘラルドは一部のデイクイル(DayQuil)製品を例に挙げています)。" (ko: 일부 데이퀼 제품, 영국 정부 문장 없음)
- zh-tw 첫 문단: ko 둘째 문장 추가 "適合在旅途中、或沒有韓國健保時生病的人參考。"
- zh-tw 표: "可先提供費用估算" → "也可應要求先提供費用估算"
- zh-tw 약국: "這些都是給韓國人用的…或請飯店櫃台幫忙比較快。" → "政府的急診醫療 App 只有韓文。看不懂韓文的話,打 1339。"
- zh-tw 국제진료센터: "首爾大醫院有外國病患窗口" → "首爾的大醫院有外國病患窗口" (ko: 서울의 큰 병원. 원래 글은 '서울대병원'으로 읽힘)
- zh-tw 가져오는 약: "(先驅報以美國部分感冒藥為例)。英國政府也建議帶英文處方。" → "(先驅報以部分 DayQuil 產品為例)。"

### emergency
- en/ja/zh-tw 첫머리: ko의 "아래 문구 카드는 한국어로 말하기 어려울 때 화면을 보여 주고 도움을 청하려고 만든 거예요." 누락 → 각 언어로 추가
- en "Say your friend slips" → "Say you slip" / ja "友人が駅の階段で" → "駅の階段で" / zh-tw "假設朋友…說出你們在哪裡" → "假設你…說出你在哪裡" (ko: 본인이 미끄러짐)
- en "If you would rather not talk" → "If talking is hard" / zh-tw "不想開口的話" → "難以開口說明的話" (ko: 말로 하기 어렵다면)
- en/ja 경찰 외사 대응팀: ko '기동순찰대 안에' 누락 → en "within its mobile patrol units", ja "機動巡察隊の中に" 추가 (zh-tw는 이미 있음)
- en 택시 현금: "note the plate if you can" → "note the plate number" (ko: 차량 번호를 적어 두고, 조건 없음)
- en 밤: "Harassment" → "Sexual harassment and groping" / zh-tw "騷擾" → "性騷擾、猥褻" (ko: 성희롱·추행)
- en/ja/zh-tw 문구 카드 번역 줄: ko에 없는 괄호 지시 2개씩 삭제 ("(Show the address in Korean.)", "(Write the food or medicine in Korean if you can.)" 및 ja·zh-tw 같은 문장)
- ja 여권 2단계: "かかる日数は書類によって違うので" → "かかる日数は国によって違います。たとえばオランダは、来館予約のあと緊急渡航文書まで約3営業日と案内しています。" (ko: 나라마다 다름 + 네덜란드 예)
- zh-tw 여권 2단계: "需要幾天依文件種類而定" → "需要幾天依國家而不同,例如荷蘭說明預約到館後,到拿到緊急旅行證件約 3 個工作天。"
- ja/zh-tw 출처: 뉴시스 항목에 '언어'와 '확인 도구에서 접속 불가' 추가, ko에 있는 'Netherlands Worldwide, 한국에서 긴급 여행증명서(2026년 3월 26일)' 추가

### food
- en 첫 문단: "Our plan:" → "New to Korean restaurants? Start with this scene, an evening put together from the Korea Tourism Organization (KTO)'s guide to Korean restaurants." (ko: 처음이라면 이 장면부터, KTO 안내로 짠 저녁)
- ja 첫 문단: "私たちのおすすめの夜です。" → "韓国の飲食店が初めてなら、まずこの場面から。韓国観光公社(KTO)の韓国の飲食店案内をもとに組んだ夜です。"
- zh-tw 첫 문단: "這是我們推薦的晚上。" → "第一次去韓國餐廳的話,先看這個場景:這是依韓國觀光公社(KTO)的韓國餐廳介紹安排的晚上。"
- ja 시장: "日本のカードが通らないことがあるので" → "日本のカードが通らない店が多いので" (ko: 안 되는 곳이 많아)

### convenience-store
- en description: "the age rule for alcohol" → "the age rule for alcohol and tobacco" / zh-tw description: "買酒年齡" → "菸酒年齡" (ko: 술·담배 나이 기준)
- en/ja/zh-tw CU 택스리펀드 단계의 한국어 문구: "택스리펀 결제" → "택스리펀드 결제" (ko 원문 표기)
- ja: "都市なら少し歩けば必ず1軒あります" → "都市なら少し歩けば1軒は見つかります" (ko: 조금만 걸으면 하나는 나와요. '必ず' 과장)

### daiso
- en 교환·환불: "show it to staff at the store where you bought it." → "...for an exchange or refund." (ko: 교환·환불받아요)
- en 표: "Daiso skincare is mostly Daiso-only lines" → "often" / ja 표: "専用ラインや小容量が中心" → "専用ラインや小容量が多いです" (ko: 많아요)
- ja 가격표: "…ダイソー専用ラインだったりします" → "…ダイソー専用ラインだったりすることが多いです" (ko: 경우가 많아요)

### shopping-streets
- 링크 대상 차이: ko는 "대상자 확인" 링크가 /ko/tax-refund/#나도-대상일까 (해당 절로 이동)인데 번역본은 페이지 맨 위로만 감 → en "/tax-refund/#do-i-qualify", ja "/ja/tax-refund/#自分は対象", zh-tw "/zh-tw/tax-refund/#我可以退稅嗎". 빌드된 HTML에서 각 id가 실제로 있는 것을 확인함.

### abroad-esim
- ja title: "…スマホで2分チェック" → "…スマホでチェック" / zh-tw title: "…2 分鐘檢查你的手機" → "…檢查你的手機" (ko 제목·본문 어디에도 '2분'이 없음. 근거 없는 시간 주장)

### 고칠 곳이 없던 파일
kbeauty-how-to-choose(en·ja·zh-tw), skin-clinic(en·ja·zh-tw), buy-from-home(en·ja·zh-tw), daiso zh-tw, abroad-esim en.

## 2. 번역본에만 있던 내용을 지운 것 (원두가 ko에 넣을지 정할 수 있게 따로 적음)
- health en·ja·zh-tw: "영국 정부는 영문 처방전을 가지고 다니라고 권한다" (출처 GOV.UK는 출처 목록에 있음. 내용 확인은 못 함)
- health en·ja·zh-tw: "한국어 사이트가 어려우면 호텔 프런트에 부탁" 
- health en: 영수증을 "영어로" 받으라는 부분
- emergency en·ja·zh-tw: 문구 카드의 괄호 지시 2개(주소는 한국어로 보여 주기, 음식·약 이름은 한국어로 적기)
- abroad-esim ja·zh-tw 제목의 "2분"

## 3. 보고만 한 곳

### 한국어판이 틀렸을 수 있는 곳 (고치지 않음)
- buy-from-home 영국 '북아일랜드': ko "한 개당 €3 + 처리 수수료 €2"(ja·zh-tw도 같음). en은 "€2 per item handling fee"(처리 수수료도 한 개당). 어느 쪽이 GOV.UK와 맞는지 확인하지 못함(외부 접속 금지). 원두 판단 필요.
- 그 밖에 ko가 틀려 보이는 곳은 찾지 못함.

### 의도적 차이로 보임 (고치지 않음)
- health: ja·zh-tw가 '외국어 지원'을 '일본어 통역'/'중국어 번역'으로 좁힘(표·리드). 119가 "일본과 같은 번호"/"대만과 같음". 보험 청구를 "일본 해외여행보험·카드 부대보험"/"대만에서 보험 청구하는 사람"으로. "일본에서/대만에서 가져가는 약" 제목·설명.
- emergency: ja·zh-tw의 대사관을 "일본대사관(총영사관)"·"주한국 타이베이대표부"로, 서류 이름을 "귀국을 위한 도항서"·"입국증명서"로. 1330 해외 번호를 "일본에서"/"대만에서". 카드사를 "일본의 카드회사"/"대만의 발급 은행". ja 112 표에 "일본어는 외부 통역 경유".
- food: ja·zh-tw의 일본/대만 여권·카드·휴대폰 번호 표현. ja 1330 "일본어도 통함". zh-tw 채식 절에 "대만 채식(오신채) 습관이 다르다"는 문단과 문장 카드 한 줄 "마늘, 파, 양파, 부추 빼 주세요." 추가 — 이 한국어 문장은 ko에 없어서 원두가 아직 본 적 없는 한국어 문장임. ko의 문장 카드 머리말(한국인 직원에게 하는 설명)은 번역본에 없음(대상이 달라 의도적으로 보임).
- convenience-store: ja 설명·제목에 PayPay 강조("カード・PayPay", "JCBもPayPayも"). zh-tw에 "7-ELEVEN이 2026년 4월부터 대만 여행자에게 LINE Pay, 5월 LINE Pay 매출 4월 대비 12% 증가" 문장과 설명의 "(含 LINE Pay)" — ko에 없는 사실, zh-tw 출처 목록에 LINE Pay(2026년 7월 1일) 항목이 있음. 원두가 남길지 정할 부분.
- buy-from-home: 언어마다 나라 순서가 다름(en은 영국부터, zh-tw는 대만부터). zh-tw '자주 하는 실수'에서 ko의 "일본에서 같은 화장품 24개 초과 주문" 항목이 빠지고 "대만에서 반년 6회 초과" 항목으로 바뀜.
- abroad-esim: 삼성 출처가 언어별 현지 페이지(ko: samsung.com/sec newsalert/3184, en: samsung.com/us ANS10001619, ja: samsung.com/jp, zh-tw: samsung.com/tw). Apple 출처도 언어별 주소. 내용이 같은지는 외부 접속 금지로 확인 못 함.
- 출처 목록의 "(한국어)", "(영어)" 같은 언어 표시 차이는 독자 언어에 맞춘 것으로 봄.

## 4. 못 한 것·약한 것
- 판정은 Claude 자체 점검이고 독립 검토가 아님.
- 외부 사이트를 열지 않아서, 번역본에만 있는 사실(LINE Pay, 영국 처방전, 북아일랜드 수수료)의 정확성은 확인하지 못함.
- 문체 차이 중 뜻이 약간 달라지는 경계선 사례는 Claude 판단으로 골랐음(예: '必ず', 'mostly'). 더 미세한 뉘앙스는 고치지 않았음.
- 작업 폴더에는 다른 작업자가 고친 다른 주제 파일(about, everyday, seoul-subway 등)도 변경 상태로 있음. 이 작업에서는 그 파일을 건드리지 않음.

## 5. 고친 파일 목록 (19개)
content/en/health.md, content/ja/health.md, content/zh-tw/health.md,
content/en/emergency.md, content/ja/emergency.md, content/zh-tw/emergency.md,
content/en/food.md, content/ja/food.md, content/zh-tw/food.md,
content/en/convenience-store.md, content/ja/convenience-store.md, content/zh-tw/convenience-store.md,
content/en/daiso.md, content/ja/daiso.md,
content/en/shopping-streets.md, content/ja/shopping-streets.md, content/zh-tw/shopping-streets.md,
content/ja/abroad-esim.md, content/zh-tw/abroad-esim.md

## 6. build 결과
`python3 build.py` → "built 160 pages -> .../trwt/dist", 종료 코드 0, 오류 없음(마지막 수정 뒤 다시 실행).
ko 파일 변경 없음, 머리말 updated·approved 줄 변경 없음(git diff로 확인).
# T3 번역 대조 보고 (17개 주제, ko 기준으로 en·ja·zh-tw)

작업 폴더: trwt (브랜치 review/translations-2026-12-01). 한국어판은 고치지 않았음(git diff content/ko 없음). commit 안 함.
판정자: Claude 자체 대조(독립 검토 아님). 문체·어순은 건드리지 않고 뜻이 다른 곳만 고침.

## 1. 고친 곳 (전 → 후)

### index
- en 올리브영 칸: "about seven days each." → "about seven days each, and Olive Young Day for members on the 25th–27th of every month." (ko의 '매달 25~27일 회원 대상 올영데이' 빠져 있었음)
- ja 같은 칸: "それぞれ約7日間。" → "それぞれ約7日間、毎月25〜27日は会員向けのオリーブヤングデー。"
- zh-tw 같은 칸: "每次約 7 天。" → "每次約 7 天,每月 25~27 日是會員限定的 Olive Young Day。"
- ja description: "電子入国申告、K-ETA、アプリ、お金、オリーブヤングのセール時期まで。公式情報で確認した韓国旅行ガイド。" → "韓国旅行に必要な入国書類、アプリ、お金、買い物、セールの時期を、公式情報で確認して最新の状態にまとめました。" (ko에 없는 K-ETA·올리브영 한정, ko의 '쇼핑'·'최신 상태로' 빠짐)
- zh-tw description: "電子入境卡、K-ETA、App、換錢、Olive Young 特賣時間。依官方資料確認的韓國旅遊指南。" → "韓國旅行需要的入境文件、App、錢、購物和特賣時程,依官方資料確認並整理成最新狀態。" (같은 이유)

### about
- en: "We never publish your name or details without asking." → "We don't ask for your name or personal details, and we never publish them." (ko '묻지 않고 공개하지 않아요'. 번역은 '동의 없이는 공개 안 함' = 동의하면 공개할 수 있다는 뜻으로 바뀌어 있었음)
- ja: "お名前や個人情報を、断りなく公開することはありません。" → "お名前や個人情報はお聞きせず、公開もしません。"
- zh-tw: "未經同意,不會公開你的名字或個人資料。" → "我們不會詢問你的名字或個人資料,也不會公開。"
- zh-tw lede: "所有內容也都先在韓國實地確認。" → "所有東西也都先在韓國試過。" (ko '먼저 시험해요'. '實地確認'은 현장 확인을 한다는 더 강한 주장)

### guides
- ja description: "Nadriのガイドを場面別にまとめました。" → "Nadriのすべてのガイドを場面別にまとめました。" (ko '모든 가이드')

### everyday
- en 표 앞: (없음) → "If it's your first time, this table is all you need." (ko '처음이라면 이 표 하나면 충분해요')
- en 플러그: "sold at Incheon Airport convenience stores." → "sold at Incheon Airport convenience stores and duty-free shops." (ko '편의점과 면세점')
- en 술·담배: "The legal age … is set by birth year" → "Under the Youth Protection Act, the legal age … is set by birth year" (ko '청소년보호법')
- en 술·담배: (없음) → "Korea has since switched to international age for most purposes, but alcohol and tobacco still use this birth-year count." (ko '만 나이 통일 이후에도 연 나이')
- en 흡연: "All restaurants, cafés and bars have been no-smoking indoors since 2015." → "Since 2015, all restaurants, cafés and bars, whatever their size, have been no-smoking indoors." (ko '면적과 관계없이')
- en 쓰레기통: "Seoul removed street bins" → "Seoul cut back its street bins" (ko '줄였어요'. 'removed'는 다 없앤 것처럼 읽힘)
- ja lede: "チップは不要、ひとりご飯も普通。つまずきやすいのは2人前ルールやゴミ箱の少なさ" → "チップは不要、ひとりご飯も普通で、外国人を狙った犯罪もまれです。つまずきやすいのは2人前ルール、ゴミ箱の少なさ、ピンクの席" (ko '외국인 대상 범죄도 드물어요', '분홍 좌석' 빠짐)
- ja 표 앞: (없음) → "初めてなら、この表だけで十分です。"
- ja 표 4행: "1330に電話(深夜0時まで) | 日本語を含む8言語で通訳・案内" → "1330に電話(深夜0時まで)、緊急時は112・119 | 1330は日本語を含む8言語で通訳・案内、112・119は24時間" (ko에 있는 112·119 빠짐)
- ja 영어: (없음) → "韓国は2025年のEF英語能力指数で48位で、ソウルの点数は全国平均より高めでした。" (ko 문장 빠짐)
- ja 술·담배: "韓国では誕生日ではなく" → "韓国の青少年保護法では、誕生日ではなく"; (없음) → "満年齢に統一された後も、お酒・たばこはこの生まれ年による数え方のままです。"; "韓国では身分証の携帯が法律上の義務" → "外国人は身分証の携帯が法律上の義務" (ko '외국인은')
- ja 출처: (없음) → "EF EPI 2025 韓国の資料;" 추가 (ko 출처 목록에 있음)
- zh-tw 표 앞: (없음) → "第一次去的話,看這張表就夠了。"
- zh-tw 표 4행: "打 1330(到午夜 12 點) | 提供含中文在內 8 種語言的口譯與諮詢" → "打 1330(到午夜 12 點),緊急狀況打 112、119 | 1330 提供含中文在內 8 種語言的口譯與諮詢,112、119 是 24 小時"
- zh-tw 영어: (없음) → "韓國在 2025 年 EF 英語能力指數排第 48 名,首爾的分數比全國平均高。"
- zh-tw 술·담배: "韓國看出生年份" → "韓國《青少年保護法》看出生年份"; (없음) → "韓國統一改用足歲之後,菸酒仍照這種出生年份算法。"; "韓國法律規定要隨身攜帶身分證件" → "外國人依法必須隨身攜帶身分證件"
- zh-tw 쓰레기통: "各區就撤掉了垃圾桶" → "首爾市就減少了垃圾桶" (ko '서울시가 줄였어요')
- zh-tw 출처: (없음) → "EF EPI 2025 韓國資料;" 추가

### first-trip
- en lede: "Plan four days as three half-days and two full ones" → "Plan four days as two full days and two half-days" (ko '온종일 이틀과 반나절 이틀'. 숫자 틀림)
- en: (없음) → "If Seoul is new to you and you are not sure how to fill four days, follow it in this order." (ko 문장 빠짐)
- en 2박3일: "spend the afternoon in one shopping area" → "spend the afternoon in one neighborhood" (ko '동네 하나')
- ja: "何度も来ている方には物足りない内容です(リピーターの方は最後の「4泊5日なら」だけどうぞ)。" → "何度も来ている方には必要のない内容です。ソウルが初めてで、4日間をどう組めばいいか迷っているなら、この順番どおりに進めば大丈夫です。"
- zh-tw: "這篇不適合已經去過好幾次的人。" 뒤에 "第一次去首爾、不知道 4 天怎麼排的話,照這個順序走就好。" 추가

### palaces
- en: "so some sites are open every day." → "so on any day of the week at least one site is open." (ko '어느 요일이든 열린 곳이 있어요'. 번역은 '매일 여는 곳이 있다'로 뜻이 달랐음)
- en 후원 당일: "you also need a palace ticket; go to the garden at your session time." → "also buy a Changdeokgung ticket, enter the palace first, then go to the garden entrance at your session time." (ko '궁에 먼저 들어간 뒤 후원 입구로' 빠짐)
- en 종묘: "(individuals join on the spot)" → "(individuals, fewer than 10 people, join on the spot without booking)" (ko '10명 미만 개인은 예약 없이')
- zh-tw 종묘: "10 人以下個人" → "未滿 10 人的個人" (ko '10명 미만'. '以下'는 10명 포함)

### winter
- en 눈: "across its main observation stations" → "across its 13 main observation stations" (ko '13곳')

### ktx-busan
- en: "What we left out: sleeper-style tourist trains" → "What we left out: tourist trains" (ko '관광열차'. 'sleeper-style'은 ko에 없는 성격 규정)
- en 김해 리무진: (없음) → "You can also book in the BusTago app." (ko '버스타고 앱으로 예약할 수도 있어요')
- ja: "前に韓国の列車に乗ったことがある方ほど、ここは押さえておいてください。" → "以前の記事には、この3つが抜けています。" (ko '예전 글에는 이 세 가지가 빠져 있어요')
- ja: "「旅行サービスの予約」でもKorail Passを扱っています" → "「旅行サービスの予約」でも旅行パスを扱っています" (ko '여행패스'. Korail Pass라고 특정하면 ko에 없는 주장)
- ja 김해 리무진: (없음) → "バスタゴ(BusTago)アプリで予約することもできます。"
- zh-tw: "也有賣Korail通行證" → "也有賣旅行通票" (같은 이유)
- zh-tw 김해 리무진: (없음) → "也可以用BusTago App預約。"

### jeju
- en lede: "Most US visitors can ignore the "Jeju visa-free" headlines; they are about other passports." → "If you plan to drive on a foreign licence, get an international driving permit sorted before you worry about the "Jeju visa-free" news." (ko '외국 면허로 운전할 생각이라면 무사증 뉴스보다 국제운전면허증부터'. 번역은 운전면허 조언이 빠지고 다른 말이 됨)
- en 운전: "Japanese and Taiwanese readers have country-specific notes in their editions." → "If you hold a Japanese or Taiwanese licence, the country-specific notes are in our [Japanese](/ja/jeju/) and [Traditional Chinese](/zh-tw/jeju/) editions." (ko의 링크 2개 빠짐)
- en: "Korean Air lists it as accepted ID" → "Korean Air lists it (the original) as accepted ID" (ko '여권(원본)')
- ja lede: "日本のパスポートなら「済州ノービザ」のニュースは気にしなくて大丈夫。" → "外国の免許で運転するつもりなら、「済州ノービザ」のニュースより先に国際運転免許証を用意しましょう。"
- ja: "韓国が初めてで3日しかないなら" → "韓国旅行が3日しかないなら" (ko에 '처음' 조건 없음)
- zh-tw lede: "拿台灣護照的話,「濟州免簽」的新聞跟你沒什麼關係。" → "打算用外國駕照開車的話,比起「濟州免簽」的新聞,先把國際駕照辦好。"
- zh-tw: "第一次去韓國、只有3天的話" → "韓國行程只有3天的話"

### concert-trip
- en/ja/zh-tw '한 줄 판단' 표 앞: (없음) → ko 첫 문장 '서울에서 콘서트를 볼 때 예매부터 숙소, 공연 날 이동까지 확인할 것을 모은 페이지예요.'의 번역 추가 (세 언어 모두 빠져 있었음)

### 고친 것 없음
seoul-areas, winter-light-puffer, name, disclosure, privacy, shopping, updates (아래 '보고만'에 걸린 것 제외하면 뜻이 같음)

## 2. 보고만 한 곳 (고치지 않음, 원두 판단)

### 번역본에만 있는 내용 (ko에 없음. 지우면 손실이라 남김)
- seoul-areas zh-tw: "明洞還是弘大?先看這張" 절 전체(비교표 + "最便宜的機場鐵路一趟到,住弘大" 판단)가 zh-tw에만 있음.
- everyday en: 미국 국무부가 한국을 'a very safe country'라고 했다는 인용 추가. 표의 'or pick a place with single servings'(1인분 되는 집 고르기) 추가.
- everyday ja: 112 표에 "日本語は外部通訳経由", 1330 문단에 "日本語が通じず困ったら、1330の三者通話を…" 추가. 출처 표시 없음.
- everyday en/ja/zh-tw: 드라이기 '두고 가라'(leave it at home / 持って行かないほうが無難 / 建議別帶) 조언 추가.
- first-trip ja: 2泊3日 절의 "朝の便で早く着いても…" 문장, 4泊5日 절의 "リピーターの方は聖水のような2つ目の街から。" 추가.
- ktx-busan en: Busan basics에 "Cash and cards … See [money](/money/)." 한 줄 추가.
- ktx-busan ja: 김해 절이 "関西、成田、福岡などからの直行便があります(2026年時点)" 등 일본발 직항 정보로 바뀜. 출처 목록에 이 사실의 출처가 따로 없음(불확실 정보 여부 확인 필요). ko의 '김해공항에 국제선이 있어서 서울을 거치지 않아도 돼요'는 이 문장으로 대체됨.
- ktx-busan zh-tw: 결론 표에 '從台灣直飛釜山' 행, 김해 절에 '桃園、高雄每日直飛金海'(근거: 한국관광공사 2026 자료라고 적음) 추가.
- jeju en/ja/zh-tw: 택시 앱 링크(/getting-around/) 한 줄 추가. jeju zh-tw: TVBS 2022년 기사 근거로 '대만 국제면허로 자가용 운전 가능, 이륜차 제외' 추가(본문에 '오래된 기사'라고 표시됨). jeju ja: "韓国は右側通行なので…" 추가. jeju ja: "2回目以降の韓国で、ソウルに少し飽きてきた方にこそ向いています。" 추가.
- palaces ja: 원화를 '数百円程度'로 환산(출처·날짜 없음). palaces zh-tw: 대만달러 환산(대만은행 2026-03-26 환율, 8개월 전 환율).
- name en/ja/zh-tw: ko '로마자 표기'를 'official romanization / 公式ローマ字 / 官方羅馬拼音'으로 '공식'을 붙임.
- index en: 빠른 답 'What does your name mean around the world?'는 ko '내 이름, 나라별로'보다 '뜻'에 좁혀져 있음(작은 차이).
- index ja/zh-tw title: '準備と買い物を' / '準備與購物' 범위를 덧붙임(설명은 고쳤고 제목은 남김).

### 의도적 차이로 보임
- privacy: ko 12쪽, 나머지 13쪽과 마지막 변경 줄(12→13 정정 기록)·updated 날짜(지시대로 사실).
- updates: 언어별 줄 차이 없음(표 내용 동일).
- ktx-busan: ko에만 Klook 제휴 블록 없음(지시대로). App Store 링크가 언어별 국가 스토어(jp/tw/us).
- about ja/zh-tw: '(日本語で大丈夫です)', '(用中文就可以)'.
- everyday·jeju·first-trip·palaces 등: 플러그 국가(en 미국, ja 일본, zh-tw 대만), '日本では体験できない/在台灣體驗不到', '台灣時間 9:00', 일본·대만 운전면허 안내 같은 독자 나라별 현지화.
- palaces en/ja/zh-tw: ko의 '(내국인은 24세 이하·65세 이상)' 무료 조건이 세 언어 모두 없음. 외국인 독자용으로 뺀 것으로 보이나, 원칙 '한국인·외국인 구분 없이 쓸 수 있는 사람 기준'과 맞는지는 원두 판단.
- winter: 국립중앙박물관 링크가 ko는 museum.go.kr, 번역은 영어 페이지(/ENG/…).
- winter-light-puffer: 세일 D-day 두 줄이 ko는 /ko/deals/로, 번역은 원문 기사(에스콰이어·전자신문)로 바로 감. data/deals.json의 해당 항목이 ko 문구만 있어서 번역판 상황판에는 안 나오는 것으로 보임. 번역 출처에 ZDNet 링크가 더 있음.
- jeju: 대한항공 링크 ?hl=ko 유무. concert-trip: NOL World 링크 /en 유무.

### 한국어판이 틀려 보이는 곳
- 이번 17개 주제에서 번역본이 더 맞아 보이는 사실 충돌은 찾지 못함.

## 3. 고친 파일 목록 (25개)
- en: about, concert-trip, everyday, first-trip, index, jeju, ktx-busan, palaces, winter
- ja: about, concert-trip, everyday, first-trip, guides, index, jeju, ktx-busan
- zh-tw: about, concert-trip, everyday, first-trip, index, jeju, ktx-busan, palaces

## 4. build 결과
- `python3 build.py` → exit 0, "built 160 pages", 로그에 error/warn 0건.
- 주의: 같은 작업 폴더에 다른 작업자가 고친 파일(convenience-store, daiso, duty-free 등)도 git status에 함께 보임. 위 25개 외에는 건드리지 않았음. 화면(렌더 결과)은 직접 열어 보지 않았음.

## 5. 약한 점
- 대조는 Claude 한 번 읽기. 줄 단위 기계 대조가 아니라 빠뜨린 차이가 있을 수 있음. 외부 링크 집합만 스크립트로 비교했음(차이는 위 '의도적 차이'에 적은 것뿐).
- 새로 넣은 일본어·중국어 문장은 원어민 검수 전.
