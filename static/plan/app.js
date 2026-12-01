/* Nadri Seoul trip planner (site version, /plan/). Built from drafts/sim/template.html by drafts/sim/build_site.py.
   Data: static/plan/data-<lang>.js (window.NPLAN). Engine: static/plan/engine.js (window.NadriSim).
   Owner decisions are listed in drafts/sim/build_sim.py and trendmin-threads ops/progress.md. */
(function () {
'use strict';
var host = document.getElementById('nplan'); if (!host || !window.NPLAN || !window.NadriSim) return;
var LANG = host.getAttribute('data-lang') || 'en';
var D = window.NPLAN, MODS = D.mods, PHOTOS = D.photos, CLUSTERS = D.clusters, FOOD = D.food, PAGEN = D.pagen;
var PRE = {en: '', ja: '/ja', 'zh-tw': '/zh-tw', 'zh-cn': '/zh-cn', ko: '/ko'}[LANG];
NadriSim.setClusters(CLUSTERS);
var root = host.attachShadow ? host.attachShadow({mode: 'open'}) : host;
root.innerHTML = '<link rel="stylesheet" href="/static/plan/plan.css?v=' + (D.v || '') + '"><div class="wrap" id="app"></div>';
function $(s) { return root.querySelector(s); }

// ---------- interface words (ko = the prototype's words; others translated by Nadri) ----------
var U = {
ko: {
 intro_note: '프로토타입이에요. 일정 재료는 {n}곳으로 시험 중이에요.',
 title: '나만의 서울 일정 만들기', lead: '질문 5개에 고르기만 하면 일정 3개를 비교해 보여 드려요. 가입은 필요 없어요.', start: '시작하기',
 back: '← 이전', next: '다음',
 q_days: '며칠 있어요?', q_who: '누구랑 가요?', q_visit: '서울 여행은 몇 번째예요?', q_tags: '끌리는 여행 활동을 2~5개 골라 주세요', q_pace: '하루에 얼마나 돌아다닐래요?',
 days: {day: '당일', '2': '1박 2일', '3': '3일', '4': '4일', '5-6': '5~6일', '7-9': '7~9일', '10+': '10일 이상'}, day_sub: '하루 동안',
 who: {solo: '혼자', couple: '연인·부부', friends: '친구', kids: '아이와 가족', seniors: '어르신과 가족'},
 visit: {first: '처음', again: '2~3번째', many: '여러 번'}, visit_sub: {first: '대표적인 곳과 쓰는 법을 많이 넣어요', again: '가 본 곳은 덜 넣어요', many: '동네·골목 위주로 짜요'},
 pace: {slow: '느긋하게', normal: '보통', full: '꽉 채워서'}, pace_sub: {slow: '하루 2곳', normal: '하루 3곳', full: '하루 4곳'},
 q4_lead: '보기는 <a href="https://know.tour.go.kr/stat/fReportsOfForeignerDis19Re.do" target="_blank" rel="noopener">2025 외래관광객조사</a>(문화체육관광부·한국관광공사) 【문 8】 참여 활동의 관광 활동 분류예요. 고른 것: {n}개 (2~5개)',
 q4_max: ' — 5개까지예요. 바꾸려면 하나를 먼저 빼 주세요.',
 sub_h: '{x}에서 더 끌리는 쪽 <small>(Nadri가 나눈 세부 · 안 고르면 둘 다 넣어요)</small>',
 q4_later: '⑨ 공연 관람은 지금 재료가 표를 미리 사야 하는 곳뿐이라 아직 고를 수 없어요. 나머지 {n}개({list})는 일정 재료를 모으는 중이에요. 카페·골목, 야경, 한강은 공식 분류에 없어서 결과 화면의 \'더 맞추기\'에 있어요.',
 r_tag: '\'{x}\'{j} 고르셔서', r_tag_x: '\'{x}\'{j} 더 맞추기에서 고르셔서', r_first: '서울이 처음이라 대표적인 곳', r_repeat: '다시 오신 분께도 새로운 곳', r_who: '{x}에게 맞는 곳',
 r_near: '고르진 않았지만 바로 앞 장소와 같은 동네라 하나 섞었어요', r_other: '고르진 않았지만 다른 종류도 하나 넣어 봤어요', r_last: '떠나는 날이라 새 동네는 넣지 않았어요',
 r_fill: '고르신 답과 직접 관련은 없지만 빈 시간을 채웠어요', r_pair: '같은 동네라 같은 날 묶었어요', r_pairnear: '가까워서 같은 날 묶었어요', r_must: '꼭 가겠다고 고르신 곳',
 r_rest_slow: '느긋한 일정이라 쉬는 시간을 넣었어요', r_rest_tag: '휴양/휴식을 고르셔서 쉬는 시간을 넣었어요', r_rest_opt: '쉬는 시간 넣기를 고르셔서 넣었어요',
 kind: {'식당': '식당', '카페': '카페', '디저트': '디저트', '야식': '야식'},
 shop_photo: '이 가게 사진', dish_photo: '음식 예시 사진', not_shop: '이 가게 사진은 아니에요', example: '예시 사진',
 no_photo: '📷 이 가게 메뉴와 꼭 맞는 사진을 아직 못 구했어요. 실제 사진은 <a target="_blank" rel="noopener" href="{u}">네이버 지도</a>에서 볼 수 있어요.',
 solo_ok: '혼밥 가능', naver: '네이버 지도 →', basis: '근거: ', food_check: '영업시간·휴무·가격은 가기 전에 지도 앱에서 확인하세요.',
 res_h: '내 서울 일정', more: '더 맞추기', more_sub: '— 필요한 분만', all_opts: '전체 옵션', fit_opts: '답에 맞춘 옵션 <small>(전체는 아래)</small>',
 opts: {arriveEarly: '첫날 오전부터 다녀요', leaveLate: '마지막 날도 오후까지', rest: '쉬는 시간 넣기', lessWalk: '많이 걷는 곳 빼기', crowdAvoid: '사람 많은 곳 피하기', night: '밤에도 나가기', rain: '실내를 조금 더', x_cafe: '카페·골목 넣기', x_night: '야경 넣기', x_river: '한강 넣기'},
 soon: ' (준비 중)', soon_t: '자료 준비 중', avoid_h: '빼고 싶은 것', avoid: '{x} 빼기', skip_h: '이미 가 본 곳 빼기',
 later: '준비 중: 날짜(휴무일 반영), 숙소 위치, 예산, 음식 제한, 유모차·휠체어, 꼭 갈 곳의 날짜 고정, 부산·제주 더하기.',
 show_fit: '답에 맞춘 옵션만 보기', show_all: '전체 옵션 보기',
 plans: [['관심 가득', '고른 활동을 가장 많이'], ['이동 짧게', '하루를 한 동네 근처로'], ['새로운 것도', '근처의 다른 종류도 하나']],
 summary: '{pace} · {who} · {visit} · {tags} 중심 {days}', empty: '조건에 맞는 곳이 아직 부족해요. 옵션을 줄여 보세요.',
 short: '지금 재료({n}곳)로는 {a}일 중 {b}일만 짤 수 있었어요. 재료를 늘리는 중이에요.',
 slot: ['오전', '오후', '저녁'], dayn: '{n}일차', arrive_day: '도착하는 날', leave_day: '떠나는 날 — 오후엔 공항으로', lesson_h: '🧭 오늘의 서울 사용법 — ',
 day_empty: '이 날은 비워 뒀어요(재료 부족).', walk: '🚶 많이 걸어요', go_none: '🚇 가는 법: 출발 전 확인(아직 확인한 자료 없음)',
 uv: '출발 전에 공식 안내에서 확인하세요: ', route_h: '🚇 찾아가기', no_dir: '출구에서 어느 쪽으로 가는지는 아직 확인하지 못했어요. 아래 \'네이버 지도에서 길 찾기\'로 방향을 확인하세요.',
 see: '👀 가는 길에 보이는 것: ', arrive: '📍 도착하면: ', old: '🕰 일부 안내는 {y}년 기사 기준이에요. 지금과 다를 수 있어요.', unchecked: '아직 확인하지 못한 것',
 map_find: '네이버 지도에서 \'{q}\' 길 찾기 →', bbq: '🥩 고깃집 후보', near: '🍽 이 근처에서 먹기',
 need_h: '이 일정에 필요한 것', need: {essentials: '입국신고서·유심·교통카드·돈', 'seoul-areas': '여행 목적별 동네', 'airport-to-seoul': '자는 곳 기준으로', 'getting-around': '지하철·버스·택시', tag: '고른 활동과 관련'},
 fb_h: '이 일정에서 겪은 실수가 있나요?', fb_p: '사이트 각 페이지 맨 아래 의견 창에 \'기타\'로 남겨 주시면 모아서 다음 사람의 일정을 고칠 때 써요.',
 foot: '일정의 사실(시간·요금·출구)은 Nadri 가이드 페이지와 공식 안내(비짓서울·한강공원 등)에서 확인한 것만 썼고, 줄마다 근거 링크가 그 출처예요. 확인하지 못한 것은 "출발 전에 공식 안내에서 확인하세요"로 따로 적었어요. 사진 출처는 각 사진 아래에 있어요.',
 nadri: 'Nadri ',
 lessons: ['지하철: 카드 한 장, 탈 때 찍고 내릴 때 찍기. 한 번에 1,550원.', '길 찾기: 역 이름 + 출구 번호. 지도 앱에서 가게를 찾으면 가까운 역과 출구 번호가 나와요.', '식당: 테이블 태블릿이나 키오스크로 주문하는 곳이 많아요. 한국어만 나오면 파파고 카메라를 대 보세요.', '버스: 앞문으로 타고 뒷문으로 내리고, 카드는 두 번 찍기. 내린 뒤 30분 안에 타면 환승.', '편의점: 교통카드 충전, 핫팩, 야식이 다 골목 편의점에 있어요.', '택스리펀드: 여권을 보여 주면 계산대에서 부가세 일부가 바로 빠져요.', '작은 규칙: 혼밥은 흔하고 팁은 없어요. 헷갈리는 건 2인분 주문, 쓰레기통 찾기 같은 작은 것들.'],
 official: {o_food: '식도락(음식/미식) 관광', o_shop: '쇼핑', o_nature: '자연경관 감상', o_rest: '휴양/휴식', o_heritage: '고궁/역사 유적지 방문', o_tradition: '전통문화체험', o_museum: '박물관, 전시관 관람', o_kpop: 'K-POP/한류스타 관련 공연장 및 드라마/영화 촬영지 방문', o_performance: '연극, 뮤지컬, 발레 등 공연 관람', o_festival: '지역 축제 참여', o_nightlife: '유흥', o_amuse: '오락', o_beautycare: '뷰티/미용 관광', o_medical: '치료/건강검진', o_sportswatch: '스포츠/레포츠 관람', o_sportsdo: '스포츠/레포츠 참가'},
 official_ex: {o_tradition: '한복체험, 태권도, 한국음식 만들기 등', o_nightlife: '나이트라이프 활동 및 카지노 등', o_amuse: '놀이공원 및 테마파크 방문 등', o_beautycare: '마사지샵, 헤어샵, 네일케어 등 방문', o_medical: '피부과, 성형외과, 내외과 등 입원, 수술 등', o_sportswatch: '야구, 축구, 농구 등', o_sportsdo: '스키, 수영, 골프, 캠핑, 등반, 자전거, 래프팅 등'},
 short_kpop: 'K-POP/한류',
 subs: {food_market: '시장·길거리 음식', food_restaurant: '맛집·식당', beauty_shopping: '뷰티 쇼핑', fashion_shopping: '옷 쇼핑'},
 extra: {x_cafe: '카페·골목', x_night: '야경', x_river: '한강'},
 src: {'guide.michelin.com': '미쉐린 가이드', 'www.lotteshopping.com': '롯데백화점', 'www.ksponco.or.kr': '올림픽공원', 'botanicpark.seoul.go.kr': '서울식물원', 'seoulforest.or.kr': '서울숲', 'nfm.go.kr': '국립민속박물관', 'starfield.co.kr': '스타필드', 'www.koreaherald.com': '코리아헤럴드', 'english.visitseoul.net': '비짓서울', 'hangang.seoul.go.kr': '한강공원', 'www.museum.go.kr': '국립중앙박물관', 'parks.seoul.go.kr': '서울의 공원', 'english.visitkorea.or.kr': '한국관광공사', 'royal.khs.go.kr': '궁능유적본부', 'www.seoulmetro.co.kr': '서울교통공사', 'news.seoul.go.kr': '서울시', 'mediahub.seoul.go.kr': '서울 미디어허브', 'www.korea.kr': '정책브리핑'}
},
en: {
 intro_note: 'This is a prototype. It is being tested with {n} places.',
 title: 'Make your own Seoul plan', lead: 'Answer 5 quick questions and compare 3 different plans. No sign-up.', start: 'Start',
 back: '← Back', next: 'Next',
 q_days: 'How many days are you staying?', q_who: 'Who are you going with?', q_visit: 'Which trip to Seoul is this?', q_tags: 'Pick 2 to 5 things you want to do', q_pace: 'How much do you want to do in a day?',
 days: {day: 'Day trip', '2': '2 days, 1 night', '3': '3 days', '4': '4 days', '5-6': '5–6 days', '7-9': '7–9 days', '10+': '10 days or more'}, day_sub: 'One day',
 who: {solo: 'On my own', couple: 'Partner', friends: 'Friends', kids: 'Family with kids', seniors: 'Family with older parents'},
 visit: {first: 'First time', again: '2nd or 3rd time', many: 'Many times'}, visit_sub: {first: 'More of the famous places and how-tos', again: 'Fewer of the places you have likely seen', many: 'Mostly neighbourhoods and side streets'},
 pace: {slow: 'Easy', normal: 'Normal', full: 'Packed'}, pace_sub: {slow: '2 places a day', normal: '3 places a day', full: '4 places a day'},
 q4_lead: 'The choices are the activity categories of the <a href="https://know.tour.go.kr/stat/fReportsOfForeignerDis19Re.do" target="_blank" rel="noopener">2025 International Visitor Survey</a> (Ministry of Culture, Sports and Tourism and Korea Tourism Organization), question 8; names translated by Nadri. Picked: {n} (2–5)',
 q4_max: ' — that is the maximum. To change, remove one first.',
 sub_h: 'Within {x}, which do you prefer? <small>(Nadri\'s own split · pick none to get both)</small>',
 q4_later: '⑨ Shows can\'t be picked yet: the places we have all need tickets bought ahead. The other {n} ({list}) are still being collected. Cafés and side streets, night views and the Han River are not survey categories, so they are under \'Fine-tune\' on the results.',
 r_tag: 'Because you picked \'{x}\'', r_tag_x: 'Because you picked \'{x}\' in Fine-tune', r_first: 'A classic for a first visit', r_repeat: 'Something new even if you have been before', r_who: 'Good for: {x}',
 r_near: 'You didn\'t pick this, but it is in the same area as the stop before', r_other: 'You didn\'t pick this, but we added one different thing', r_last: 'It is your leaving day, so no new area',
 r_fill: 'Not linked to your answers; it fills a free slot', r_pair: 'Same area, so the same day', r_pairnear: 'Close by, so the same day', r_must: 'You said you must go here',
 r_rest_slow: 'An easy plan, so we added a break', r_rest_tag: 'You picked rest and relaxation, so we added a break', r_rest_opt: 'You turned on breaks, so we added one',
 kind: {'식당': 'Restaurant', '카페': 'Café', '디저트': 'Dessert', '야식': 'Late-night food'},
 shop_photo: 'Photo of this place', dish_photo: 'Example photo of the dish', not_shop: 'not this restaurant', example: 'Example photo',
 no_photo: '📷 We don\'t have a photo that matches this menu yet. See real photos on <a target="_blank" rel="noopener" href="{u}">Naver Map</a>.',
 solo_ok: 'OK to eat alone', naver: 'Naver Map →', basis: 'Source: ', food_check: 'Check opening hours, days off and prices in a map app before you go.',
 res_h: 'My Seoul plan', more: 'Fine-tune', more_sub: '— only if you need it', all_opts: 'All options', fit_opts: 'Options for your answers <small>(all options below)</small>',
 opts: {arriveEarly: 'Start on the first morning', leaveLate: 'Stay until afternoon on the last day', rest: 'Add breaks', lessWalk: 'Skip places with long walks', crowdAvoid: 'Avoid crowds', night: 'Go out at night too', rain: 'More indoor places', x_cafe: 'Add cafés and side streets', x_night: 'Add night views', x_river: 'Add the Han River'},
 soon: ' (coming)', soon_t: 'Data not ready yet', avoid_h: 'Leave out', avoid: 'No {x}', skip_h: 'Leave out places you have been',
 later: 'Coming: real dates (closing days), where you stay, budget, food needs, strollers and wheelchairs, fixing a day for a must-see, adding Busan or Jeju.',
 show_fit: 'Show only options for my answers', show_all: 'Show all options',
 plans: [['Most of what you like', 'As many picked activities as possible'], ['Less travel', 'Each day near one area'], ['Something new', 'One different thing nearby']],
 summary: '{days} · {pace} · {who} · {visit} · {tags}', empty: 'Not enough places match yet. Try turning some options off.',
 short: 'With the {n} places we have now, we could plan only {b} of your {a} days. We are adding more.',
 slot: ['Morning', 'Afternoon', 'Evening'], dayn: 'Day {n}', arrive_day: 'Arrival day', leave_day: 'Leaving day — airport in the afternoon', lesson_h: '🧭 Today\'s Seoul how-to — ',
 day_empty: 'We left this day open (not enough places yet).', walk: '🚶 Lots of walking', go_none: '🚇 Getting there: check before you go (no checked directions yet)',
 uv: 'Check the official notice before you go: ', route_h: '🚇 Getting there', no_dir: 'We have not checked which way to turn after the exit. Use \'Find on Naver Map\' below for directions.',
 see: '👀 What you see on the way: ', arrive: '📍 When you arrive: ', old: '🕰 Some of these directions come from {y} articles. Things may have changed.', unchecked: 'Not checked yet',
 map_find: 'Find \'{q}\' on Naver Map →', bbq: '🥩 Korean BBQ options', near: '🍽 Eat nearby',
 need_h: 'What you need for this plan', need: {essentials: 'Arrival card, SIM, transit card, money', 'seoul-areas': 'Areas by what your trip is for', 'airport-to-seoul': 'By where you sleep', 'getting-around': 'Subway, bus, taxi', tag: 'Linked to what you picked'},
 fb_h: 'Did something in this plan go wrong for you?', fb_p: 'Leave it in the feedback form at the bottom of any page on the site, under \'Something else\'. We collect them to fix the next person\'s plan.',
 foot: 'Facts in the plans (times, prices, exits) come only from Nadri guide pages and official sources (VISIT SEOUL, Hangang Park and others); each line links to its source. Things we could not confirm are listed under "Check the official notice before you go". Photo credits are under each photo. Place facts were written in Korean and translated by Nadri.',
 nadri: 'Nadri: ',
 lessons: ['Subway: one card, tap when you get on and when you get off. ₩1,550 a ride.', 'Finding places: station name + exit number. Search a shop in a map app and it shows the nearest station and exit.', 'Restaurants: many take orders on a table tablet or kiosk. If it is only in Korean, point the Papago camera at it.', 'Bus: on at the front, off at the back, tap your card both times. Board again within 30 minutes and it counts as a transfer.', 'Convenience stores: top-ups for your transit card, hand warmers and late snacks are all at the corner store.', 'Tax refund: show your passport and part of the VAT comes off at the till.', 'Small rules: eating alone is normal and there is no tipping. The tricky bits are small ones, like two-portion minimums and finding a bin.'],
 official: {o_food: 'Food and dining', o_shop: 'Shopping', o_nature: 'Nature and scenery', o_rest: 'Rest and relaxation', o_heritage: 'Palaces and historic sites', o_tradition: 'Traditional culture experiences', o_museum: 'Museums and exhibitions', o_kpop: 'K-pop and Hallyu venues, drama and film locations', o_performance: 'Theatre, musicals, ballet and other shows', o_festival: 'Local festivals', o_nightlife: 'Nightlife', o_amuse: 'Amusement', o_beautycare: 'Beauty treatments', o_medical: 'Medical care and check-ups', o_sportswatch: 'Watching sports', o_sportsdo: 'Doing sports and outdoor activities'},
 official_ex: {o_tradition: 'hanbok, taekwondo, Korean cooking and more', o_nightlife: 'nightlife and casinos', o_amuse: 'amusement and theme parks', o_beautycare: 'massage, hair and nail salons', o_medical: 'dermatology, plastic surgery, hospital stays and more', o_sportswatch: 'baseball, football, basketball and more', o_sportsdo: 'skiing, swimming, golf, camping, climbing, cycling, rafting and more'},
 short_kpop: 'K-pop and Hallyu',
 subs: {food_market: 'Markets and street food', food_restaurant: 'Restaurants', beauty_shopping: 'Beauty shopping', fashion_shopping: 'Clothes shopping'},
 extra: {x_cafe: 'Cafés and side streets', x_night: 'Night views', x_river: 'Han River'},
 src: {'guide.michelin.com': 'MICHELIN Guide', 'www.lotteshopping.com': 'Lotte Department Store', 'www.ksponco.or.kr': 'Olympic Park', 'botanicpark.seoul.go.kr': 'Seoul Botanic Park', 'seoulforest.or.kr': 'Seoul Forest', 'nfm.go.kr': 'National Folk Museum', 'starfield.co.kr': 'Starfield', 'www.koreaherald.com': 'The Korea Herald', 'english.visitseoul.net': 'VISIT SEOUL', 'hangang.seoul.go.kr': 'Hangang Park', 'www.museum.go.kr': 'National Museum of Korea', 'parks.seoul.go.kr': 'Seoul parks', 'english.visitkorea.or.kr': 'Korea Tourism Organization', 'royal.khs.go.kr': 'Royal Palaces and Tombs Center', 'www.seoulmetro.co.kr': 'Seoul Metro', 'news.seoul.go.kr': 'Seoul City', 'mediahub.seoul.go.kr': 'Seoul Media Hub', 'www.korea.kr': 'Korea.kr'}
},
ja: {
 intro_note: '試作版です。日程の材料は{n}か所で試しています。',
 title: 'ソウルの日程を自分で作る', lead: '5つの質問に答えるだけで、3つの日程を見比べられます。登録はいりません。', start: 'はじめる',
 back: '← 戻る', next: '次へ',
 q_days: '何日滞在しますか?', q_who: '誰と行きますか?', q_visit: 'ソウルは何回目ですか?', q_tags: 'やってみたいことを2〜5個選んでください', q_pace: '1日にどのくらい回りたいですか?',
 days: {day: '日帰り', '2': '1泊2日', '3': '3日', '4': '4日', '5-6': '5〜6日', '7-9': '7〜9日', '10+': '10日以上'}, day_sub: '1日だけ',
 who: {solo: 'ひとり', couple: '恋人・夫婦', friends: '友だち', kids: '子ども連れの家族', seniors: '親世代と家族'},
 visit: {first: '初めて', again: '2〜3回目', many: '何度も'}, visit_sub: {first: '定番の場所と使い方を多めに', again: '行ったことがありそうな場所は少なめに', many: '街歩き・路地中心に'},
 pace: {slow: 'ゆったり', normal: 'ふつう', full: 'ぎっしり'}, pace_sub: {slow: '1日2か所', normal: '1日3か所', full: '1日4か所'},
 q4_lead: '選択肢は<a href="https://know.tour.go.kr/stat/fReportsOfForeignerDis19Re.do" target="_blank" rel="noopener">2025年 外来観光客調査</a>(文化体育観光部・韓国観光公社)【問8】の観光活動の分類です(名前はNadri訳)。選んだ数: {n}個(2〜5個)',
 q4_max: ' — 5個までです。変えるときは先にひとつ外してください。',
 sub_h: '{x}の中で気になるのは? <small>(Nadriが分けた項目 · 選ばなければ両方入れます)</small>',
 q4_later: '⑨ 公演はいまの材料が前売り券の必要な場所だけなので、まだ選べません。残りの{n}個({list})は材料を集めているところです。カフェ・路地、夜景、漢江は公式の分類にないので、結果画面の「もっと合わせる」にあります。',
 r_tag: '「{x}」を選んだので', r_tag_x: '「もっと合わせる」で「{x}」を選んだので', r_first: 'ソウルが初めてなので定番の場所', r_repeat: '2回目以降でも新しい場所', r_who: '{x}に合う場所',
 r_near: '選んでいませんが、ひとつ前の場所と同じエリアなので入れました', r_other: '選んでいませんが、違う種類もひとつ入れました', r_last: '帰る日なので新しいエリアは入れていません',
 r_fill: '答えとは直接関係ありませんが、空いた時間を埋めました', r_pair: '同じエリアなので同じ日に', r_pairnear: '近いので同じ日に', r_must: '必ず行くと選んだ場所',
 r_rest_slow: 'ゆったり日程なので休憩を入れました', r_rest_tag: '休養・休息を選んだので休憩を入れました', r_rest_opt: '「休憩を入れる」を選んだので入れました',
 kind: {'식당': '食堂', '카페': 'カフェ', '디저트': 'デザート', '야식': '夜食'},
 shop_photo: 'このお店の写真', dish_photo: '料理の例の写真', not_shop: 'このお店の写真ではありません', example: '例の写真',
 no_photo: '📷 このお店のメニューにぴったり合う写真がまだありません。実際の写真は<a target="_blank" rel="noopener" href="{u}">NAVER地図</a>で見られます。',
 solo_ok: 'ひとりご飯OK', naver: 'NAVER地図 →', basis: '出典: ', food_check: '営業時間・定休日・値段は、行く前に地図アプリで確かめてください。',
 res_h: 'わたしのソウル日程', more: 'もっと合わせる', more_sub: '— 必要な人だけ', all_opts: 'すべてのオプション', fit_opts: '答えに合わせたオプション <small>(すべては下に)</small>',
 opts: {arriveEarly: '初日の午前から動く', leaveLate: '最終日も午後まで', rest: '休憩を入れる', lessWalk: 'たくさん歩く場所を外す', crowdAvoid: '混む場所を避ける', night: '夜も出かける', rain: '屋内を少し多めに', x_cafe: 'カフェ・路地を入れる', x_night: '夜景を入れる', x_river: '漢江を入れる'},
 soon: '(準備中)', soon_t: 'データ準備中', avoid_h: '外したいもの', avoid: '{x}を外す', skip_h: '行ったことがある場所を外す',
 later: '準備中: 日付(休みの日を反映)、宿の場所、予算、食事の制限、ベビーカー・車いす、必ず行く場所の日付固定、釜山・済州を加える。',
 show_fit: '答えに合わせたオプションだけ見る', show_all: 'すべてのオプションを見る',
 plans: [['好きなこと多め', '選んだ活動をいちばん多く'], ['移動少なめ', '1日をひとつのエリアの近くで'], ['新しいことも', '近くの違う種類もひとつ']],
 summary: '{days} · {pace} · {who} · {visit} · {tags}', empty: '条件に合う場所がまだ足りません。オプションを減らしてみてください。',
 short: 'いまの材料({n}か所)では、{a}日のうち{b}日分しか組めませんでした。材料を増やしています。',
 slot: ['午前', '午後', '夜'], dayn: '{n}日目', arrive_day: '到着する日', leave_day: '帰る日 — 午後は空港へ', lesson_h: '🧭 きょうのソウルの使い方 — ',
 day_empty: 'この日は空けておきました(材料不足)。', walk: '🚶 たくさん歩きます', go_none: '🚇 行き方: 出発前に確認(確認した資料はまだありません)',
 uv: '出発前に公式案内で確かめてください: ', route_h: '🚇 行き方', no_dir: '出口からどちらに進むかはまだ確認できていません。下の「NAVER地図で道を探す」で方向を確かめてください。',
 see: '👀 途中で見えるもの: ', arrive: '📍 着いたら: ', old: '🕰 一部の案内は{y}年の記事にもとづいています。いまと違うかもしれません。', unchecked: 'まだ確認できていないこと',
 map_find: 'NAVER地図で「{q}」の道を探す →', bbq: '🥩 焼肉店の候補', near: '🍽 この近くで食べる',
 need_h: 'この日程に必要なこと', need: {essentials: '入国申告・SIM・交通カード・お金', 'seoul-areas': '旅の目的別のエリア', 'airport-to-seoul': '泊まる場所で選ぶ', 'getting-around': '地下鉄・バス・タクシー', tag: '選んだ活動に関係'},
 fb_h: 'この日程で困ったことはありましたか?', fb_p: 'サイトの各ページのいちばん下の意見フォームに「その他」で送ってください。集めて、次の人の日程を直すのに使います。',
 foot: '日程の事実(時間・料金・出口)は、Nadriのガイドページと公式案内(VISIT SEOUL・漢江公園など)で確かめたものだけを書き、行ごとに出典へのリンクがあります。確かめられなかったことは「出発前に公式案内で確かめてください」に分けて書きました。写真の出典は各写真の下にあります。場所の説明は韓国語で書き、Nadriが訳しました。',
 nadri: 'Nadri ',
 lessons: ['地下鉄: カード1枚で、乗るときと降りるときにタッチ。1回1,550ウォン。', '道さがし: 駅名+出口番号。地図アプリでお店を探すと、近い駅と出口番号が出ます。', '食堂: テーブルのタブレットやキオスクで注文する店が多いです。韓国語だけなら、Papagoのカメラをかざしてみてください。', 'バス: 前から乗って後ろから降り、カードは2回タッチ。降りてから30分以内に乗れば乗り換えになります。', 'コンビニ: 交通カードのチャージ、カイロ、夜食まで、路地のコンビニにそろっています。', '免税: パスポートを見せると、レジで付加価値税の一部がその場で引かれます。', '小さなルール: ひとりご飯はふつうで、チップはありません。迷うのは2人前からの注文やゴミ箱さがしのような小さなことです。'],
 official: {o_food: 'グルメ(食・美食)観光', o_shop: 'ショッピング', o_nature: '自然景観の鑑賞', o_rest: '休養・休息', o_heritage: '古宮・歴史遺跡めぐり', o_tradition: '伝統文化体験', o_museum: '博物館・展示館の見学', o_kpop: 'K-POP・韓流スター関連の公演会場、ドラマ・映画のロケ地めぐり', o_performance: '演劇・ミュージカル・バレエなどの公演鑑賞', o_festival: '地域の祭り', o_nightlife: 'ナイトライフ', o_amuse: '娯楽', o_beautycare: '美容観光', o_medical: '治療・健康診断', o_sportswatch: 'スポーツ観戦', o_sportsdo: 'スポーツ・レジャー参加'},
 official_ex: {o_tradition: '韓服体験、テコンドー、韓国料理づくりなど', o_nightlife: 'ナイトライフやカジノなど', o_amuse: '遊園地・テーマパークなど', o_beautycare: 'マッサージ、ヘアサロン、ネイルなど', o_medical: '皮膚科、美容外科、内科・外科の入院や手術など', o_sportswatch: '野球、サッカー、バスケットボールなど', o_sportsdo: 'スキー、水泳、ゴルフ、キャンプ、登山、自転車、ラフティングなど'},
 short_kpop: 'K-POP・韓流',
 subs: {food_market: '市場・屋台グルメ', food_restaurant: '人気店・食堂', beauty_shopping: 'コスメ・美容の買い物', fashion_shopping: '服の買い物'},
 extra: {x_cafe: 'カフェ・路地', x_night: '夜景', x_river: '漢江'},
 src: {'guide.michelin.com': 'ミシュランガイド', 'www.lotteshopping.com': 'ロッテ百貨店', 'www.ksponco.or.kr': 'オリンピック公園', 'botanicpark.seoul.go.kr': 'ソウル植物園', 'seoulforest.or.kr': 'ソウルの森', 'nfm.go.kr': '国立民俗博物館', 'starfield.co.kr': 'スターフィールド', 'www.koreaherald.com': 'コリア・ヘラルド', 'english.visitseoul.net': 'VISIT SEOUL', 'hangang.seoul.go.kr': '漢江公園', 'www.museum.go.kr': '国立中央博物館', 'parks.seoul.go.kr': 'ソウルの公園', 'english.visitkorea.or.kr': '韓国観光公社', 'royal.khs.go.kr': '宮陵遺跡本部', 'www.seoulmetro.co.kr': 'ソウル交通公社', 'news.seoul.go.kr': 'ソウル市', 'mediahub.seoul.go.kr': 'ソウル・メディアハブ', 'www.korea.kr': '政策ブリーフィング'}
},
'zh-tw': {
 intro_note: '這是試作版。行程資料目前用{n}個地點測試中。',
 title: '自己排首爾行程', lead: '回答5個問題,就能比較3種不同的行程。不用註冊。', start: '開始',
 back: '← 上一步', next: '下一步',
 q_days: '要待幾天?', q_who: '跟誰去?', q_visit: '這是第幾次去首爾?', q_tags: '選2〜5個想做的事', q_pace: '一天想跑多少地方?',
 days: {day: '一日遊', '2': '2天1夜', '3': '3天', '4': '4天', '5-6': '5〜6天', '7-9': '7〜9天', '10+': '10天以上'}, day_sub: '只有一天',
 who: {solo: '一個人', couple: '情侶・夫妻', friends: '朋友', kids: '帶小孩的家庭', seniors: '帶長輩的家庭'},
 visit: {first: '第一次', again: '第2〜3次', many: '很多次'}, visit_sub: {first: '多放經典景點和使用方法', again: '少放可能去過的地方', many: '以街區、巷弄為主'},
 pace: {slow: '悠閒', normal: '普通', full: '排滿'}, pace_sub: {slow: '一天2個地方', normal: '一天3個地方', full: '一天4個地方'},
 q4_lead: '選項是<a href="https://know.tour.go.kr/stat/fReportsOfForeignerDis19Re.do" target="_blank" rel="noopener">2025外來觀光客調查</a>(文化體育觀光部・韓國觀光公社)【問8】的觀光活動分類(名稱為Nadri翻譯)。已選: {n}個(2〜5個)',
 q4_max: ' — 最多5個。想換的話,請先取消一個。',
 sub_h: '在{x}裡,比較想要哪一種? <small>(Nadri自己分的細項 · 不選就兩種都放)</small>',
 q4_later: '⑨ 看表演目前的資料都是要先買票的地方,所以還不能選。其他{n}個({list})還在收集資料。咖啡廳・巷弄、夜景、漢江不在官方分類裡,所以放在結果畫面的「再調整」。',
 r_tag: '因為你選了「{x}」', r_tag_x: '因為你在「再調整」選了「{x}」', r_first: '第一次來首爾,放經典景點', r_repeat: '來過也會覺得新鮮的地方', r_who: '適合{x}的地方',
 r_near: '你沒選,但和前一個地點在同一區,所以放一個', r_other: '你沒選,但放一個不同種類的試試', r_last: '回國那天,不放新的區域',
 r_fill: '和你的回答沒有直接關係,用來填空檔', r_pair: '同一區,排在同一天', r_pairnear: '很近,排在同一天', r_must: '你選了一定要去的地方',
 r_rest_slow: '悠閒行程,所以放了休息時間', r_rest_tag: '你選了休養・休息,所以放了休息時間', r_rest_opt: '你選了「加入休息時間」,所以放了',
 kind: {'식당': '餐廳', '카페': '咖啡廳', '디저트': '甜點', '야식': '宵夜'},
 shop_photo: '這家店的照片', dish_photo: '料理示意照片', not_shop: '不是這家店的照片', example: '示意照片',
 no_photo: '📷 還沒找到和這家店菜色完全對得上的照片。實際照片可以在<a target="_blank" rel="noopener" href="{u}">NAVER地圖</a>看。',
 solo_ok: '可以一個人吃', naver: 'NAVER地圖 →', basis: '出處: ', food_check: '營業時間、公休、價格,出發前請用地圖App確認。',
 res_h: '我的首爾行程', more: '再調整', more_sub: '— 需要的人再看', all_opts: '全部選項', fit_opts: '依你的回答挑的選項 <small>(全部在下面)</small>',
 opts: {arriveEarly: '第一天上午就開始玩', leaveLate: '最後一天也玩到下午', rest: '加入休息時間', lessWalk: '不要走很多路的地方', crowdAvoid: '避開人多的地方', night: '晚上也出門', rain: '多一點室內', x_cafe: '加入咖啡廳・巷弄', x_night: '加入夜景', x_river: '加入漢江'},
 soon: '(準備中)', soon_t: '資料準備中', avoid_h: '想排除的', avoid: '不要{x}', skip_h: '排除去過的地方',
 later: '準備中: 日期(反映公休日)、住宿位置、預算、飲食限制、嬰兒車・輪椅、指定必去景點的日期、加上釜山・濟州。',
 show_fit: '只看依我的回答挑的選項', show_all: '看全部選項',
 plans: [['喜歡的最多', '放最多你選的活動'], ['少移動', '一天待在同一區附近'], ['也來點新的', '附近不同種類也放一個']],
 summary: '{days} · {pace} · {who} · {visit} · {tags}', empty: '符合條件的地方還不夠。請試著少開幾個選項。',
 short: '用目前的資料({n}個地點),{a}天裡只排得出{b}天。我們正在增加資料。',
 slot: ['上午', '下午', '晚上'], dayn: '第{n}天', arrive_day: '抵達那天', leave_day: '回國那天 — 下午去機場', lesson_h: '🧭 今天的首爾使用法 — ',
 day_empty: '這天先空著(資料不足)。', walk: '🚶 要走很多路', go_none: '🚇 怎麼去: 出發前確認(還沒有確認過的資料)',
 uv: '出發前請看官方公告確認: ', route_h: '🚇 怎麼去', no_dir: '出站後往哪個方向走,我們還沒確認。請用下面的「在NAVER地圖找路」確認方向。',
 see: '👀 路上會看到: ', arrive: '📍 到了之後: ', old: '🕰 部分說明根據{y}年的報導,現在可能不一樣。', unchecked: '還沒確認的事',
 map_find: '在NAVER地圖找「{q}」的路 →', bbq: '🥩 烤肉店候選', near: '🍽 在附近吃',
 need_h: '這份行程需要的', need: {essentials: '入境申報・SIM卡・交通卡・錢', 'seoul-areas': '依旅行目的選區域', 'airport-to-seoul': '看你住哪裡', 'getting-around': '地鐵・公車・計程車', tag: '和你選的活動有關'},
 fb_h: '照這份行程走,有遇到問題嗎?', fb_p: '請在網站每一頁最下面的意見表單選「其他」留言。我們會收集起來,用來修正下一個人的行程。',
 foot: '行程裡的事實(時間・費用・出口)只寫Nadri指南頁和官方資料(VISIT SEOUL・漢江公園等)確認過的,每一行都有出處連結。沒能確認的另外寫在「出發前請看官方公告確認」。照片出處在每張照片下面。地點說明原文是韓文,由Nadri翻譯。',
 nadri: 'Nadri ',
 lessons: ['地鐵: 一張卡,上車嗶、下車嗶。一趟1,550韓元。', '找路: 站名+出口號碼。在地圖App搜尋店家,就會出現最近的車站和出口號碼。', '餐廳: 很多店用桌上的平板或點餐機點餐。如果只有韓文,用Papago相機對著看看。', '公車: 前門上、後門下,卡要嗶兩次。下車後30分鐘內再搭就算轉乘。', '便利商店: 交通卡儲值、暖暖包、宵夜,巷口便利商店都有。', '退稅: 出示護照,結帳時就直接扣掉部分附加價值稅。', '小規則: 一個人吃飯很常見,沒有小費。容易搞混的是兩人份起點、找垃圾桶這種小事。'],
 official: {o_food: '美食觀光', o_shop: '購物', o_nature: '欣賞自然景觀', o_rest: '休養・休息', o_heritage: '參觀古宮・歷史遺址', o_tradition: '傳統文化體驗', o_museum: '參觀博物館・展覽館', o_kpop: '造訪K-POP・韓流明星相關表演場地及戲劇・電影拍攝地', o_performance: '觀賞戲劇・音樂劇・芭蕾等表演', o_festival: '參加地方慶典', o_nightlife: '夜生活', o_amuse: '娛樂', o_beautycare: '美容觀光', o_medical: '治療・健康檢查', o_sportswatch: '觀賞運動賽事', o_sportsdo: '參加運動・休閒活動'},
 official_ex: {o_tradition: '韓服體驗、跆拳道、做韓國料理等', o_nightlife: '夜生活及賭場等', o_amuse: '遊樂園及主題樂園等', o_beautycare: '按摩、美髮、美甲等', o_medical: '皮膚科、整形外科、內外科住院、手術等', o_sportswatch: '棒球、足球、籃球等', o_sportsdo: '滑雪、游泳、高爾夫、露營、登山、自行車、泛舟等'},
 short_kpop: 'K-POP・韓流',
 subs: {food_market: '市場・路邊小吃', food_restaurant: '人氣餐廳', beauty_shopping: '美妝購物', fashion_shopping: '買衣服'},
 extra: {x_cafe: '咖啡廳・巷弄', x_night: '夜景', x_river: '漢江'},
 src: {'guide.michelin.com': '米其林指南', 'www.lotteshopping.com': '樂天百貨', 'www.ksponco.or.kr': '奧林匹克公園', 'botanicpark.seoul.go.kr': '首爾植物園', 'seoulforest.or.kr': '首爾林', 'nfm.go.kr': '國立民俗博物館', 'starfield.co.kr': 'Starfield', 'www.koreaherald.com': '韓國先驅報', 'english.visitseoul.net': 'VISIT SEOUL', 'hangang.seoul.go.kr': '漢江公園', 'www.museum.go.kr': '國立中央博物館', 'parks.seoul.go.kr': '首爾的公園', 'english.visitkorea.or.kr': '韓國觀光公社', 'royal.khs.go.kr': '宮陵遺跡本部', 'www.seoulmetro.co.kr': '首爾交通公社', 'news.seoul.go.kr': '首爾市', 'mediahub.seoul.go.kr': '首爾媒體中心', 'www.korea.kr': '政策簡報'}
},
'zh-cn': {
 intro_note: '这是试作版。行程资料目前用{n}个地点测试中。',
 title: '自己排首尔行程', lead: '回答5个问题,就能比较3种不同的行程。不用注册。', start: '开始',
 back: '← 上一步', next: '下一步',
 q_days: '要待几天?', q_who: '跟谁去?', q_visit: '这是第几次去首尔?', q_tags: '选2〜5个想做的事', q_pace: '一天想跑多少地方?',
 days: {day: '一日游', '2': '2天1夜', '3': '3天', '4': '4天', '5-6': '5〜6天', '7-9': '7〜9天', '10+': '10天以上'}, day_sub: '只有一天',
 who: {solo: '一个人', couple: '情侣・夫妻', friends: '朋友', kids: '带小孩的家庭', seniors: '带长辈的家庭'},
 visit: {first: '第一次', again: '第2〜3次', many: '很多次'}, visit_sub: {first: '多放经典景点和使用方法', again: '少放可能去过的地方', many: '以街区、巷弄为主'},
 pace: {slow: '悠闲', normal: '普通', full: '排满'}, pace_sub: {slow: '一天2个地方', normal: '一天3个地方', full: '一天4个地方'},
 q4_lead: '选项是<a href="https://know.tour.go.kr/stat/fReportsOfForeignerDis19Re.do" target="_blank" rel="noopener">2025外来观光客调查</a>(文化体育观光部・韩国观光公社)【问8】的观光活动分类(名称为Nadri翻译)。已选: {n}个(2〜5个)',
 q4_max: ' — 最多5个。想换的话,请先取消一个。',
 sub_h: '在{x}里,比较想要哪一种? <small>(Nadri自己分的细项 · 不选就两种都放)</small>',
 q4_later: '⑨ 看表演目前的资料都是要先买票的地方,所以还不能选。其他{n}个({list})还在收集资料。咖啡厅・巷弄、夜景、汉江不在官方分类里,所以放在结果画面的「再调整」。',
 r_tag: '因为你选了「{x}」', r_tag_x: '因为你在「再调整」选了「{x}」', r_first: '第一次来首尔,放经典景点', r_repeat: '来过也会觉得新鲜的地方', r_who: '适合{x}的地方',
 r_near: '你没选,但和前一个地点在同一区,所以放一个', r_other: '你没选,但放一个不同种类的试试', r_last: '回国那天,不放新的区域',
 r_fill: '和你的回答没有直接关系,用来填空档', r_pair: '同一区,排在同一天', r_pairnear: '很近,排在同一天', r_must: '你选了一定要去的地方',
 r_rest_slow: '悠闲行程,所以放了休息时间', r_rest_tag: '你选了休养・休息,所以放了休息时间', r_rest_opt: '你选了「加入休息时间」,所以放了',
 kind: {'식당': '餐厅', '카페': '咖啡厅', '디저트': '甜点', '야식': '宵夜'},
 shop_photo: '这家店的照片', dish_photo: '料理示意照片', not_shop: '不是这家店的照片', example: '示意照片',
 no_photo: '📷 还没找到和这家店菜色完全对得上的照片。实际照片可以在<a target="_blank" rel="noopener" href="{u}">NAVER地图</a>看。',
 solo_ok: '可以一个人吃', naver: 'NAVER地图 →', basis: '出处: ', food_check: '营业时间、公休、价格,出发前请用地图App确认。',
 res_h: '我的首尔行程', more: '再调整', more_sub: '— 需要的人再看', all_opts: '全部选项', fit_opts: '依你的回答挑的选项 <small>(全部在下面)</small>',
 opts: {arriveEarly: '第一天上午就开始玩', leaveLate: '最后一天也玩到下午', rest: '加入休息时间', lessWalk: '不要走很多路的地方', crowdAvoid: '避开人多的地方', night: '晚上也出门', rain: '多一点室内', x_cafe: '加入咖啡厅・巷弄', x_night: '加入夜景', x_river: '加入汉江'},
 soon: '(准备中)', soon_t: '资料准备中', avoid_h: '想排除的', avoid: '不要{x}', skip_h: '排除去过的地方',
 later: '准备中: 日期(反映公休日)、住宿位置、预算、饮食限制、婴儿车・轮椅、指定必去景点的日期、加上釜山・济州。',
 show_fit: '只看依我的回答挑的选项', show_all: '看全部选项',
 plans: [['喜欢的最多', '放最多你选的活动'], ['少移动', '一天待在同一区附近'], ['也来点新的', '附近不同种类也放一个']],
 summary: '{days} · {pace} · {who} · {visit} · {tags}', empty: '符合条件的地方还不够。请试着少开几个选项。',
 short: '用目前的资料({n}个地点),{a}天里只排得出{b}天。我们正在增加资料。',
 slot: ['上午', '下午', '晚上'], dayn: '第{n}天', arrive_day: '抵达那天', leave_day: '回国那天 — 下午去机场', lesson_h: '🧭 今天的首尔使用法 — ',
 day_empty: '这天先空着(资料不足)。', walk: '🚶 要走很多路', go_none: '🚇 怎么去: 出发前确认(还没有确认过的资料)',
 uv: '出发前请看官方公告确认: ', route_h: '🚇 怎么去', no_dir: '出站后往哪个方向走,我们还没确认。请用下面的「在NAVER地图找路」确认方向。',
 see: '👀 路上会看到: ', arrive: '📍 到了之后: ', old: '🕰 部分说明根据{y}年的报导,现在可能不一样。', unchecked: '还没确认的事',
 map_find: '在NAVER地图找「{q}」的路 →', bbq: '🥩 烤肉店候选', near: '🍽 在附近吃',
 need_h: '这份行程需要的', need: {essentials: '入境申报・SIM卡・交通卡・钱', 'seoul-areas': '依旅行目的选区域', 'airport-to-seoul': '看你住哪里', 'getting-around': '地铁・公交・出租车', tag: '和你选的活动有关'},
 fb_h: '照这份行程走,有遇到问题吗?', fb_p: '请在网站每一页最下面的意见表单选「其他」留言。我们会收集起来,用来修正下一个人的行程。',
 foot: '行程里的事实(时间・费用・出口)只写Nadri指南页和官方资料(VISIT SEOUL・汉江公园等)确认过的,每一行都有出处链接。没能确认的另外写在「出发前请看官方公告确认」。照片出处在每张照片下面。地点说明原文是韩文,由Nadri翻译。',
 nadri: 'Nadri ',
 lessons: ['地铁: 一张卡,上车哔、下车哔。一趟1,550韩元。', '找路: 站名+出口号码。在地图App搜索店家,就会出现最近的车站和出口号码。', '餐厅: 很多店用桌上的平板或点餐机点餐。如果只有韩文,用Papago相机对着看看。', '公车: 前门上、后门下,卡要哔两次。下车后30分钟内再搭就算转乘。', '便利商店: 交通卡储值、暖暖包、宵夜,巷口便利商店都有。', '退税: 出示护照,结帐时就直接扣掉部分附加价值税。', '小规则: 一个人吃饭很常见,没有小费。容易搞混的是两人份起点、找垃圾桶这种小事。'],
 official: {o_food: '美食观光', o_shop: '购物', o_nature: '欣赏自然景观', o_rest: '休养・休息', o_heritage: '参观古宫・历史遗址', o_tradition: '传统文化体验', o_museum: '参观博物馆・展览馆', o_kpop: '造访K-POP・韩流明星相关表演场地及戏剧・电影拍摄地', o_performance: '观赏戏剧・音乐剧・芭蕾等表演', o_festival: '参加地方庆典', o_nightlife: '夜生活', o_amuse: '娱乐', o_beautycare: '美容观光', o_medical: '治疗・健康检查', o_sportswatch: '观赏运动赛事', o_sportsdo: '参加运动・休闲活动'},
 official_ex: {o_tradition: '韩服体验、跆拳道、做韩国料理等', o_nightlife: '夜生活及赌场等', o_amuse: '游乐园及主题乐园等', o_beautycare: '按摩、美发、美甲等', o_medical: '皮肤科、整形外科、内外科住院、手术等', o_sportswatch: '棒球、足球、篮球等', o_sportsdo: '滑雪、游泳、高尔夫、露营、登山、自行车、泛舟等'},
 short_kpop: 'K-POP・韩流',
 subs: {food_market: '市场・路边小吃', food_restaurant: '人气餐厅', beauty_shopping: '美妆购物', fashion_shopping: '买衣服'},
 extra: {x_cafe: '咖啡厅・巷弄', x_night: '夜景', x_river: '汉江'},
 src: {'guide.michelin.com': '米其林指南', 'www.lotteshopping.com': '乐天百货', 'www.ksponco.or.kr': '奥林匹克公园', 'botanicpark.seoul.go.kr': '首尔植物园', 'seoulforest.or.kr': '首尔林', 'nfm.go.kr': '国立民俗博物馆', 'starfield.co.kr': 'Starfield', 'www.koreaherald.com': '韩国先驱报', 'english.visitseoul.net': 'VISIT SEOUL', 'hangang.seoul.go.kr': '汉江公园', 'www.museum.go.kr': '国立中央博物馆', 'parks.seoul.go.kr': '首尔的公园', 'english.visitkorea.or.kr': '韩国观光公社', 'royal.khs.go.kr': '宫陵遗迹本部', 'www.seoulmetro.co.kr': '首尔交通公社', 'news.seoul.go.kr': '首尔市', 'mediahub.seoul.go.kr': '首尔媒体中心', 'www.korea.kr': '政策简报'}
}};
var T = U[LANG] || U.en;
function f(s, o) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ''; }); }

