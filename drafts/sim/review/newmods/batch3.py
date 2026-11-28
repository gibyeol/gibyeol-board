from data import *
src("cj-oy-dec2025-sale", "https://cjnews.cj.net/올영세일로-본-k뷰티-트렌드-집에서도-전문가처럼/", "CJ 뉴스룸(올리브영 발표)", "2025-12-09", "staged",
    "작년 12월 올영세일 인기·급상승 품목",
    "‘노글루 속눈썹’ 검색량이 265%, ‘속눈썹 펌’ 검색량이 967% 치솟았다 / ‘속눈썹 영양제’ 매출도 105% 증가 / 관련 상품군의 매출은 지난해 동기 대비 140배 이상 / △바이탈뷰티 슈퍼레티놀 △여에스더 리포좀 글루타치온 필름 등이 이번 올영세일 이너뷰티 인기 상품 리스트에 / ‘코링코’ 톡톡하라 노글루 속눈썹 △ ‘필리밀리’ 노글루 포인트 가닥 속눈썹 등 … 큰 인기")
src("cj-oy-foreign-1t", "https://cjnews.cj.net/cj올리브영-외국인-매출-1조원-3개월-빨라져관광객/", "CJ 뉴스룸(올리브영 발표)", "2026-08-31", "staged",
    "외국인 구매 인기 분야 순서",
    "기초화장품, 색조화장품, 헤어케어 순으로 인기가 높았다 / 평균 6개 상품을 구입했고, 3명 중 1명(35%)은 한 번에 10만원 이상 결제")
src("cj-oy-awards-2024", "https://cjnews.cj.net/열-돌-맞은-올리브영-어워즈세계인이-즐기는/", "CJ 뉴스룸(올리브영 발표)", "2024-12-09", "staged",
    "어워즈 명예의 전당 5개 브랜드, 메디힐·클리오 기록",
    "명예의 전당 브랜드는 총 5개로 ▲메디힐 ▲미장센 ▲ 바이오더마 ▲아이소이 ▲ 클리오(이상 가나다순) / 메디힐은 지난 2015년부터 올해까지 10년 연속으로 수상 / 클리오의 경우 10년 간 총 어워즈 40개 부문에서 석권하며 역대 최다 수상 브랜드 / ‘마데카소사이드 흔적 패드’가 패드 부문 1위")
src("cj-oy-awards-2025", "https://cjnews.cj.net/모두가-사랑한-제품을-모두가-사랑할-혜택으로-cj/", "CJ 뉴스룸(올리브영 발표)", "2025-11-28", "staged",
    "어워즈 선정 방식(연간 구매 데이터), 작년 12월 세일에서 수상 상품 특가",
    "‘올리브영 어워즈’는 연간 고객 구매 빅데이터를 기반으로 부문별 인기 상품을 선정해 발표하는 연말 트렌드 결산 행사")
src("kh-haircare", "https://www.koreaherald.com/article/10692887", "The Korea Herald", "2026-03-14", "curl-today",
    "올리브영 헤어케어 성장률, 미장센 헤어 세럼 미국 아마존 1위",
    "\"Over the past three years, hair care has been our fastest-growing category, with annual growth exceeding 70 percent,\" said an Olive Young official. / Mise en Scene's hair serum topped Amazon's hairstyling oil category in the US last year.")
src("kh-althea", "https://www.koreaherald.com/article/10690413", "The Korea Herald 게재 PR Newswire(회사 보도자료)", "2026-03-09", "curl-today",
    "닥터알떼아 345 릴리프 크림 누적 2천만 개(회사 주장), 2025 어워즈 수상(부문 미기재)",
    "Dr. Althea's iconic hero product, 345 Relief Cream, has now surpassed 20 million units in cumulative sales … It was recognized amongst others at the 2025 Olive Young Awards")
src("kh-black-puffer", "https://www.koreaherald.com/article/10913273", "The Korea Herald", "2026-10-24", "staged",
    "지그재그 색 검색, W컨셉 색상별 매출",
    "On Zigzag … searches for “purple” surged 740 percent in July-September … W Concept, another fashion platform, reported similar trends. … Sales of mint-colored products rose 130 percent, while sales of lemon- and olive-colored products increased by 92 percent and 39 percent")
src("kh-highneck", "https://www.koreaherald.com/article/10893232", "The Korea Herald", "2026-10-05", "curl-today",
    "에이블리 하이넥 트렌치 검색 +2,067%",
    "On fashion platform Ably, searches for high-neck trench coats rose 2,067 percent year-on-year in September.")
src("kt-kimjang-vest", "https://www.koreatimes.co.kr/lifestyle/trends/20251122/how-jennie-and-karina-made-kimjang-vest-trendy-in-korea", "The Korea Times(한국일보 번역)", "2025-11-22", "curl-today",
    "작년 겨울 지그재그·에이블리 꽃무늬 누빔 조끼 베스트셀러",
    "On apps popular with women in their 20s, including Zigzag and Ably, the floral quilted vest consistently ranks as a bestseller. Prices range from 5,000 won ($3.85) to 40,000 won.")

