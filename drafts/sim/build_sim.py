"""Assemble the simulator prototype into one HTML file (drafts/sim/index.html) for preview. Not part of the site build."""
import json, pathlib, re
D = pathlib.Path(__file__).resolve().parent
R = D.parent.parent
t = (D / 'template.html').read_text(encoding='utf-8')
eng = (D / 'sim-engine.js').read_text(encoding='utf-8')
mods = json.loads((R / 'data/sim/modules-draft.json').read_text(encoding='utf-8'))
# merge: patch for existing modules (getting there, more facts) and new modules, when they exist
pf = R / 'data/sim/modules-patch-1.json'
if pf.exists():
    patch = json.loads(pf.read_text(encoding='utf-8'))
    for m in mods:
        pt = patch.get(m['id'])
        if not pt: continue
        if pt.get('getting_there'): m['getting_there'] = pt['getting_there']
        if pt.get('area_display'): m['area_display'] = pt['area_display']
        m['facts'] = (m.get('facts') or []) + (pt.get('facts_add') or [])
        res = set(pt.get('resolved_unverified') or [])
        if 'still_unverified' in pt: m['unverified_display'] = pt['still_unverified']
        elif res: m['unverified_display'] = [u for u in (m.get('unverified_display') or []) if u not in res]
nf = R / 'data/sim/modules-new-1.json'
if nf.exists():
    new = json.loads(nf.read_text(encoding='utf-8'))
    have = {m['id'] for m in mods}
    for m in new:
        if m['id'] in have: continue
        m.setdefault('unverified_display', m.get('unverified') or [])
        mods.append(m)
pp = R / 'data/sim/q4-photos-draft.json'
# ---- display clean-up and checked badges (2nd independent review, 2026-11-29) ----
NOTE = re.compile(r'출처|확인 못|열리지|대조|검색|가리지|비짓서울|공식 사이트|페이지|표기|walk|예상|미정|명시|공식 안내|공지 전|여러 코스')
def clean(s):
    s = re.sub(r'\s*\(([^()]*)\)', lambda g: '' if NOTE.search(g.group(1)) else g.group(0), s)
    s = re.sub(r'\s*—\s*[^—]*$', lambda g: '' if NOTE.search(g.group(0)) else g.group(0), s)
    return s.strip()
UV_FIX = {'비짓서울 분수 페이지는 가동 기간을 4~10월로 적어 공식 사이트(3/15~10월)와 다름': '분수 가동 시작 날짜(안내마다 3월 중순·4월로 다름)'}
CONFLICT_TEXT = {'gyeongbokgung-morning': '수문군 공개 훈련 시각은 안내마다 달라요(9:35 / 9:30). 가기 전에 확인하세요.',
                 'gwangjang-market-food': '먹거리 골목은 연중 영업이라고 안내돼 있지만, 가게마다 쉬는 날은 다를 수 있어요.'}
FACT_FIX = {('gyeongbokgung-morning', '9:35 수문군 공개 훈련'): '수문군 공개 훈련(9:35 또는 9:30 — 안내마다 달라요)',
            ('supsok-hanbang-land', '식혜·달걀·떡·고구마를 숯가마에 구워 먹을 수 있음'): '숯가마에 구운 달걀·떡·고구마와 식혜를 먹을 수 있음',
            ('banpo-rainbow-fountain', '한강 탁도 15NTU 이상'): '한강 물이 많이 탁하면'}
FACT_SUFFIX = {'leeum-museum-of-art': ' (2025년 기준 안내)'}
# closed days / booking / season, written from each module's own checked facts
BADGE = {'namsangol-hanok-village': '월요일 쉼', 'leeum-museum-of-art': '월요일 쉼 · 예약 필요', 'war-memorial-of-korea': '월요일 쉼',
         'evening-palace': '월요일 쉼', 'gyeongbokgung-morning': '화요일 쉼', 'jongmyo-shrine': '화요일 쉼 · 평일은 해설 시간에 입장',
         'namdaemun-market': '일요일 쉼', 'national-museum-of-korea': '가끔 월요일 쉼', 'changdeokgung-secret-garden': '월요일 쉼 · 후원 예약 필요',
         'banpo-rainbow-fountain': '분수는 4~10월', 'ttukseom-hangang-park': '음악분수는 11~3월·월요일 쉼'}
