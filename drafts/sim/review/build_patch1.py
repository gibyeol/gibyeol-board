import json, re, sys, os
D = sys.argv[1]  # dl_m1 dir
OUT = sys.argv[2]
C = "2026-11-29"
VS = "https://english.visitseoul.net/"
SRC = {
 VS+"attractions/Gyeongbokgung/ENP000072": "vs_ENP000072.html",
 VS+"events/Changing-of-the-Royal-Guard-at-Gyeongbokgung-Palace-en/ENP008256": "vs_ENP008256.html",
 VS+"attractions/Jongmyo/ENP000507": "vs_ENP000507.html",
 VS+"attractions/Deoksugung-Palace/ENP002046": "vs_ENP002046.html",
 VS+"attractions/Changgyeonggung-Palace/ENP000297": "vs_ENP000297.html",
 VS+"events/Changing-of-the-Royal-Guard-at-Deoksugung-Palace/ENP008609": "vs_ENP008609.html",
 "https://www.museum.go.kr/ENG/contents/E0105010000.do": "nm_dir.html",
 "https://www.museum.go.kr/ENG/contents/E0101010000.do": "nm_hours.html",
 VS+"attractions/NationalMuseumofKorea/ENP000433": "vs_ENP000433.html",
 VS+"shopping/Gwangjang-Market/ENP000286": "vs_ENP000286.html",
 "https://hangang.seoul.go.kr/www/contents/671.do?mid=476": "hg_yd_way.html",
 "https://hangang.seoul.go.kr/www/contents/669.do?mid=473": "hg_yd_intro.html",
 "https://hangang.seoul.go.kr/www/contents/665.do?mid=466": "hg_bp_way.html",
 VS+"restaurants/Euljiro-Nogari-Alley/ENPf8bj59": "vs_ENPf8bj59.html",
 VS+"editorspicks/An-A-to-Z-of-Euljiro-Days-that-Build-Nights-that-Spill/ENN0zl5gc": "vs_ENN0zl5gc.html",
 VS+"entertainment/Hanbok-That-Day/ENP027997": "vs_ENP027997.html",
 VS+"editorspicks/hanboken/ENN024951": "vs_ENN024951.html",
 VS+"attractions/Bukchon-Hanok-Village/ENP000261": "vs_ENP000261.html",
}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import html as H
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in ('script','style','noscript'): s.skip+=1
        if t in ('br','p','div','li','tr','h1','h2','h3','h4','dt','dd','td','th'): s.out.append('\n')
    def handle_endtag(s,t):
        if t in ('script','style','noscript'): s.skip=max(0,s.skip-1)
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
_cache={}
def text(url):
    if url not in _cache:
        p=P(); p.feed(open(os.path.join(D,SRC[url]),encoding='utf-8',errors='replace').read())
        _cache[url]=re.sub(r'\s+',' ',''.join(p.out).replace('\xa0',' '))
    return _cache[url]
def norm(q): return re.sub(r'\s+',' ',q.replace('\xa0',' ')).strip()
def src(url,quote): return {"url":url,"quote":quote,"checked":C}
def fact(t,url,quote,**kw):
    d={"text_ko":t,"source_url":url,"quote":quote,"checked":C}; d.update(kw); return d

GB=VS+"attractions/Gyeongbokgung/ENP000072"
patch={}

