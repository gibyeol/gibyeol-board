from data import *
src("kh-klook-rail", "https://www.koreaherald.com/article/10741204", "The Korea Herald (클룩 발표)", "2026-05-19", "curl-today",
    "클룩 코레일 기차표 예약 목적지 순위, 지역 상품 조회 증가",
    "Busan remained the top destination by booking volume with Gyeongju, North Gyeongsang Province, and Daegu following close behind / Traffic to Klook listings in Gyeongju rose 112 percent")
src("kt-kgs-2026", "https://www.koreatimes.co.kr/lifestyle/travel-food/20251218/korea-kicks-off-68-day-k-culture-shopping-festival-to-attract-winter-tourists", "The Korea Times", "2025-12-18", "curl-today",
    "지난 회차(2026 코리아그랜드세일) 참여 브랜드",
    "Popular Korean brands such as CJ Olive Young, Musinsa Standard, Samhwa Fishcake and Ktown4u are joining in, offering discounts of up to 90 percent and limited-edition souvenirs.")
src("seoul-winterfesta-2025-result", "https://news.seoul.go.kr/culture/archives/531388", "서울특별시(보도자료)", "2026-01-06", "curl-today",
    "작년 광화문마켓 소상공인 매출",
    "총 45개 부스에 참여한 135개 소상공인팀은 10억원 이상의 매출을 올리며 평균매출은 5400만원으로 전년 대비 87% 이상 증가 / 크리스마스 소품과 따뜻한 먹거리로 축제 분위기를 북돋운 ‘광화문마켓’")
src("seoul-mediahub-2016544", "https://mediahub.seoul.go.kr/archives/2016544", "내 손안에 서울(서울시 매체, 시민기자)", "2025-12-19", "curl-today",
    "작년 광화문마켓에서 파는 것",
    "핸드메이드 털장갑과 목도리부터 … 오너먼트, 그리고 … 향초와 디퓨저까지 / 아기자기한 스노우볼, 따뜻한 감성의 무드등, 그리고 크리스마스 리스 등은 … 방문객들의 구매 욕구를 자극한다")

deal("klook-bf-2026",
  buys=[B("클룩 코레일 기차표(4/20~5/11): 예약 많은 목적지 1위 부산, 다음 경주·대구", "kh-klook-rail", "2026-05-19", "확실(회사 발표)", "플랫폼 예약 순위(행사 자료 아님)")],
  interest=[B("클룩 상품 조회(전년 같은 기간 대비): 경주 +112%, 부산 +28%, 대구 +23%. 부산 하루 투어 +53%, 경주월드 이용권 +73%", "kh-klook-rail", "2026-05-19", "확실(회사 발표)", "조회")],
  brands=[], gaps=["Klook 블프 공식 발표 자체를 아직 못 찾음(deals.json도 '예상')", "블프 기간 판매 순위 자료 없음"])
deal("korea-grand-sale-2027", buys=[], brands=[],
  context=[B("지난 회차(2026, 12/17~2/22) 참여로 보도된 브랜드: 올리브영, 무신사 스탠다드, Samhwa Fishcake(기사 영문 표기 그대로, 한국어 이름 확인 못 함), 케이타운포유 — 최대 90% 할인·한정 기념품", "kt-kgs-2026", "2025-12-18", "경향", "참여 브랜드(구매 자료 아님)")],
  gaps=["지난 회차에 실제 많이 팔린 품목·결과 자료: 못 찾음(공식 사이트 en.koreagrandsale.co.kr 이 환경에서 안 열림)", "올해 참여 브랜드·할인 내용: 미발표"])
deal("seoul-winter-market-2026",
  buys=[B("작년 광화문마켓: 소상공인 135팀 매출 10억 원 이상, 팀 평균 5,400만 원(전년 대비 +87% 이상). 품목별 매출은 발표 없음", "seoul-winterfesta-2025-result", "2026-01-06", "확실", "작년 행사 전체 매출")],
  context=[B("작년 마켓에서 판 것: 스노우볼·무드등·크리스마스 리스, 손뜨개 장갑·목도리, 오너먼트, 향초·디퓨저, 먹거리", "seoul-mediahub-2016544", "2025-12-19", "경향(시민기자 현장 기사)", "판매 품목(판매량 아님)")],
  brands=[], na="소상공인 마켓이라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["올해 참여 업체·품목: 미발표"])
deal("ttukseom-xmas", buys=[], brands=[], na="마켓 행사라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["공식 발표 전(deals.json도 블로그 1곳만 출처). 작년 판매 자료 못 찾음"])
AIR_GAP = "노선별 예약·판매 자료 없음(출처 기사 매체 이 환경에서 안 열림). 여행 검색 순위 기사(아고다·스카이스캐너)는 이 항공사 특가와 이어지는 자료가 아니라서 넣지 않음"
for i in ["trinity-nov", "cathay-bf", "jejuair-flex", "eastar-promo"]:
    deal(i, buys=[], brands=[], na="항공권 특가라 '계열별 대표 브랜드' 칸은 해당 없음", gaps=[AIR_GAP])