MONTHS = {'banpo-rainbow-fountain': [4, 5, 6, 7, 8, 9, 10]}   # official: 3/15~10월 (March counted out to be safe)
PLACE = {'hangang-ramyeon': 'yeouido-park', 'yeouido-hangang-park': 'yeouido-park', 'hanbok-palace': 'gyeongbokgung', 'gyeongbokgung-morning': 'gyeongbokgung'}
for m in mods:
    m['facts'] = [f for f in (m.get('facts') or []) if not f.get('text_ko', '').startswith('(기존 사실 출처 보강)')]
    for f in m['facts']:
        for (mid, old), new in FACT_FIX.items():
            if m['id'] == mid and old in f['text_ko']: f['text_ko'] = f['text_ko'].replace(old, new)
        if m['id'] in FACT_SUFFIX and not f['text_ko'].endswith(FACT_SUFFIX[m['id']]) and f.get('source_url'): f['text_ko'] += FACT_SUFFIX[m['id']]
    uv = [UV_FIX.get(u, u) for u in (m.get('unverified_display') or [])]
    uv = [clean(u) for u in uv if not u.startswith('출처끼리')]
    m['unverified_display'] = [u for i, u in enumerate(uv) if u and u not in uv[:i]]
    if m['id'] in CONFLICT_TEXT: m['conflict_ko'] = CONFLICT_TEXT[m['id']]
    if m.get('getting_there'): m['getting_there'] = clean(m['getting_there'])
    if m['id'] in BADGE: m['badge'] = BADGE[m['id']]
    if m['id'] in MONTHS: m['months'] = MONTHS[m['id']]
    if m['id'] in PLACE: m['place'] = PLACE[m['id']]
# ---- 질문 4 공식 분류 (owner (나) "1. 나, 2. 어르신한테도 아무한테도 빼지말고 …" [7eb4ec94#6197]) ----
# 보기 = 2025 외래관광객조사 【문 8】 관광 활동 ①~⑯ 원문 이름(data/sim/q4-categories-source.md 2-1절).
# 장소마다 어느 공식 항목에 넣는지는 Claude 판단(같은 파일 3절 대응표를 이어서) — 원문이 아님.
OFFICIAL_OF = {'food_market': 'o_food', 'food_restaurant': 'o_food', 'beauty_shopping': 'o_shop', 'fashion_shopping': 'o_shop',
               'nature_walk': 'o_nature', 'rest': 'o_rest', 'palace_history': 'o_heritage', 'museum_exhibit': 'o_museum',
               'kpop': 'o_kpop', 'performance': 'o_performance'}
# '한복·체험'(experience)은 우리 낱말이라 장소별로 나눔: 공식 ⑥ 예시 "(한복체험, 태권도, 한국음식 만들기 등)"에 맞는 곳만 ⑥
OFFICIAL_SET = {'hanbok-palace': ['o_tradition'], 'namsangol-hanok-village': ['o_tradition'],
                'bongeunsa-temple': ['o_heritage'],          # 천 년 넘은 절·문화재 → ⑤ 역사 유적지
                'cu-ramyun-library-hongdae': ['o_food'],     # 편의점 라면 먹기 → ① 식도락
                'starfield-library-coex': [],                # 무료 도서관: 맞는 공식 항목 없음(독립 검토 — 쇼핑은 근거 약함)
                'supsok-hanbang-land': []}                   # 찜질방 → ④ 휴양/휴식(rest 태그로 이미 들어감)