// ---------- question 4: official categories (2025 외래관광객조사 【문 8】, data/sim/q4-categories-source.md) ----------
var OFFICIAL = [['o_food', 'food_market', [['food_market'], ['food_restaurant']]], ['o_shop', 'fashion_shopping', [['beauty_shopping'], ['fashion_shopping']]],
 ['o_nature', 'nature_walk'], ['o_rest', 'rest'], ['o_heritage', 'palace_history'], ['o_tradition', 'experience'], ['o_museum', 'museum_exhibit'], ['o_kpop', 'kpop'],
 ['o_performance', 'performance'], ['o_festival'], ['o_nightlife'], ['o_amuse'], ['o_beautycare'], ['o_medical'], ['o_sportswatch'], ['o_sportsdo']];
var NUM = '①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯';
var EXTRA = {x_cafe: 'cafe_alley', x_night: 'night_view', x_river: 'han_river'};
var TAGNAME = {}, TAGPARENT = {}, TAGS = [];
OFFICIAL.forEach(function (o) { var k = o[0]; TAGNAME[k] = k === 'o_kpop' ? T.short_kpop : T.official[k]; TAGS.push([k, TAGNAME[k]]);
 (o[2] || []).forEach(function (x) { TAGNAME[x[0]] = T.subs[x[0]]; TAGPARENT[x[0]] = k; TAGS.push([x[0], T.subs[x[0]]]); }); });
