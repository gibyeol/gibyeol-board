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
MAPQ = {'gyeongbokgung-morning': '경복궁', 'myeongdong-beauty': '명동', 'myeongdong-night-food-stalls': '명동', 'seongsu-yeonmujang-popups': '성수동 연무장길',
        'dongdaemun-night-fashion': '두타몰', 'evening-palace': '덕수궁', 'hanbok-palace': '경복궁', 'insadong-ikseon-lunch': '인사동', 'euljiro-hipjiro-evening': '을지로 노가리골목',
        'hangang-ramyeon': '여의도한강공원', 'namsan-park-walk': '남산공원', 'seoul-forest-walk': '서울숲', 'naksan-city-wall-night': '낙산공원', 'tongin-market-dosirak': '통인시장',
        'cheonggyecheon-walk': '청계천', 'gwanghwamun-square-night': '광화문광장', 'banpo-rainbow-fountain': '반포한강공원', 'mangwon-hangang-park': '망원한강공원',
        'seokchon-lake-walk': '석촌호수', 'cu-ramyun-library-hongdae': 'CU 홍대상상점', 'gwangjang-market-food': '광장시장', 'korean-bbq-evening': '', 'kpop-hangang-walking-tour': '',
        'midday-hotel-break': '', 'slow-last-morning': ''}
for m in mods:
    m['map_q'] = MAPQ.get(m['id'], re.split(r'[:(]', m['name'].get('ko') or '')[0].strip())
for m in mods:
    if 'rest' in (m.get('tags') or []): m['rest'] = True
    if m['id'] == 'slow-last-morning': m['only_last'] = True
    if m.get('walk') is None: m['walk'] = 1
photos = json.loads(pp.read_text(encoding='utf-8')) if pp.exists() else []
if isinstance(photos, dict): photos = photos.get('photos', [])
cl = json.loads((D / 'clusters.json').read_text(encoding='utf-8')) if (D / 'clusters.json').exists() else {}
# photos for the preview: our own files (static/photo) or the downloaded Commons thumbnails, resized to webp in drafts/sim/pub/photos
import shutil
from PIL import Image
PUB = D / 'pub'; (PUB / 'photos').mkdir(parents=True, exist_ok=True)
DL = pathlib.Path('/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/sim/photos')
WEAK = {'kpop', 'han_river'}  # looked at 2026-11-29: faded floor sign / bare winter ground -> text card instead (ops/improvements.md)
for ph in photos:
    src = R / ph['local_file'] if ph.get('local_file') else DL / (ph['tag'] + '.jpg')
    if ph['tag'] in WEAK or not src.exists():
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
out = t.replace('/*PAGEN*/', js(pagen)).replace('/*ENGINE*/', eng).replace('/*MODULES*/', js(mods)).replace('/*PHOTOS*/', js(photos)).replace('/*CLUSTERS*/', js(cl))
cl_all = dict(cl); cl_all.update({m['id']: m['cluster'] for m in mods if m.get('cluster')})
(D / 'clusters-merged.json').write_text(json.dumps(cl_all, ensure_ascii=False, indent=0), encoding='utf-8')
(D / 'modules-merged.json').write_text(json.dumps(mods, ensure_ascii=False, indent=1), encoding='utf-8')
(D / 'index.html').write_text(out, encoding='utf-8')
(PUB / 'index.html').write_text(out, encoding='utf-8')
print('ok', len(mods), 'modules', len(photos), 'photos', len(out), 'bytes')
