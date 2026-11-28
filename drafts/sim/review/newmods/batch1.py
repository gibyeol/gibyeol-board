from data import *
src("wondu-musinsa-bf-1625", None, "무신사 앱 '무진장 26 겨울 블프' 집계 화면 (원두 제공, 비공개)", "2026-11-26 16:25", "owner-screen",
    "브랜드 판매 금액 순위 1·5~10위, 전체 판매액·브랜드 수", "1 무신사 스탠다드 10,467,458,440원 / 5 아디다스 / 6 노스페이스 / 7 디미트리블랙 / 8 아웃스탠딩 / 9 드로우핏 / 10 수아레 (2~4위 화면에 없음)")
src("wondu-musinsa-ranking-1788", None, "무신사 앱 랭킹 '전체' 탭 화면 (원두 제공 [7eb4ec94#1788])", "2026-11-26 16:2x", "owner-screen",
    "전체 랭킹 1~6위·10위·13위 중 보이는 칸", "1 반스 컴피쿠시 원 / 2 디미트리블랙 Comfortemp 미드웨이트 패딩 / 3 아디다스 도쿄 / 4 어그 타즈먼 II / 5 어그 클래식 미니 II / 6 어그 타즈먼 II / 10 노스페이스 / 13 어그")
src("wondu-musinsa-lp-reviews-1827", None, "무신사 앱 '경량패딩' 검색 후기 많은 순 화면 (원두 제공 [7eb4ec94#1827])", "2026-11-26 17:04", "owner-screen",
    "후기 많은 순 12개(광고 2개 표시)", "1 예일 웜업 퀼팅자켓 ★4.9 후기 1만+ / 7 수아레 라이트 시어쉘 패딩 점퍼 ★4.9 후기 7천+ (후기순 = 판매순 아님)")
src("kh-puffers", "https://www.koreaherald.com/article/10908829", "The Korea Herald", "2026-10-20", "curl-today",
    "무신사 경량 패딩 8월 +718%, 무신사 스탠다드·노스페이스 품절",
    "sales in the lightweight padded jacket category rose 718 percent in August from a year earlier / The Cloudy Blue colorway has sold out in all men's and women's sizes and ranked No. 1 in sales / In 2025, its initial stock sold out in about 40 minutes despite a limit of one per customer. This year, the Real Black and Black colorways have again sold out in all sizes.")
src("cj-brooks", "https://cjnews.cj.net/아메리칸-클래식에-빠진-mz-브룩스브라더스-무신/", "CJ 뉴스룸(브랜드웍스 코리아 발표)", "2026-11-16", "staged",
    "브룩스브라더스 5개 플랫폼 합산 매출 +51%, 판매처",
    "2026년 1~10월 무신사·29CM·SSF샵·코오롱몰·LF몰 등 5개 패션 플랫폼의 합산 매출이 전년 동기 대비 51% 증가 / 롯데백화점 잠실점·동탄점, 신세계백화점 대구점·타임스퀘어점, 현대백화점 판교점 …에서 만나볼 수 있다")
src("kh-fur-collars", "https://www.koreaherald.com/article/10946254", "The Korea Herald", "2026-11-23", "staged",
    "퍼 수요 증가(업계 관계자, 수치 없음)", "Demand for fur is growing as a winter fashion item … / Most of it is faux, and much of it is aimed at a younger crowd.")
src("kh-collabs-fleece", "https://www.koreaherald.com/article/10937465", "The Korea Herald", "2026-11-15", "curl-today",
    "유니클로 × 세실리에 반센 1차 품절, 2차 가을·겨울 출시",
    "Uniqlo is set to release its second collection with Danish designer Cecilie Bahnsen on Friday. … Shirred dresses and T-shirts from that line sold out within hours of release.")