Object.keys(EXTRA).forEach(function (k) { TAGNAME[EXTRA[k]] = T.extra[k]; TAGS.push([EXTRA[k], T.extra[k]]); });
function josa(w) { if (LANG !== 'ko') return ''; var c = String(w).charCodeAt(String(w).length - 1); if (c >= 0xAC00 && c <= 0xD7A3) return (c - 0xAC00) % 28 ? '을' : '를'; return '을(를)'; }
// explicit order: JS puts number-like keys ('2','3','4') before others in Object.keys
var ORDER = {days: ['day', '2', '3', '4', '5-6', '7-9', '10+'], who: ['solo', 'couple', 'friends', 'kids', 'seniors'], visit: ['first', 'again', 'many'], pace: ['slow', 'normal', 'full']};
function opts(k, map, sub) { return ORDER[k].map(function (x) { return [x, map[x], sub ? sub[x] : '']; }); }
var Q = [
 {k: 'days', q: T.q_days, o: opts('days', T.days).map(function (o) { if (o[0] === 'day') o[2] = T.day_sub; return o; })},
 {k: 'who', q: T.q_who, o: opts('who', T.who)},
 {k: 'visit', q: T.q_visit, o: opts('visit', T.visit, T.visit_sub)},
 {k: 'tags', q: T.q_tags, photo: true},
 {k: 'pace', q: T.q_pace, o: opts('pace', T.pace, T.pace_sub)}];