patch["gyeongbokgung-morning"]={
 "getting_there":"3호선 경복궁역 5번 출구에서 약 490m, 또는 5호선 광화문역 2번 출구에서 약 470m(거리는 비짓서울 표기, 걷는 시간은 출처에 없음)",
 "getting_there_source":src(GB,"Subway Line 3, Gyeongbokgung Station, Exit 5, 492m"),
 "getting_there_source_extra":[src(GB,"Subway Line 5, Gwanghwamun Station, Exit 2, 471m")],
 "facts_add":[
  fact("영어 해설 관람: 매일 11:00·13:30·15:30(화요일 제외, 2026 기준)",GB,"English tours are available daily at 11:00, 13:30, and 15:30 (except on Tuesdays.)"),
  fact("정기 해설은 예약 없이 참여(10명 이상 단체만 예약)",GB,"Groups of less than ten individuals can participate in the guided tour without reservation."),
  fact("(기존 사실 출처 보강) 11·12월 9:00–17:00",GB,"November & December: 09:00 - 17:00"),
  fact("(기존 사실 출처 보강) 1·2월 9:00–17:00",GB,"January & February: 09:00 - 17:00"),
  fact("(기존 사실 출처 보강) 입장 마감은 닫기 1시간 전",GB,"*Last entry one hour before closing*"),
  fact("(기존 사실 출처 보강) 휴궁일이 공휴일과 겹치면 열고, 그다음 공휴일 아닌 날에 쉼(2026 기준)",GB,"If a public holiday and a closed day overlap, the doors will be opened. As a result, the first non-holiday following the open holiday will be the closed day. (As of 2026)"),
 ],
 "conflicts":[
  fact("비짓서울 수문장 행사 페이지(2025.9.24 수정)는 수문군 공개 훈련을 9:30·13:30(15분)으로 적음 — 모듈의 '9:35'(서울 미디어허브)와 다름. 어느 쪽이 지금 값인지 확인 필요",VS+"events/Changing-of-the-Royal-Guard-at-Gyeongbokgung-Palace-en/ENP008256","Gatekeeper Military Training: 9:30, 13:30 (Running time 15 min.)"),
 ],
 "resolved_unverified":["가까운 역·출구(페이지에 없음)"],
 "still_unverified":["2027년 이후 요금(인상 시기 미정) — 궁능유적본부 사이트가 열리지 않아 확인 못 함"],
}

JM=VS+"attractions/Jongmyo/ENP000507"
patch["jongmyo-shrine"]={
 "getting_there":"1·3·5호선 종로3가역 8번 출구에서 약 220m(비짓서울 표기 거리)",
 "getting_there_source":src(JM,"Subway Lines 1/3/5 Jongno 3-ga Station Exit 8, 220m"),
 "facts_add":[
  fact("예상(비짓서울 2026.9 수정 페이지, 궁능유적본부 사이트와 대조 못 함): 월·수·목·금 해설 관람 — 영어 10:00·12:00·14:00·16:00",JM,"English Guided Tour Times: 10:00 / 12:00 / 14:00 / 16:00",confidence="예상"),
  fact("예상(같은 출처): 일본어 09:40·11:40·13:40·15:40, 중국어 11:00·15:00",JM,"Japanese Guided Tour Times: 09:40 / 11:40 / 13:40 / 15:40",confidence="예상"),
  fact("예상(같은 출처): 한국어 9:20부터 매시 20분(16:20까지, 3~9월은 16:40 추가), 약 1시간",JM,"Korean Guided Tour Times: 9:20 / 10:20 / 11:20 / 12:20 / 13:20 / 14:20 / 15:20 / 16:20 / (March to September) 16:40 *Duration: 1 hour",confidence="예상"),
  fact("(기존 사실 출처 보강) 자유 관람일(토·일·공휴일·매달 마지막 수요일) 11~1월 9:30–17:30, 입장 마감 16:30",JM,"November to January: 09:30-17:30 (Last entry at 16:30)"),
 ],
 "notes":["같은 비짓서울 페이지에 '정전 출입 제한(2024년 하반기까지)' 문구가 그대로 남아 있음 — 모듈 story(2025.4 정전 재개)와 맞지 않아 페이지가 완전히 최신은 아님. 그래서 해설 시간은 '예상'으로만 둠"],
 "resolved_unverified":["가까운 역·출구"],
 "still_unverified":["해설 관람 시간(비짓서울 값을 '예상'으로 넣음 — 궁능유적본부 royal.khs.go.kr 열리지 않아 대조 못 함)"],
}

