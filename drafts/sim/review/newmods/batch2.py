from data import *
src("kt-lotte-744", "https://www.koreatimes.co.kr/business/companies/20261006/lotte-department-store-tops-744-mil-in-foreign-customer-sales", "The Korea Times (롯데백화점 발표)", "2026-10-06", "curl-today",
    "롯데 외국인 고객 매출: 명품 2배 이상, K패션 2배, 식품관 +50%",
    "Luxury sales to foreign customers more than doubled from last year, while Korean fashion sales doubled. Foreign spending at food halls and restaurants increased 50 percent.")
src("kt-dept-h1", "https://www.koreatimes.co.kr/business/20260713/3-major-department-stores-post-record-h1-foreign-sales-amid-k-wave", "The Korea Times (연합)", "2026-07-13", "curl-today",
    "롯데 명동 K패션 존 '키네틱 그라운드' 매출 70% 외국인",
    "foreign shoppers accounting for 70 percent of sales at Kinetic Ground, a dedicated K-fashion zone targeting young global consumers")
src("kt-shinsegae-holiday", "https://www.koreatimes.co.kr/business/companies/20260429/shinsegae-goes-all-out-to-capitalize-on-holiday-weeks-in-china-japan", "The Korea Times", "2026-04-29", "curl-today",
    "신세계 외국인 고객 1분기 분야별 증가율",
    "In the first quarter, Shinsegae Department Store saw sales to foreign shoppers surge, with women's fashion jumping 99.6 percent from the previous quarter. Men's fashion rose 121 percent and the beauty segment increased 91.2 percent.")
src("kh-tourists-dept", "https://www.koreaherald.com/article/10675383", "The Korea Herald", "2026-02-12", "curl-today",
    "신세계 외국인 명품 +67%(2025 하반기)",
    "Shinsegae saw foreign spending on luxury goods rise 67 percent in the second half of last year, while overall luxury sales grew by less than 20 percent.")
src("kh-grand-festival", "https://www.koreaherald.com/article/10916132", "The Korea Herald", "2026-10-27", "curl-today",
    "코리아 그랜드 페스티벌 면세점 할인 품목(주류·화장품) — 할인 품목이지 판매 순위 아님",
    "Twenty-five duty-free shops nationwide, including Lotte, Shilla and Shinsegae, will cut prices on liquor and cosmetics by up to 25 percent.")

LOTTE = B("외국인 고객 매출(전년 대비, 기간은 기사에 없음): 명품 2배 이상, K패션 2배, 식품관·식당 +50%", "kt-lotte-744", "2026-10-06", "경향", "출처 분류: 외국인 고객 매출(세일 자료 아님)")
KG = B("명동 본점 K패션 전용 구역 '키네틱 그라운드': 상반기 매출 70%가 외국인", "kt-dept-h1", "2026-07-13", "경향", "출처 분류: 외국인 고객(세일 자료 아님)")
SSG1 = B("외국인 고객 1분기 매출(전 분기 대비): 남성 패션 +121%, 여성 패션 +99.6%, 뷰티 +91.2%", "kt-shinsegae-holiday", "2026-04-29", "경향", "출처 분류: 외국인 고객(세일 자료 아님)")
SSG2 = B("외국인 명품 구매 +67%(2025년 하반기). 같은 기간 전체 명품 매출은 20% 미만 증가", "kh-tourists-dept", "2026-02-12", "경향", "출처 분류: 외국인 고객(세일 자료 아님)")
def brooks(branches):
    return R("아메리칸 클래식 (출처 표현)", "브룩스브라더스", "1~10월 무신사·29CM 등 5개 플랫폼 합산 매출 +51%. 판매 매장: " + branches, "cj-brooks", "2026-11-16", "확실", "이번 정기세일 할인 대상인지 확인 못 함")
DEPT_GAP = "이번 겨울 정기세일에서 실제 많이 팔린 품목: 세일 출처(zdnet) 포함 관련 언론이 이 환경에서 안 열림 → 확인 못 함"

deal("dept-winter-2026",
  buys=[LOTTE, SSG1],
  brands=[brooks("롯데 잠실·동탄, 신세계 대구·타임스퀘어, 현대 판교")],
  gaps=[DEPT_GAP, "세 백화점 공통 '전체 고객' 기준 품목 순위는 못 찾음. 있는 건 회사가 '외국인 고객'으로 나눈 자료뿐"])
deal("dept-shinsegae", buys=[SSG1, SSG2], brands=[brooks("신세계 대구점·타임스퀘어점")], gaps=[DEPT_GAP])
deal("dept-lotte", buys=[LOTTE, KG], brands=[brooks("롯데 잠실점·동탄점")], gaps=[DEPT_GAP])
deal("dept-hyundai", buys=[], brands=[brooks("현대 판교점")],
  gaps=[DEPT_GAP, "현대백화점 품목별 자료: 연 기사(KT 7/13, KH 5/10)에 총액·증가율만 있고 품목 없음"])
deal("shilla-dfs-bf", buys=[], brands=[],
  gaps=["신라면세점 블프 판매 순위·인기 품목: 자료 못 찾음(shilladfs.com은 안내 페이지만, 관련 언론 대부분 이 환경에서 안 열림)",
        "참고: 10/30~11/15 코리아 그랜드 페스티벌 때 면세점 25곳 할인 품목은 주류·화장품(KH 10/27) — 할인 품목이지 '많이 산 것'이 아니라서 넣지 않음",
        "The Korea Herald 2013 '신라면세점 화장품 판매 1위 설화수' — 13년 전이라 넣지 않음"])