for m in mods:
    tags = list(m.get('tags') or [])
    add = [OFFICIAL_OF[t] for t in tags if t in OFFICIAL_OF] + OFFICIAL_SET.get(m['id'], ['o_tradition'] if 'experience' in tags else [])
    tags = [t for t in tags if t != 'experience']
    for o in add:
        if o not in tags: tags.append(o)
    m['tags'] = tags
# ---- 오래 걷는 곳: 누구에게도 빼지 않고 표시만 [7eb4ec94#6197] ----
WALK_NOTE = {'changdeokgung-secret-garden': '해설사와 70~90분 걸어요'}   # palaces.md (예전 fit 이유 문장)
for m in mods:
    for w in ('kids', 'seniors'):
        f = (m.get('fit') or {}).get(w)
        if f and f.get('value') is False and '걷기' in (f.get('reason') or ''):
            f['value'] = None; f['reason'] = '오래 걷는 곳: 빼지 않고 표시만 [7eb4ec94#6197] (이전 이유: ' + f['reason'] + ')'
    if m.get('walk_note'): m['walk_basis'] = m.pop('walk_note')   # 수집 때 판단 메모: 화면에 쓰지 않음
    if m['id'] in WALK_NOTE: m['walk_note'] = WALK_NOTE[m['id']]
# ---- 가는 법 단계 (원두 "그다음 가는법 채우기 하자" [7eb4ec94#6261]): data/sim/route-*-2026-11-29.json ----
for rf in sorted(R.glob('data/sim/route-*-2026-11-29.json')):
    rt = json.loads(rf.read_text(encoding='utf-8'))
    for m in mods:
        r = rt.get(m['id'])
        if r and any('seoultower.co.kr' in (x.get('url') or '') for x in r.get('sources') or []): r = None  # 'AI 데이터 활용 금지' 표시 사이트 — 원두 결정 전 보류
        if r and (r.get('steps_ko') or r.get('arrive_ko')): m['route'] = {k: r.get(k) for k in ('exit', 'steps_ko', 'landmark_ko', 'arrive_ko', 'sources', 'unverified_ko', 'no_direction', 'warn_ko')}
        if m.get('route'):  # 2021년 이전 기사에서 온 안내는 연도 표시 (원두 "1 가" [7eb4ec94#6365])
            yrs = sorted({int(y) for x in (m['route'].get('sources') or []) for y in re.findall(r'(20[01]\d|2020)[.\-년]', x.get('note') or '') if int(y) < 2021})
            if yrs: m['route']['old_years'] = yrs
MAPQ = {'gyeongbokgung-morning': '경복궁', 'myeongdong-beauty': '명동', 'myeongdong-night-food-stalls': '명동', 'seongsu-yeonmujang-popups': '성수동 연무장길',
        'dongdaemun-night-fashion': '두타몰', 'evening-palace': '덕수궁', 'hanbok-palace': '경복궁', 'insadong-ikseon-lunch': '인사동', 'euljiro-hipjiro-evening': '을지로 노가리골목',
        'hangang-ramyeon': '여의도한강공원', 'namsan-park-walk': '남산공원', 'seoul-forest-walk': '서울숲', 'naksan-city-wall-night': '낙산공원', 'tongin-market-dosirak': '통인시장',
        'cheonggyecheon-walk': '청계천', 'gwanghwamun-square-night': '광화문광장', 'banpo-rainbow-fountain': '반포한강공원', 'mangwon-hangang-park': '망원한강공원',
        'seokchon-lake-walk': '석촌호수', 'cu-ramyun-library-hongdae': 'CU 홍대상상점', 'gwangjang-market-food': '광장시장', 'korean-bbq-evening': '', 'kpop-hangang-walking-tour': '국립중앙박물관 거울못',
        'midday-hotel-break': '', 'slow-last-morning': ''}
for m in mods:
    m['map_q'] = MAPQ.get(m['id'], re.split(r'[:(]', m['name'].get('ko') or '')[0].strip())