DS=VS+"attractions/Deoksugung-Palace/ENP002046"; CG=VS+"attractions/Changgyeonggung-Palace/ENP000297"
DSG=VS+"events/Changing-of-the-Royal-Guard-at-Deoksugung-Palace/ENP008609"
patch["evening-palace"]={
 "area_display":"덕수궁(시청역) 또는 창경궁(혜화역)",
 "getting_there":"덕수궁: 1·2호선 시청역 1번 출구에서 약 70m / 창경궁: 4호선 혜화역 4번 출구에서 약 780m(거리는 비짓서울 표기)",
 "getting_there_source":src(DS,"Subway Line 1/2 City Hall Station Exit 1, 72m"),
 "getting_there_source_extra":[src(CG,"Subway Line 4 Hyehwa Station Exit 4, 779m")],
 "facts_add":[
  fact("(기존 사실 출처 보강) 덕수궁 9:00–21:00, 입장 마감 20:00",DS,"9:00 - 21:00 (Last entry 20:00)"),
  fact("(기존 사실 출처 보강) 창경궁 9:00–21:00, 입장 마감 20:00",CG,"09:00 - 21:00 (Last entry at 20:00)"),
  fact("(기존 사실 출처 보강) 덕수궁 월요일 휴궁",DS,"Closed Mondays"),
  fact("(기존 사실 출처 보강) 창경궁 월요일 휴궁",CG,"Closed Mondays"),
  fact("(기존 사실 출처 보강) 덕수궁 외국인 성인(19~64세) 1,000원",DS,"Foreign Adults (Ages 19-64): KRW 1,000"),
  fact("(기존 사실 출처 보강) 창경궁 외국인 성인(19~64세) 1,000원",CG,"Foreign Adults (Ages 19-64): KRW 1,000"),
  fact("예상(비짓서울 행사 페이지, 마지막 수정 2019.2.13 — 오래됨): 덕수궁 대한문 앞 수문장 교대식 11:00·14:00·15:30",DSG,"11:00, 14:00, 15:30 (three times a day)",confidence="예상"),
  fact("예상(같은 출처): 월요일·비 오는 날·아주 덥거나 추운 날은 없음",DSG,"The ceremony takes place everyday except on Mondays, rainy days, and in extremely hot or cold weather.",confidence="예상"),
 ],
 "resolved_unverified":["덕수궁·창경궁 가까운 역·출구"],
 "still_unverified":["덕수궁 수문장 교대식 시간(2019년 수정 페이지 값만 있음 — '예상')","수요일 무료 시행 여부(공식 출처 못 찾음)","계절별 야간 특별관람(공식 출처 못 찾음)"],
}

NMD="https://www.museum.go.kr/ENG/contents/E0105010000.do"; NMH="https://www.museum.go.kr/ENG/contents/E0101010000.do"; NMV=VS+"attractions/NationalMuseumofKorea/ENP000433"
patch["national-museum-of-korea"]={
 "area_display":"국립중앙박물관(용산 이촌)",
 "area_suggest":"용산(이촌역) — 서울 용산구 서빙고로 137",
 "getting_there":"4호선·경의중앙선 이촌역 2번 출구로 나와 용산가족공원 쪽으로 약 150m 걷기",
 "getting_there_source":src(NMD,"Take Line 4 or the Gyeongui-Joungang Line (Munsan-Yongmun) to Ichon Station. Go out Exit 2, and walk 150m toward Yongsan Family Park."),
 "facts_add":[
  fact("이촌역 엘리베이터는 1·2번 출구 쪽에 있음",NMD,"An elevator is located in the direction of Exit 1 and Exit 2 of Ichon Station."),
  fact("이촌역과 박물관을 잇는 지하 통로 '박물관 나들길' 7:00~23:00",NMD,"Museum Nadeulgil (An underground path linking Ichon Station) 7:00 am ~ 11:00 pm",quote_note="페이지에서 이어진 세 줄을 한 줄로 이음"),
  fact("입장 마감은 닫기 30분 전",NMH,"Admission closes 30 minutes before closing time."),
  fact("상설전시·어린이박물관·무료 특별전은 무료, 유료 특별전만 요금",NMH,"Charged: Charged Special exhibitions"),
  fact("외국어 해설(영어·중국어·일본어): 월~금 10:30·13:00(요일별 언어 표기 없음), 토·일 영어·일본어 10:30·13:00, 중국어 13:00",NMV,"Guided Tour Times: Mon–Fri at 10:30 AM and 1:00 PM Sat/Sun (English/Japanese) at 10:30 AM and 1:00 PM; (Chinese) at 1:00 PM"),
  fact("해설 모이는 곳: 상설전시관 1층 대한제국실 앞",NMV,"Meeting Location: In front of the Korean Empire on the first floor of the Permanent Exhibition Hall"),
 ],
 "resolved_unverified":["위치·가까운 역·출구(페이지에 없음)"],
 "still_unverified":["특별전 요금(전시마다 다름 — 유료 특별전이 있다는 것만 확인)"],
}