OY_BUYS = [
  B("작년 12월 올영세일: 속눈썹 영양제 매출 +105%, 먹는 뮤신 상품군 매출 140배 이상", "cj-oy-dec2025-sale", "2025-12-09", "확실", "지난 같은 회차 매출"),
  B("작년 12월 올영세일 인기 상품: 코링코·필리밀리 노글루 속눈썹, 바이탈뷰티 슈퍼레티놀, 여에스더 리포좀 글루타치온 필름(순위 미공개)", "cj-oy-dec2025-sale", "2025-12-09", "확실", "지난 같은 회차 인기 목록"),
  B("외국인 구매 인기 순서: 기초화장품 > 색조화장품 > 헤어케어. 평균 6개, 35%가 한 번에 10만 원 이상", "cj-oy-foreign-1t", "2026-08-31", "확실", "출처 분류: 올리브영 발표 외국인 구매(1~8월)"),
]
OY_INTEREST = [B("작년 12월 세일 온라인몰 검색: 노글루 속눈썹 +265%, 속눈썹 펌 +967%", "cj-oy-dec2025-sale", "2025-12-09", "확실", "검색")]
OY_BRANDS = [
  R("올리브영 어워즈 명예의 전당(2024)", "클리오", "10년간 어워즈 40개 부문 수상, 역대 최다 수상 브랜드", "cj-oy-awards-2024", "2024-12-09", "확실"),
  R("올리브영 어워즈 명예의 전당(2024)", "메디힐", "티트리 에센셜 마스크 2015~2024 10년 연속 수상. 마데카소사이드 흔적 패드 2024 패드 부문 1위", "cj-oy-awards-2024", "2024-12-09", "확실"),
  R("올리브영 어워즈 명예의 전당(2024)", "미장센", "명예의 전당 5개 브랜드 중 하나(이유 문장은 출처에 없음)", "cj-oy-awards-2024", "2024-12-09", "확실"),
  R("올리브영 어워즈 명예의 전당(2024)", "바이오더마", "명예의 전당 5개 브랜드 중 하나(이유 문장은 출처에 없음)", "cj-oy-awards-2024", "2024-12-09", "확실"),
  R("올리브영 어워즈 명예의 전당(2024)", "아이소이", "명예의 전당 5개 브랜드 중 하나(이유 문장은 출처에 없음)", "cj-oy-awards-2024", "2024-12-09", "확실"),
  R("2025 올리브영 어워즈 수상(부문은 출처에 없음)", "닥터알떼아", "345 릴리프 크림 누적 판매 2천만 개 넘음", "kh-althea", "2026-03-09", "확실(회사 자체 발표)", "유료 보도자료(PR Newswire). 숫자는 회사 주장"),
]
OY_GAPS = ["2025 어워즈 부문별 1위 상품: oliveyoung.co.kr 봇 차단 → 확인 못 함", "2026 어워즈: 아직 발표 전(작년엔 11/28 발표, 12월 세일과 함께 특가)", "어워즈 '명예의 전당'은 2024년 자료"]

deal("oy-sale-2026-12", buys=OY_BUYS, brands=OY_BRANDS, interest=OY_INTEREST,
  context=[B("헤어케어: 최근 3년 올리브영에서 가장 빨리 큰 분야, 연 70% 넘게 성장(올리브영 관계자)", "kh-haircare", "2026-03-14", "경향", "성장 분야")],
  gaps=OY_GAPS + ["올해 12월 세일 날짜·쿠폰: 공식 발표 전"])
deal("oy-day-2026-12", buys=[B("외국인 구매 인기 순서: 기초화장품 > 색조화장품 > 헤어케어", "cj-oy-foreign-1t", "2026-08-31", "확실", "출처 분류: 올리브영 발표 외국인 구매(1~8월)")],
  brands=[], gaps=["올영데이 자체의 판매 자료: 못 찾음(올영데이 출처 unpa.me는 이 환경에서 확인 안 함, 올리브영 사이트 차단)", "브랜드: 12월 올영세일 칸 참고(둘 다 올리브영 전체 자료라 같은 내용, 여기엔 반복하지 않음)"])
deal("wconcept-wweek",
  buys=[B("색 있는 상품 매출: 민트 +130%, 레몬 +92%, 올리브 +39%. 레몬·올리브·퍼플 평균 거래액 약 +40%(전년 대비, 기간은 기사에 없음)", "kh-black-puffer", "2026-10-24", "경향", "플랫폼 매출(행사 자료 아님)")],
  brands=[], gaps=["행사 11/25 종료", "W컨셉 행사 판매 순위·브랜드: 출처 기사(세계일보)·W컨셉 사이트 이 환경에서 안 열림"])
deal("ably-bf",
  buys=[B("작년 겨울: 꽃무늬 누빔 조끼('김장 조끼')가 에이블리·지그재그에서 꾸준히 베스트셀러. 5천~4만 원", "kt-kimjang-vest", "2025-11-22", "경향", "베스트셀러 보도(작년 겨울)")],
  interest=[B("하이넥 트렌치코트 검색 +2,067%(9월, 전년 대비)", "kh-highneck", "2026-10-05", "경향", "검색")],
  brands=[], gaps=["이번 에블프 판매 순위·브랜드: 출처(위키트리)·에이블리 사이트 이 환경에서 안 열림"])
deal("zigzag-bf",
  buys=[B("작년 겨울: 꽃무늬 누빔 조끼('김장 조끼')가 지그재그·에이블리에서 꾸준히 베스트셀러. 5천~4만 원", "kt-kimjang-vest", "2025-11-22", "경향", "베스트셀러 보도(작년 겨울)")],
  interest=[B("7~9월 검색(전년 대비): 퍼플 +740%, 레몬 8배 이상, 민트 5배 이상", "kh-black-puffer", "2026-10-24", "경향", "검색")],
  brands=[], gaps=["이번 직잭팟 판매 순위·브랜드: 출처(코리안센터)·지그재그 사이트 이 환경에서 안 열림"])