for m in mods:
    if 'rest' in (m.get('tags') or []): m['rest'] = True
    if m['id'] == 'slow-last-morning': m['only_last'] = True
    if m.get('walk') is None: m['walk'] = 1
photos = json.loads(pp.read_text(encoding='utf-8')) if pp.exists() else []
if isinstance(photos, dict): photos = photos.get('photos', [])
# v3: 공식 분류 칸·세부 칸 사진 (data/sim/q4-photos-v3.json) — 고르는 항목은 모두 사진 [7eb4ec94#6261]
pv3 = R / 'data/sim/q4-photos-v3.json'
if pv3.exists():
    byt = {p['tag']: p for p in photos}
    for e in json.loads(pv3.read_text(encoding='utf-8'))['photos']:
        if e.get('same_as'):
            base = dict(byt[e['same_as']]); base['tag'] = e['tag']; base['src_tag'] = e['same_as']; e = base
        byt[e['tag']] = e
    photos = list(byt.values())
cl = json.loads((D / 'clusters.json').read_text(encoding='utf-8')) if (D / 'clusters.json').exists() else {}
# photos for the preview: our own files (static/photo) or the downloaded Commons thumbnails, resized to webp in drafts/sim/pub/photos
import shutil
from PIL import Image
PUB = D / 'pub'; (PUB / 'photos').mkdir(parents=True, exist_ok=True)
DL = pathlib.Path('/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/sim/photos')
WEAK = {'kpop', 'han_river'}  # looked at 2026-11-29: faded floor sign / bare winter ground -> text card instead (ops/improvements.md)
for ph in photos:
    st = ph.get('src_tag', ph['tag'])
    src = R / ph['local_file'] if ph.get('local_file') else (R / 'data/sim/photos' / (st + '.jpg') if (R / 'data/sim/photos' / (st + '.jpg')).exists() else DL / (st + '.jpg'))
    if st in WEAK or not src.exists():
        ph['missing'] = True; continue
    im = Image.open(src).convert('RGB'); im.thumbnail((640, 640))
    im.save(PUB / 'photos' / (ph['tag'] + '.webp'), 'WEBP', quality=78)
    ph['image_url'] = 'photos/' + ph['tag'] + '.webp'