// one Seoul how-to a day (owner: "근본적인 사용법을 이해시켜야" [7eb4ec94#1188]); each line comes from the linked guide
var LESSON_PAGES = ['seoul-subway', 'shopping-streets', 'food', 'seoul-bus', 'convenience-store', 'tax-refund', 'everyday'];
var TAILOR = {kids: ['rest', 'lessWalk', 'rain'], seniors: ['lessWalk', 'rest', 'arriveEarly'], solo: ['night', 'x_cafe', 'rest'], couple: ['night', 'x_night', 'crowdAvoid'], friends: ['night', 'x_cafe', 'crowdAvoid'],
 first: ['arriveEarly', 'leaveLate'], again: ['x_cafe', 'crowdAvoid'], many: ['x_cafe', 'crowdAvoid'], full: ['night'], slow: ['rest', 'crowdAvoid'],
 o_food: ['x_cafe'], o_nature: ['x_river', 'x_night'], o_heritage: ['x_night']};
var NODATA = ['crowdAvoid'];
var S = {editing: false, step: -1, a: {days: null, who: null, visit: null, tags: [], pace: null}, opt: {avoid: [], skip: [], must: []}, plan: 0, all: false};
var OLD = {palace_history: ['o_heritage'], experience: ['o_tradition'], museum_exhibit: ['o_museum'], kpop: ['o_kpop'], nature_walk: ['o_nature'], rest: ['o_rest'], performance: ['o_performance'], food_market: ['o_food', 'food_market'], food_restaurant: ['o_food', 'food_restaurant'], beauty_shopping: ['o_shop', 'beauty_shopping'], fashion_shopping: ['o_shop', 'fashion_shopping']};
var OLDX = {cafe_alley: 'x_cafe', night_view: 'x_night', han_river: 'x_river'};
function migrate(a, opt) { if (!a || !a.tags || a.tags.some(function (t) { return t.indexOf('o_') === 0; })) return; var nt = []; a.tags.forEach(function (t) { (OLD[t] || []).forEach(function (x) { if (nt.indexOf(x) < 0) nt.push(x); }); if (OLDX[t]) opt[OLDX[t]] = true; }); var big = nt.filter(function (t) { return t.indexOf('o_') === 0; }); if (big.length > 5) { var drop = big.slice(5); nt = nt.filter(function (t) { return drop.indexOf(t) < 0 && drop.indexOf(TAGPARENT[t]) < 0; }); } a.tags = nt; }
function valid(a) { return a && T.days[a.days] && T.who[a.who] && T.visit[a.visit] && T.pace[a.pace] && Array.isArray(a.tags); }
function load() { try { var h = decodeURIComponent(location.hash.slice(1)); if (h && h.charAt(0) === '{') { var o = JSON.parse(h); if (o.a) { migrate(o.a, o.opt || {}); if (!valid(o.a)) return; S.a = o.a; S.opt = o.opt || S.opt; S.opt.avoid = S.opt.avoid || []; S.opt.skip = S.opt.skip || []; S.opt.must = S.opt.must || []; S.step = 9; } } } catch (e) {} }
function save() { try { history.replaceState(null, '', '#' + encodeURIComponent(JSON.stringify({a: S.a, opt: S.opt}))); } catch (e) {} }
function el(t, c, h) { var e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; }
function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
function photoFor(tag) { return (PHOTOS || []).find(function (p) { return p.tag === tag && !p.missing; }); }
function cred(p) { var t = esc(p.credit || ''); return p.page ? '<a href="' + esc(p.page) + '" target="_blank" rel="noopener" onclick="event.stopPropagation()">' + t + '</a>' : t; }
function page(slug) { return PRE + '/' + slug + '/'; }
function pname(slug) { return PAGEN[slug] || slug; }
function naver(q) { return 'https://map.naver.com/p/search/' + encodeURIComponent(q); }