GJ=VS+"shopping/Gwangjang-Market/ENP000286"
patch["gwangjang-market-food"]={
 "area_display":"광장시장(종로5가)",
 "getting_there":"1호선 종로5가역 8번 출구에서 약 60m(비짓서울 표기 거리)",
 "getting_there_source":src(GJ,"Subway Line 1 Jongno 5-ga Station Exit 8, 62m"),
 "facts_add":[
  fact("먹거리 골목은 매일 9:00–23:00, 연중 영업",GJ,"Food Alley, Daily 09:00 - 23:00 KST"),
  fact("시장 전체(옷 가게 등)는 9:00–18:00, 일요일 휴무",GJ,"Daily 09:00 - 18:00 KST *Closed Sundays*"),
  fact("인기 음식: 빈대떡, 모둠전, 마약김밥, 순대·머리고기, 육회, 고기완자",GJ,"Favorite foods at Gwangjang Market include Bindae-tteok (Mung Bean Pancake,) Modum-jeon (Assorted Savory Pancakes,) Mayak Gimbab, Sundae (Korean Sausage) and Head Meat, Yukhoe (Beef Tartare ), and Korean style meatballs."),
  fact("2층에 한복·빈티지 옷 가게",GJ,"we recommend that you visit the hanbok stores and vintage clothing shops on the 2nd floor."),
 ],
 "conflicts":[
  fact("비짓서울은 먹거리 골목이 '연중 영업'이라고 씀 — 모듈의 '시장·식당은 설 연휴 휴무를 각자 정함'과 같이 쓸 때 문구 조정 필요(가게마다 쉬는 날이 다를 수 있음)",GJ,"Food Alley open year round"),
 ],
 "resolved_unverified":["위치·가까운 역·출구","영업시간·휴무일","대표 메뉴(가격은 아님)"],
 "still_unverified":["메뉴 가격(공식 출처 없음)","실내/야외 여부(출처에 명시 없음)"],
}

YW="https://hangang.seoul.go.kr/www/contents/671.do?mid=476"; YI="https://hangang.seoul.go.kr/www/contents/669.do?mid=473"; BW="https://hangang.seoul.go.kr/www/contents/665.do?mid=466"
patch["hangang-ramyeon"]={
 "area_display":"여의도한강공원",
 "park_choice":{"choice":"여의도한강공원","who":"Claude 판단(원두 결정 아님)","basis":"한강공원 공식 누리집 기준 지하철에서 가장 가까움(여의나루역 2·3번 출구 도보 1분). 비교한 반포는 고속터미널역에서 도보 약 15분. 다만 공원 안 편의점이 CU인지·라면 조리기가 있는지는 공식 출처로 확인 못 함",
   "compare_source":src(BW,"8-1, 8-2번 출구(또는 고투몰 G1출구) 에서 도보 약 15분(반포대교 방향)")},
 "getting_there":"5호선 여의나루역 2·3번 출구에서 걸어서 약 1분(공원 중심부로 바로 연결)",
 "getting_there_source":src(YW,"2, 3번출구 (도보 1분 - 공원 중심부 연결)"),
 "facts_add":[
  fact("엘리베이터는 여의나루역 2번 출구 근처",YW,"♿ 엘리베이터: 2번 출구 인근 위치 (교통약자 권장)"),
  fact("여의도한강공원 안 매점(편의점) 4곳 — 브랜드와 라면 조리기 여부는 공식 페이지에 없음",YI,"매점(편의점)4, 주차장5, 어린이놀이터1, 화장실24, 음수대, 그늘막, 의자 등 여의도한강공원 시설 알아보기"),
 ],
 "resolved_unverified":["어느 한강공원인지(공원만 — Claude 판단, 원두 확인 필요)","가는 역·출구"],
 "still_unverified":["어느 매장인지(CU 여부·라면 조리기 여부 — CU 매장 검색이 결과를 주지 않음)","영업시간","공원 안 이동 거리(walk)","겨울 야외 이용"],
}

