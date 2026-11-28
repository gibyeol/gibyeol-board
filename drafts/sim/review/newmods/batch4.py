from data import *
src("kh-coupang-global", "https://www.koreaherald.com/article/10836449", "The Korea Herald (쿠팡 발표)", "2026-08-10", "curl-today",
    "로켓직구 일본 상품 중 꾸준히 팔리는 것",
    "Japan has been just as strong across food and beauty, with Ryukakusan candies drawing steady demand alongside Momoya's chili oil and Kewpie mayonnaise … Beauty and household goods have performed well too, led by Don Quijote favorites and everyday items from value-priced brand Iris Ohyama, the company said.")
src("korea-kr-customs-2024", "https://www.korea.kr/briefing/policyBriefingView.do?newsId=156655742", "대한민국 정책브리핑(관세청 브리핑)", "2024-10-21", "curl-today",
    "관세청 표현: 해외직구 수요가 몰리는 품목",
    "주요 단속 대상 품목은 최근 직... 해외직구 수요가 집중되는 식·의약품, 화장품, 가방·신발·의류 등 잡화, 전기·전자제품 등입니다.")
CUSTOMS = B("해외직구 수요가 몰리는 품목(관세청 표현): 식·의약품, 화장품, 가방·신발·의류, 전기·전자제품 — 순위 없음", "korea-kr-customs-2024", "2024-10-21", "확실", "정부 발표(단속 안내 속 표현)")
deal("coupang-direct-bf",
  buys=[CUSTOMS,
        B("로켓직구 일본 상품: 류카쿠산 사탕이 꾸준히 팔림, 모모야 라유·큐피 마요네즈도. 뷰티·생활용품은 돈키호테 인기 상품, 아이리스 오야마가 잘 팔림", "kh-coupang-global", "2026-08-10", "확실(회사 발표)", "플랫폼 발표(행사 자료 아님)")],
  brands=[
    R("일본 식품 (쿠팡 표현 'food')", "류카쿠산", "로켓직구에서 꾸준한 수요(쿠팡 발표)", "kh-coupang-global", "2026-08-10", "확실(회사 발표)"),
    R("일본 식품 (쿠팡 표현 'food')", "모모야 · 큐피", "라유·마요네즈가 류카쿠산과 함께 꾸준히 팔림(쿠팡 발표)", "kh-coupang-global", "2026-08-10", "확실(회사 발표)"),
    R("일본 뷰티·생활용품 (쿠팡 표현)", "아이리스 오야마", "가성비 생활용품이 잘 팔림(쿠팡 발표)", "kh-coupang-global", "2026-08-10", "확실(회사 발표)"),
  ],
  gaps=["이번 로켓직구 블프 판매 순위: 출처(잡포스트)·쿠팡 뉴스룸 이 환경에서 안 열림", "미국·유럽·중국 상품 쪽 '잘 팔린다' 자료: 못 찾음(기사는 새로 들어온 브랜드 소개뿐)"])
deal("amazon-bf", buys=[CUSTOMS], brands=[],
  gaps=["미국 아마존 블프에서 한국 직구족이 많이 산 품목·브랜드: 자료 못 찾음(aboutamazon.com 이 환경에서 안 열림)", "관세청 품목 표현은 2024년 단속 안내 속 문장이고 아마존 한정 자료가 아님"],
  leads=["검색 요약에만 보임: 2021년 기사 '직구족 인기 품목 가전·건강식품'(뉴데일리) — 원문 못 엶, 5년 전"])
deal("coupang-digital-bf", buys=[], brands=[],
  gaps=["이번 가전·디지털 블프 판매 순위: 출처(zdnet)·쿠팡 이 환경에서 안 열림", "KH/KT에 이번 행사 기사 없음(검색 확인)"])
deal("samsung-week", buys=[], brands=[], na="단일 브랜드(삼성) 행사라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["삼성위크 인기 제품 자료: 출처(시사경제)·삼성 뉴스룸 이 환경에서 안 열림, KH/KT에 행사 기사 없음",
        "검색 요약에만 보임(원문 미대조): TIME '올해의 발명 2026'에 삼성 제품 3개 선정(KT 10/16) — 상(award)이지 '많이 산 것'이 아니고, 삼성위크 할인 대상인지도 모름 → 넣지 않음"])
deal("topten-bf", buys=[], brands=[], na="단일 브랜드 세일이라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["탑텐 블프 품목·판매 자료 없음(출처 에스콰이어·탑텐몰 이 환경에서 안 열림, KH/KT에 기사 없음)"])
deal("zara-bf", buys=[], brands=[], na="단일 브랜드 세일이라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["자라 한국 판매 순위 자료 없음", "KH 10/5 기사에 '하이넥 재킷·트렌치를 파는 곳' 중 하나로 자라가 나오지만 판매 자료가 아니라서 넣지 않음"])
deal("hm-bf", buys=[], brands=[], na="단일 브랜드 세일이라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["H&M 한국 판매 자료 없음"])