function render() {
 var app = $('#app'); app.innerHTML = '';
 app.appendChild(el('div', 'proto', esc(f(T.intro_note, {n: MODS.length}))));
 if (S.step < 0) {
  app.appendChild(el('h2', 't1', esc(T.title)));
  app.appendChild(el('p', 'lead', esc(T.lead)));
  var b = el('button', 'btn main', esc(T.start)); b.onclick = function () { S.step = 0; render(); }; app.appendChild(b);
  return;
 }
 if (S.step < Q.length) return renderQ(app);
 renderResult(app);
}
function go(n) { S.step = n; render(); }
function renderQ(app) {
 var q = Q[S.step], tp = el('div', 'row');
 var bk = el('button', 'back', esc(T.back)); bk.onclick = function () { go(S.step - 1); }; tp.appendChild(bk);
 var d = el('div', 'dots'); Q.forEach(function (_, i) { d.appendChild(el('i', i <= S.step ? 'on' : '')); }); tp.appendChild(d);
 app.appendChild(tp); app.appendChild(el('h3', 'qh', esc(q.q)));
 if (q.photo) {
  var big = S.a.tags.filter(function (t) { return t.indexOf('o_') === 0; });
  app.appendChild(el('p', 'lead', f(T.q4_lead, {n: big.length}) + (big.length >= 5 ? esc(T.q4_max) : '')));
  var g = el('div', 'grid'), later = [];
  OFFICIAL.forEach(function (o, i) {
   var k = o[0], usable = MODS.some(function (m) { return !m.requires && (m.tags || []).indexOf(k) >= 0; });
   if (!usable) { if (k !== 'o_performance') later.push(NUM[i] + ' ' + T.official[k]); return; }
   var on = S.a.tags.indexOf(k) >= 0, p = photoFor(k), ex = T.official_ex[k];
   var c = el('button', 'ph' + (on ? ' on' : '')); c.setAttribute('aria-pressed', on ? 'true' : 'false');
   c.innerHTML = (p ? '<img src="' + esc(p.image_url) + '" alt="' + esc(T.official[k]) + '" loading="lazy">' : '<span class="nt">' + esc(TAGNAME[k]) + '</span>') + '<span class="ck">✓</span><b>' + NUM[i] + ' ' + esc(T.official[k]) + (ex ? '<small class="ex">' + esc(ex) + '</small>' : '') + '</b>' + (p ? '<span class="cr">' + esc(p.credit_line || '') + '</span>' : '');
   c.onclick = function () { var j = S.a.tags.indexOf(k); if (j >= 0) { S.a.tags.splice(j, 1); (o[2] || []).forEach(function (x) { var y = S.a.tags.indexOf(x[0]); if (y >= 0) S.a.tags.splice(y, 1); }); } else if (big.length < 5) S.a.tags.push(k); render(); };
   g.appendChild(c);
  });
  app.appendChild(g);
  OFFICIAL.forEach(function (o, i) {
   if (!o[2] || S.a.tags.indexOf(o[0]) < 0) return;
   app.appendChild(el('div', 'optl', f(T.sub_h, {x: esc(NUM[i] + ' ' + TAGNAME[o[0]])})));
   var sb = el('div', 'grid sub');
   o[2].forEach(function (x) { var p = photoFor(x[0]), on = S.a.tags.indexOf(x[0]) >= 0, b = el('button', 'ph' + (on ? ' on' : '')); b.setAttribute('aria-pressed', on ? 'true' : 'false');
    b.innerHTML = (p ? '<img src="' + esc(p.image_url) + '" alt="' + esc(T.subs[x[0]]) + '" loading="lazy">' : '') + '<span class="ck">✓</span><b>' + esc(T.subs[x[0]]) + '</b>' + (p ? '<span class="cr">' + esc(p.credit_line || '') + '</span>' : '');
    b.onclick = function () { var j = S.a.tags.indexOf(x[0]); if (j >= 0) S.a.tags.splice(j, 1); else S.a.tags.push(x[0]); render(); }; sb.appendChild(b); });
   app.appendChild(sb);
  });
  app.appendChild(el('p', 'empty', esc(f(T.q4_later, {n: later.length, list: later.join(', ')}))));
  var nx = el('button', 'btn main', esc(T.next)); nx.disabled = big.length < 2; nx.onclick = function () { if (S.editing) { S.step = 9; S.editing = false; save(); } else S.step++; render(); }; app.appendChild(nx); return;
 }
 q.o.forEach(function (o) {
  var on = S.a[q.k] === o[0], b = el('button', 'btn' + (on ? ' on' : ''), esc(o[1]) + (o[2] ? '<small>' + esc(o[2]) + '</small>' : ''));
  b.onclick = function () { S.a[q.k] = o[0]; if (S.editing) { S.step = 9; S.editing = false; } else S.step++; if (S.step >= Q.length) save(); render(); };
  app.appendChild(b);
 });
}
function reasonText(why) {
 return why.map(function (w) {
  if (w.k === 'tag') { var ex = w.v.every(function (t) { return Object.keys(EXTRA).some(function (k) { return EXTRA[k] === t; }); }); var nmz = w.v.filter(function (t) { return !(t.indexOf('o_') === 0 && w.v.some(function (u) { return u.indexOf('o_') !== 0 && TAGPARENT[u] === t; })); }).map(function (t) { return TAGNAME[t]; }); var jn = nmz.join(LANG === 'en' ? ', ' : '·'); return f(ex ? T.r_tag_x : T.r_tag, {x: jn, j: josa(jn)}); }
  if (w.k === 'who') return f(T.r_who, {x: T.who[S.a.who]});
  if (w.k === 'rest') return S.a.pace === 'slow' ? T.r_rest_slow : (S.a.tags.indexOf('o_rest') >= 0 ? T.r_rest_tag : T.r_rest_opt);
  return T['r_' + w.k] || '';
 }).filter(Boolean).slice(0, 2).join(' · ');
}
function cl(m) { return m.cluster || CLUSTERS[m.id] || CLUSTERS[m.area] || m.area; }
function srcName(u) { var sh = (String(u).match(/^https?:\/\/([^\/]+)/) || [])[1] || ''; return T.src[sh] || sh; }
function foodHTML(items, title) {
 if (!items || !items.length) return ''; var K = {'식당': '🍚', '카페': '☕', '디저트': '🍰', '야식': '🌙'};
 return '<div class="food"><b>' + esc(title) + '</b>' + items.map(function (x) {
  var u = x.src || '', q = x.map_q || x.address_ko || x.name_show || x.name_en, nmx = x.name || x.name_en;
  var ph = x.photo ? '<figure class="fp"><img src="' + esc(x.photo.url) + '" alt="' + esc(x.photo.dish || '') + '" loading="lazy"><figcaption>' + (x.photo.shop ? esc(T.shop_photo) + (x.photo.dish ? ' (' + esc(x.photo.dish) + ')' : '') : esc(T.dish_photo) + (x.photo.dish ? ' (' + esc(x.photo.dish) + ')' : '') + ' · ' + esc(T.not_shop)) + ' · ' + cred(x.photo) + '</figcaption></figure>'
   : '<div class="fnp">' + f(T.no_photo, {u: esc(naver(q))}) + '</div>';
  return '<div class="fi">' + ph + '<div class="fn">' + (K[x.kind] || '🍽') + ' <b>' + esc(nmx) + '</b>' + (x.list ? ' <span class="fl">' + esc(x.list) + '</span>' : '') + '</div>' + (x.what ? '<div>' + esc(x.what) + '</div>' : '')
   + '<div class="fm">' + [x.area, x.getting_there, x.price, x.solo_ok ? T.solo_ok : ''].filter(Boolean).map(esc).join(' · ') + '</div>'
   + '<div class="fm"><a target="_blank" rel="noopener" href="' + esc(naver(q)) + '">' + esc(T.naver) + '</a>' + (u ? ' · <a target="_blank" rel="noopener" href="' + esc(u) + '">' + esc(T.basis + srcName(u)) + '</a>' : '') + '</div></div>';
 }).join('') + '<div class="fm">' + esc(T.food_check) + '</div></div>';
}
function nm(m) { return (m.name && (m.name[LANG] || m.name.en || m.name.ko)) || m.id; }
function renderResult(app) {
 var a = S.a, tagsTxt = a.tags.map(function (t) { return TAGNAME[t]; }).join(LANG === 'en' ? ', ' : '·');
 app.appendChild(el('h2', 't1', esc(T.res_h)));
 var ch = el('div', 'chips');
 [[T.days[a.days], 0], [T.who[a.who], 1], [T.visit[a.visit], 2], [tagsTxt, 3], [T.pace[a.pace], 4]].forEach(function (x) {
  var c = el('button', 'chip', esc(x[0]) + ' ✎'); c.onclick = function () { S.editing = true; go(x[1]); }; ch.appendChild(c);
 });
 app.appendChild(ch);
 var more = el('details', 'more'); more.appendChild(el('summary', null, esc(T.more) + ' <small class="ms">' + esc(T.more_sub) + '</small>'));
 var first = []; [a.who, a.visit, a.pace].concat(a.tags).forEach(function (k) { (TAILOR[k] || []).forEach(function (o) { if (first.indexOf(o) < 0) first.push(o); }); });
 var keys = S.all ? Object.keys(T.opts) : first.slice(0, 4);
 more.appendChild(el('div', 'optl', S.all ? esc(T.all_opts) : T.fit_opts));
 var ob = el('div', 'opt');
 function reopen() { var d = $('details.more'); if (d) d.open = true; }
 keys.forEach(function (k) {
  var b = el('button', S.opt[k] ? 'on' : '', esc(T.opts[k])); b.setAttribute('aria-pressed', S.opt[k] ? 'true' : 'false'); if (NODATA.indexOf(k) >= 0) { b.disabled = true; b.title = T.soon_t; b.innerHTML += esc(T.soon); }
  b.onclick = function () { S.opt[k] = !S.opt[k]; save(); render(); reopen(); }; ob.appendChild(b);
 });
 more.appendChild(ob);
 if (S.all) {
  more.appendChild(el('div', 'optl', esc(T.avoid_h)));
  var av = el('div', 'opt'); TAGS.filter(function (t) { return MODS.some(function (m) { return (m.tags || []).indexOf(t[0]) >= 0; }); }).forEach(function (t) { var b = el('button', S.opt.avoid.indexOf(t[0]) >= 0 ? 'on' : '', esc(f(T.avoid, {x: t[1]})));
   b.onclick = function () { var i = S.opt.avoid.indexOf(t[0]); if (i >= 0) S.opt.avoid.splice(i, 1); else S.opt.avoid.push(t[0]); save(); render(); reopen(); }; av.appendChild(b); }); more.appendChild(av);
  more.appendChild(el('div', 'optl', esc(T.skip_h)));
  var sk = el('div', 'opt'); MODS.forEach(function (m) { var b = el('button', S.opt.skip.indexOf(m.id) >= 0 ? 'on' : '', esc(nm(m)));
   b.onclick = function () { var i = S.opt.skip.indexOf(m.id); if (i >= 0) S.opt.skip.splice(i, 1); else S.opt.skip.push(m.id); save(); render(); reopen(); }; sk.appendChild(b); }); more.appendChild(sk);
  more.appendChild(el('p', 'empty', esc(T.later)));
 }
 var al = el('button', 'back', esc(S.all ? T.show_fit : T.show_all)); al.onclick = function () { S.all = !S.all; render(); reopen(); }; more.appendChild(al);
 app.appendChild(more);

 var a2 = JSON.parse(JSON.stringify(a)); Object.keys(EXTRA).forEach(function (k) { if (S.opt[k]) a2.tags.push(EXTRA[k]); });
 var ps = NadriSim.plans(MODS, a2, S.opt);
 var tb = el('div', 'tabs');
 ps.forEach(function (p, i) { var t = el('button', 'tab' + (S.plan === i ? ' on' : ''), '<b>' + esc(T.plans[i][0]) + '</b><span>' + esc(T.plans[i][1]) + '</span>'); t.setAttribute('aria-pressed', S.plan === i ? 'true' : 'false'); t.onclick = function () { S.plan = i; render(); }; tb.appendChild(t); });
 app.appendChild(tb);
 var p = ps[S.plan];
 app.appendChild(el('p', 'lead', esc(f(T.summary, {pace: T.pace[a.pace], who: T.who[a.who], visit: T.visit[a.visit], tags: tagsTxt, days: T.days[a.days]}))));
 if (!p.days.length || !p.days.some(function (d) { return d.blocks.length; })) app.appendChild(el('p', 'empty', esc(T.empty)));
 else if (p.built < p.asked) app.appendChild(el('p', 'uv', esc(f(T.short, {n: MODS.length, a: p.asked, b: p.built}))));
 p.days.forEach(function (d, di) {
  var box = el('div', 'day'), last = di === p.days.length - 1 && p.days.length > 1;
  box.appendChild(el('div', 'dayh', '<b>' + esc(f(T.dayn, {n: d.day})) + '</b><span class="when">' + esc(di === 0 && p.days.length > 1 && !S.opt.arriveEarly ? T.arrive_day : (last && !S.opt.leaveLate ? T.leave_day : '')) + '</span>'));
  var li = di % LESSON_PAGES.length; box.appendChild(el('p', 'lesson', esc(T.lesson_h + T.lessons[li]) + ' <a target="_blank" rel="noopener" href="' + page(LESSON_PAGES[li]) + '">' + esc(pname(LESSON_PAGES[li])) + ' →</a>'));
  if (!d.blocks.length) box.appendChild(el('p', 'empty', esc(T.day_empty)));
  var shown = {};
  d.blocks.forEach(function (b) {
   var m = b.m, det = el('details', 'blk');
   det.appendChild(el('summary', null, (m.photo ? '<figure class="pp' + (m.photo.tall ? ' tall' : '') + '"><img src="' + esc(m.photo.url) + '" alt="' + esc(m.photo.caption || nm(m)) + '" loading="lazy"><figcaption>' + (m.photo.caption ? esc(m.photo.caption) + ' · ' : '') + (m.photo.example ? esc(T.example) + ' · ' : '') + cred(m.photo) + '</figcaption></figure>' : '')
    + '<div class="when">' + esc(T.slot[Math.floor(b.order)] || '') + ' · ' + esc(m.area_display || '') + '</div><div class="nm">' + esc(nm(m)) + '</div><div class="why">' + esc(reasonText(b.why)) + '</div>'
    + (m.walk === 3 ? '<div class="walk">' + esc(T.walk) + (m.walk_note ? ' — ' + esc(m.walk_note) : '') + '</div>' : '') + (m.badge ? '<div><span class="badge">' + esc(m.badge) + '</span></div>' : '') + (m.conflict_ko ? '<div class="warn">⚠️ ' + esc(m.conflict_ko) + '</div>' : '')
    + (m.getting_there ? '<div class="go">🚇 ' + esc(m.getting_there) + '</div>' : (m.rest ? '' : '<div class="go">' + esc(T.go_none) + '</div>'))));
   var body = el('div', 'body'), h = '';
   if (m.story_ko) h += '<p>' + esc(m.story_ko) + '</p>';
   if ((m.facts || []).length) h += '<ul>' + m.facts.map(function (x) { var sl = x.pg ? ' <a class="src" target="_blank" rel="noopener" href="' + page(x.pg) + '">' + esc(T.basis + T.nadri + pname(x.pg)) + '</a>' : (x.url ? ' <a class="src" target="_blank" rel="noopener" href="' + esc(x.url) + '">' + esc(T.basis + srcName(x.url)) + '</a>' : ''); return '<li>' + esc(x.t) + sl + '</li>'; }).join('') + '</ul>';
   var uv = m.unverified_display || []; if (uv.length) h += '<div class="uv">' + esc(T.uv + uv.join(LANG === 'en' ? '; ' : ', ')) + '</div>';
   if (m.route) { var r = m.route;
    var ol = function (arr) { return '<ol>' + arr.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ol>'; };
    var st = r.steps_ko || [], plain = st.filter(function (x) { return typeof x === 'string'; }), groups = st.filter(function (x) { return x && typeof x === 'object'; });
    var srcs = [], seen = {}; (r.sources || []).forEach(function (x) { var href = x.pg ? page(x.pg) : x.url, nmx = x.pg ? T.nadri + pname(x.pg) : srcName(x.url); if (!nmx || !href) return; var key = href.split('#')[0]; if (seen[key]) return; seen[key] = 1; var cnt = srcs.filter(function (y) { return y.n === nmx; }).length; srcs.push({n: nmx, h: '<a target="_blank" rel="noopener" href="' + esc(href) + '">' + esc(nmx) + (cnt ? ' ' + '①②③④⑤⑥⑦⑧⑨'[cnt] : '') + '</a>'}); });
    h += '<div class="route"><b>' + esc(T.route_h) + '</b>' + (r.warn_ko ? '<div class="warn">⚠️ ' + esc(r.warn_ko) + '</div>' : '') + (r.exit ? '<div class="rx">' + esc(r.exit) + '</div>' : '')
     + (plain.length ? ol(plain) : '') + (r.no_direction ? '<div class="nd">' + esc(T.no_dir) + '</div>' : '')
     + groups.map(function (g) { return '<div class="rg"><b>' + esc(g.title || '') + '</b>' + ol(g.steps || []) + '</div>'; }).join('')
     + ((r.landmark_ko || []).length ? '<div>' + esc(T.see + r.landmark_ko.join(' · ')) + '</div>' : '') + (r.arrive_ko ? '<div>' + esc(T.arrive + r.arrive_ko) + '</div>' : '')
     + ((r.old_years || []).length ? '<div class="uv">' + esc(f(T.old, {y: r.old_years.join('·')})) + '</div>' : '')
     + ((r.unverified_ko || []).length ? '<div class="uv"><b>' + esc(T.unchecked) + '</b><ul>' + r.unverified_ko.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul></div>' : '')
     + (srcs.length ? '<div class="src">' + esc(T.basis) + srcs.map(function (x) { return x.h; }).join(' · ') + '</div>' : '') + '</div>'; }
   if (m.map_q) h += '<div class="links"><a target="_blank" rel="noopener" href="' + esc(naver(m.map_q)) + '">' + esc(f(T.map_find, {q: m.map_q})) + '</a></div>';
   if (m.caution_ko) h += '<p>⚠️ ' + esc(m.caution_ko) + '</p>';
   if ((m.links || []).length) h += '<div class="links">' + m.links.map(function (l) { var k = l.replace(/^\//, '').replace(/\/$/, ''); return '<a target="_blank" rel="noopener" href="' + page(k) + '">' + esc(pname(k)) + ' →</a>'; }).join('') + '</div>';
   var fc = cl(m), pick = function (list, n) { var r = (list || []).filter(function (x) { return !shown[x.name_en]; }).slice(0, n); r.forEach(function (x) { shown[x.name_en] = 1; }); return r; };
   if (m.id === 'korean-bbq-evening') h += foodHTML(pick(FOOD.any, 3), T.bbq);
   else if (!m.rest && FOOD[fc]) h += foodHTML(pick(FOOD[fc].filter(function (x) { return (x.near_ids || []).indexOf(m.id) >= 0; }), 3), T.near);
   body.innerHTML = h; det.appendChild(body); box.appendChild(det);
  });
  app.appendChild(box);
 });
 var C = [['essentials', a.visit === 'first' ? 0 : 3], ['seoul-areas', 1], ['airport-to-seoul', a.visit === 'first' ? 2 : 4], ['getting-around', 5]];
 var tagPage = {o_heritage: 'palaces', o_food: 'food', o_shop: 'shopping-streets', o_kpop: 'concert-trip', beauty_shopping: 'olive-young', fashion_shopping: 'shopping-streets', food_market: 'food', food_restaurant: 'food'};
 a.tags.forEach(function (t, i) { if (tagPage[t] && !C.some(function (c) { return c[0] === tagPage[t]; })) C.push([tagPage[t], 0.5 + i * 0.1, 1]); });
 C.sort(function (x, y) { return x[1] - y[1]; });
 var cn = el('div', 'card conn'); cn.appendChild(el('h3', null, esc(T.need_h)));
 C.forEach(function (c) { var x = el('a', null, '<b>' + esc(pname(c[0])) + ' →</b><small>' + esc(c[2] ? T.need.tag : T.need[c[0]]) + '</small>'); x.href = page(c[0]); x.target = '_blank'; x.rel = 'noopener'; cn.appendChild(x); });
 app.appendChild(cn);
 app.appendChild(el('div', 'card', '<b>' + esc(T.fb_h) + '</b><p class="empty">' + esc(T.fb_p) + '</p>'));
 app.appendChild(el('p', 'foot', esc(T.foot)));
}
load(); render();
window.addEventListener('hashchange', function () { load(); render(); });
})();