EN=VS+"restaurants/Euljiro-Nogari-Alley/ENPf8bj59"; EA=VS+"editorspicks/An-A-to-Z-of-Euljiro-Days-that-Build-Nights-that-Spill/ENN0zl5gc"
patch["euljiro-hipjiro-evening"]={
 "area_display":"을지로(을지로3가 노가리 골목)",
 "getting_there":"2·3호선 을지로3가역 3번 출구에서 약 86m(노가리 골목)",
 "getting_there_source":src(EN,"Subway Line 2/3, Euljiro 3-ga Station, Exit 3, 86m"),
 "facts_add":[
  fact("골목 위치: 노가리 골목 — 서울 중구 충무로9길 12 일대",EN,"04543 12 Chungmuro 9-gil, Jung-gu, Seoul"),
  fact("노가리(말린 명태)와 맥주를 중심으로 한 술 문화",EN,"a unique Korean drinking culture centered on nogari (dried pollack) and beer"),
  fact("저녁이면 바깥 테이블까지 자리가 없을 만큼 붐빔",EN,"In the evenings, the alley is crowded to the extent that even outdoor tables have no vacancies"),
  fact("노천 호프는 1980년대부터, 근처 인쇄소 노동자에게 싼 안주를 팔던 곳",EA,"These open-air beer “hofs” date back to the 1980s, serving affordable anju (drinking snacks) to workers from the nearby printing shops."),
  fact("네온 골목: 을지로3가역 11번 출구에서 약 158m",EA,"Line 2/3, Euljiro3ga Station, exit 11 (approx. 158 m on foot)"),
 ],
 "notes":["비짓서울 노가리 골목 장소 페이지는 'IMF 외환위기 때 빠르게 인기'라고 쓰고, 같은 사이트 기사(2025.8)는 '1980년대부터'라고 씀 — 둘 다 쓰려면 '1980년대에 생겨 IMF 때 인기'로 읽힘(충돌은 아님)"],
 "resolved_unverified":["가까운 역·출구","골목 위치"],
 "still_unverified":["특정 가게 이름·영업시간(골목 단위만 확인)"],
}

patch["cu-ramyun-library-hongdae"]={
 "getting_there":None,
 "getting_there_source":None,
 "facts_add":[],
 "resolved_unverified":[],
 "still_unverified":["영업시간","가까운 역·출구","현재 조리비·할인"],
 "notes":["시도한 공식 출처: CU 매장 검색(cu.bgfretail.com/store — 이름 검색 결과 없음), CU 새로운소식 검색(결과 0), CU 영문 사이트(언급 없음), 비짓서울 검색('Ramyeon Library'·'Ramyun Library' 결과 없음). 공식 출처로 채운 것 없음"],
}

hb_fact=fact("비짓서울 경복궁 안내(2026 기준): 한복을 제대로 갖춰 입으면 경복궁 무료 입장 — 세부 규정은 공식 지침 참고",GB,"Yes, you can. You can enter Gyeongbokgung Palace for free if you wear a complete hanbok.")
patch["hanbok-palace"]={
 "getting_there":"(경복궁 기준) 3호선 경복궁역 5번 출구에서 약 490m, 또는 5호선 광화문역 2번 출구에서 약 470m",
 "getting_there_source":src(GB,"Subway Line 3, Gyeongbokgung Station, Exit 5, 492m"),
 "facts_add":[
  hb_fact,
  fact("한복 대여점은 인사동·북촌·삼청동에 많음(비짓서울 기사, 2026.6.23 정보 기준)",VS+"editorspicks/hanboken/ENN024951","Many hanbok rental shops can be found throughout the traditional districts of Insadong, Bukchon, and Samcheong-dong."),
 ],
 "reference_only":[
  fact("실명 가게 예(쓸지 판단 필요, 한 곳 값이라 시세 아님): 비짓서울 등록 대여점 'Hanbok That Day' — 대여 1만 원부터, 매일 9:30–19:00, 3호선 안국역 1번 출구에서 약 760m",VS+"entertainment/Hanbok-That-Day/ENP027997","Hanbok Rental: Starting at 10,000 won"),
 ],
 "resolved_unverified":[],
 "partially_resolved":["대여점 위치(지역: 인사동·북촌·삼청동)","한복 대여 가격(한 곳 시작가만)"],
 "still_unverified":["한복 대여 가격 시세","대여점별 위치·영업시간"],
}