def js(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
import re
pagen = {}
for f in (R / 'content/ko').glob('*.md'):
    m = re.search(r'^title:\s*(.+)$', f.read_text(encoding='utf-8'), re.M)
    if m: pagen[f.stem] = m.group(1).strip().strip('"').split(':')[0].strip()
# 근처에서 먹기 (원두 "그렇게 진행해" [7eb4ec94#6410]): data/sim/food-*-2026-11-30.json {cluster: [항목]}
food = {}
for ff in sorted(R.glob('data/sim/food-[A-Z]-2026-11-30.json')):
    for c, items in json.loads(ff.read_text(encoding='utf-8')).items():
        if isinstance(items, list): food.setdefault(c, []).extend(items)
# 이름: 미쉐린 한국어 페이지로 확인한 한글 이름만 한글로, 나머지는 공식 영문 이름(소리 옮김은 불확실 [7eb4ec94#2954])
# 서울식물원 안 시설(정한 출처 목록 밖)은 원두 결정 전 보류
for c in list(food):
    keep = []
    for f in food[c]:
        urls = [x.get('url') or '' for x in f.get('sources') or []]
        if 'botanicpark.seoul.go.kr' in ' '.join(urls) and not any('michelin' in u or 'visitseoul' in u for u in urls): continue
        quotes = ' '.join(x.get('quote') or '' for x in f.get('sources') or [])
        f['name_show'] = f['name_ko'] if f.get('name_ko') and f['name_ko'].split(' ')[0] in quotes else (f.get('name_en') or f.get('name_ko'))  # 인용에 한글 이름이 있을 때만 한글 (독립 검토 4)
        keep.append(f)
    food[c] = keep
# 음식 예시 사진 (원두 [7eb4ec94#6448], 원칙 '예시' 사진 [7eb4ec94#1771]): data/sim/food-photos-2026-11-30.json
fpj = R / 'data/sim/food-photos-2026-11-30.json'
if fpj.exists():
    fp = json.loads(fpj.read_text(encoding='utf-8'))
    (PUB / 'photos' / 'food').mkdir(parents=True, exist_ok=True)
    done = {}
    used = set()
    for c in food:
        for f in food[c]:
            d = (fp.get('by_item') or {}).get(f.get('name_en'))
            if d: used.add(d)
    for old in (PUB / 'photos' / 'food').glob('*.webp'):
        if old.stem not in used: old.unlink()
    for dish, info in (fp.get('by_dish') or {}).items():
        if dish not in used: continue
        src = R / info['file'] if not str(info['file']).startswith('/') else pathlib.Path(info['file'])
        if not src.exists(): continue
        im = Image.open(src).convert('RGB'); im.thumbnail((960, 960)); im.save(PUB / 'photos' / 'food' / (dish + '.webp'), 'WEBP', quality=78)
        done[dish] = {'url': 'photos/food/' + dish + '.webp', 'credit': info.get('credit_line'), 'dish_ko': info.get('dish_ko'), 'shop': bool(info.get('shop_photo')), 'page': info.get('commons_page_url') or info.get('source_url')}
    for c in food:
        for f in food[c]:
            d = (fp.get('by_item') or {}).get(f.get('name_en'))
            if d in done: f['photo'] = done[d]
# 장소 카드 사진 (원두 "장소 카드에도 필요해." [7eb4ec94#6454]): data/sim/place-photos-2026-11-30.json
ppj = R / 'data/sim/place-photos-2026-11-30.json'
if ppj.exists():
    (PUB / 'photos' / 'place').mkdir(parents=True, exist_ok=True)
    pp3 = json.loads(ppj.read_text(encoding='utf-8'))
    for m in mods:
        info = pp3.get(m['id'])
        if not info or not info.get('file'): continue
        if info.get('hide'):  # 맞는 사진 없음 → 사진 없이 (원두 '(다)로 두고' 2026-11-30)
            (PUB / 'photos' / 'place' / (m['id'] + '.webp')).unlink(missing_ok=True); continue
        src = R / info['file']
        if not src.exists(): continue
        im = Image.open(src).convert('RGB'); im.thumbnail((720, 720)); im.save(PUB / 'photos' / 'place' / (m['id'] + '.webp'), 'WEBP', quality=78)
        tall = im.height > im.width
        m['photo'] = {'url': 'photos/place/' + m['id'] + '.webp', 'credit': info.get('credit_line'), 'example': bool(info.get('example')), 'caption': info.get('caption_ko'), 'page': info.get('commons_page_url') or info.get('source_url'), 'tall': tall}
out = t.replace('/*PAGEN*/', js(pagen)).replace('/*FOOD*/', js(food)).replace('/*ENGINE*/', eng).replace('/*MODULES*/', js(mods)).replace('/*PHOTOS*/', js(photos)).replace('/*CLUSTERS*/', js(cl))
cl_all = dict(cl); cl_all.update({m['id']: m['cluster'] for m in mods if m.get('cluster')})
(D / 'clusters-merged.json').write_text(json.dumps(cl_all, ensure_ascii=False, indent=0), encoding='utf-8')
(D / 'modules-merged.json').write_text(json.dumps(mods, ensure_ascii=False, indent=1), encoding='utf-8')
(D / 'food-merged.json').write_text(json.dumps(food, ensure_ascii=False, indent=1), encoding='utf-8')
(D / 'photos-merged.json').write_text(json.dumps(photos, ensure_ascii=False, indent=1), encoding='utf-8')
(D / 'index.html').write_text(out, encoding='utf-8')
(PUB / 'index.html').write_text(out, encoding='utf-8')
print('ok', len(mods), 'modules', len(photos), 'photos', len(out), 'bytes')