deal("musinsa-bf",
  buys=[
    B("브랜드 판매 금액 1위 무신사 스탠다드(약 104.7억 원). 5위 아디다스, 6위 노스페이스, 7위 디미트리블랙, 8위 아웃스탠딩, 9위 드로우핏, 10위 수아레", "wondu-musinsa-bf-1625", "2026-11-26 16:25", "확실", "행사 판매 순위(브랜드)"),
    B("무신사 전체 랭킹 상위: 반스 컴피쿠시 원(1), 디미트리블랙 미드웨이트 패딩(2), 아디다스 도쿄(3), 어그 타즈먼 II·클래식 미니 II(4~6)", "wondu-musinsa-ranking-1788", "2026-11-26 16:2x", "확실", "플랫폼 랭킹(행사 기간 중)"),
    B("경량 패딩: 8월 카테고리 매출 +718%(전년 같은 달 대비)", "kh-puffers", "2026-10-20", "경향", "카테고리 매출 증가(행사 전 수치)"),
  ],
  brands=[
    R("경량 패딩 (무신사 카테고리)", "무신사 스탠다드", "시티 레저 후디드 라이트 다운 '클라우디 블루' 판매 1위·남녀 전 사이즈 품절. 10만 원대", "kh-puffers", "2026-10-20", "경향"),
    R("경량 패딩 (무신사 카테고리)", "노스페이스", "벤투스 온 재킷: 작년 1인 1개 제한에도 약 40분 만에 품절, 올해 리얼블랙·블랙 전 사이즈 품절", "kh-puffers", "2026-10-20", "경향"),
    R("'경량패딩' 검색 후기 많은 순", "예일", "웜업 퀼팅자켓 후기 1만+, 평점 4.9 (후기순 1위)", "wondu-musinsa-lp-reviews-1827", "2026-11-26 17:04", "확실", "후기 수 순서이지 판매 순위 아님"),
    R("'경량패딩' 검색 후기 많은 순", "수아레", "라이트 시어쉘 패딩 점퍼 후기 7천+, 평점 4.9. 블프 브랜드 판매 10위", "wondu-musinsa-lp-reviews-1827", "2026-11-26 17:04", "확실", "후기 수 순서이지 판매 순위 아님"),
    R("아메리칸 클래식 (출처 표현)", "브룩스브라더스", "1~10월 무신사·29CM 등 5개 플랫폼 합산 매출 +51%", "cj-brooks", "2026-11-16", "확실", "이번 블프 할인 대상인지는 확인 못 함"),
  ],
  gaps=["블프 품목별(아우터·신발 등) 판매 순위: musinsa.com 봇 차단 → 확인 못 함", "2~4위 브랜드: 받은 화면에 없음"],
  leads=["검색 요약에만 보임(원문 미대조): 무진장 25 겨울 블프 여성 아우터 1위 팬시클럽 아일렛 퍼 MA-1, 남성 신발 1위 킨치 샤워 808, 뷰티 1위 존바바토스 아티산 EDT — 작년 행사, musinsa.com 차단으로 원문 못 엶"])

deal("musinsa-offline-codes",
  buys=[
    B("무신사 전체 랭킹 상위 6개 중 3개가 어그(타즈먼 II·클래식 미니 II) — 쿠폰 키워드 '어그'와 같은 품목", "wondu-musinsa-ranking-1788", "2026-11-26 16:2x", "확실", "플랫폼 랭킹(온라인)"),
    B("퍼: 짧은 퍼 재킷·퍼 베스트·퍼 칼라 수요가 늘고 있다(업계 관계자, 수치 없음). 대부분 페이크 퍼 — 쿠폰 키워드 '퍼재킷'과 같은 품목", "kh-fur-collars", "2026-11-23", "경향(수치 없음)", "업계 관계자 말"),
  ],
  brands=[],
  gaps=["MD's Pick 대상 상품 목록: musinsa.com 봇 차단 → 확인 못 함", "오프라인 매장에서 실제 많이 팔린 품목: 자료 없음", "랭킹은 온라인 앱 화면. 매장 판매와 같은지 모름"])

deal("musinsa-archive",
  buys=[], brands=[],
  gaps=["행사 전(12/3 시작). 이 세일 품목·판매 자료 없음", "작년 아카이브 세일 결과 기사: 이 환경에서 열리는 매체에서 못 찾음"])

deal("uniqlo-bf",
  buys=[
    B("세실리에 반센 협업: 1차(5월) 셔링 원피스·티셔츠 몇 시간 만에 품절. 2차(가을·겨울, 플리스 위주)는 11/20 출시", "kh-collabs-fleece", "2026-11-15", "경향", "품절 보도(블프 할인 대상인지 모름)"),
  ],
  brands=[],
  na="단일 브랜드 세일이라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["이번 블프에서 많이 팔린 품목: uniqlo.com 이 환경에서 차단, 관련 기사 못 찾음", "히트텍 인기: 2017년 기사만 검색에 보이고 원문 안 열림(옛 주소가 다른 기사로 넘어감)"],
  leads=["검색 요약에만 보임: 코리아타임스 2017 '히트텍은 한국에서 유니클로 인기 상품 중 하나' — 원문 못 엶, 9년 전"])

deal("spao-bf",
  buys=[], brands=[],
  na="단일 브랜드 세일이라 '계열별 대표 브랜드' 칸은 해당 없음",
  gaps=["이번 블프 품목·판매 자료 없음(spao.com·관련 기사 매체 이 환경에서 차단)", "한국소비자원 다운 재킷 시험(2013): 스파오 남성 다운이 무거운 제품 중 가장 따뜻·저렴 — 13년 전 제품이라 넣지 않음"])