BK=VS+"attractions/Bukchon-Hanok-Village/ENP000261"
patch["bukchon-hanok-village"]={
 "getting_there":"3호선 안국역 3번 출구에서 약 520m(비짓서울 표기 거리)",
 "getting_there_source":src(BK,"Subway Line 3 Anguk Station Exit 3, 516m"),
 "facts_add":[
  fact("(기존 사실 출처 보강) 관광 가능 10:00~17:00, 17:00~다음 날 10:00에는 제한구역 출입 금지. 연중",BK,"10:00 ~ 17:00 (Restricted Hours: 17:00 ~ 10:00 the following day; visitors are prohibited from entering restricted areas during these hours)"),
  fact("문이 열려 있어도 집 안을 사진·영상으로 찍지 않기",BK,"Please do not take photos or film the interiors of houses, even if the doors are open"),
  fact("단체는 10명 이하",BK,"Please keep group visits small, with a maximum of 10 visitors"),
  fact("마이크·확성기 쓰지 않기",BK,"Please do not use microphones, megaphones, or loudspeakers"),
  fact("옛 한옥 분위기를 느끼기 좋은 곳은 가회동",BK,"The best place within Bukchon to experience the old hanok atmosphere may be Gaehoe-dong."),
  fact("한옥을 고친 갤러리·전통 공방·식당이 있음(카페 언급은 없음)",BK,"There are also art galleries, traditional workshops, and restaurants that have been built out from from hanok",quote_note="'from from'은 원문 그대로"),
 ],
 "resolved_unverified":["가까운 역·출구(북촌 기준은 페이지에 없음)"],
 "still_unverified":["북촌 카페·가게 정보(갤러리·공방·식당이 있다는 일반 설명만)"],
}

patch["_meta"]={
 "made":C,"by":"Claude 하위 작업(독립 검토 전 초안)",
 "unreachable":["royal.khs.go.kr(연결 끊김, 3회 시도)","www.khs.go.kr·jm.khs.go.kr(프록시 거부)","hanok.seoul.go.kr(프록시 거부)","www.kwangjangmarket.co.kr(프록시 거부)","english.visitkorea.or.kr 관광지 페이지엔 교통 정보가 없음(열리긴 함)"],
 "distance_note":"비짓서울 'Transportation'의 m 값은 출처 표기 그대로이며 걷는 시간으로 바꾸지 않음(출처에 시간 없음)",
}

# verify quotes
bad=[]
def chk(url,q,where):
    if norm(q) not in text(url): bad.append((where,url,q))
for k,v in patch.items():
    if k.startswith('_'): continue
    for key in ("getting_there_source",):
        if v.get(key): chk(v[key]["url"],v[key]["quote"],k+":gt")
    for s in v.get("getting_there_source_extra",[]): chk(s["url"],s["quote"],k+":gtx")
    for lst in ("facts_add","conflicts","reference_only"):
        for f in v.get(lst,[]): chk(f["source_url"],f["quote"],k+":"+lst)
    pc=v.get("park_choice")
    if pc: chk(pc["compare_source"]["url"],pc["compare_source"]["quote"],k+":park")
if bad:
    for b in bad: print("MISMATCH",b)
    sys.exit(1)
json.dump(patch,open(OUT,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print("ok", len([k for k in patch if not k.startswith('_')]))
