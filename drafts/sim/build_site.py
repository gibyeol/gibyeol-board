"""Site version of the trip planner (/plan/ in 4 languages): writes static/plan/.
Run after drafts/sim/build_sim.py (which writes modules-merged.json, food-merged.json, photos-merged.json and pub/photos).
Translations: drafts/sim/i18n/<lang>.json {key: text}, keys from extract_i18n.py (sha1 of the Korean sentence).
A sentence without a translation stays in Korean and is listed; the script fails if any is missing (use --allow-missing to preview)."""
import json, pathlib, hashlib, re, shutil, sys
D = pathlib.Path(__file__).resolve().parent
R = D.parent.parent
OUT = R / 'static' / 'plan'
LANGS = ['ko', 'en', 'ja', 'zh-tw']
mods = json.loads((D / 'modules-merged.json').read_text(encoding='utf-8'))
food = json.loads((D / 'food-merged.json').read_text(encoding='utf-8'))
photos = json.loads((D / 'photos-merged.json').read_text(encoding='utf-8'))
clusters = json.loads((D / 'clusters-merged.json').read_text(encoding='utf-8'))
H = re.compile(r'[가-힣]')
def key(s): return hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
DROP = {'first_timer_basis', 'repeat_ok_basis', 'pair_note', 'tag_note', 'slot_note', 'name_note', 'walk_basis', 'unverified',
        'getting_there_source', 'story_source', 'facts', 'route', 'photo', 'fit'}
def slug_of(u):
    m = re.search(r'content/[\w-]+/([\w-]+)\.md', u or '')
    return m.group(1) if m else None
def build(lang, tr, missing):
    def t(s):
        if not isinstance(s, str) or lang == 'ko' or not H.search(s): return s
        k = key(s)
        if k in tr: return tr[k]
        missing.add(k); return s
    out = []
    for m in mods:
        x = {k: v for k, v in m.items() if k not in DROP}
        x['fit'] = {w: {'value': (f or {}).get('value')} for w, f in (m.get('fit') or {}).items()}
        for k in ('area_display', 'story_ko', 'conflict_ko', 'getting_there', 'caution_ko', 'badge', 'walk_note'):
            if m.get(k): x[k] = t(m[k])
        x['unverified_display'] = [t(u) for u in m.get('unverified_display') or []]
        x['facts'] = [{'t': t(f['text_ko']), 'pg': slug_of(f.get('source_page')), 'url': f.get('source_url')} for f in m.get('facts') or []]
        r = m.get('route')
        if r:
            steps = []
            for s in r.get('steps_ko') or []:
                steps.append(t(s) if isinstance(s, str) else {'title': t(s.get('title')), 'steps': [t(y) for y in s.get('steps') or []]})
            x['route'] = {'exit': t(r.get('exit')), 'steps_ko': steps, 'landmark_ko': [t(y) for y in r.get('landmark_ko') or []],
                          'arrive_ko': t(r.get('arrive_ko')), 'unverified_ko': [t(y) for y in r.get('unverified_ko') or []],
                          'warn_ko': t(r.get('warn_ko')), 'no_direction': r.get('no_direction'), 'old_years': r.get('old_years'),
                          'sources': [{'pg': slug_of(s.get('url')), 'url': None if slug_of(s.get('url')) else s.get('url')} for s in r.get('sources') or []]}
        ph = m.get('photo')
        if ph:
            x['photo'] = {'url': '/static/plan/' + ph['url'], 'credit': ph.get('credit'), 'example': ph.get('example'), 'caption': t(ph.get('caption')),
                          'page': ph.get('page'), 'tall': ph.get('tall')}
        out.append(x)
    fo = {}
    for c, items in food.items():
        fo[c] = []
        for f in items:
            y = {'name_en': f.get('name_en'), 'name': f.get('name_show') if lang == 'ko' else (f.get('name_en') or f.get('name_show')),
                 'list': t(f.get('list_ko')), 'what': t(f.get('what_ko')), 'area': t(f.get('area_ko')), 'getting_there': t(f.get('getting_there_ko')),
                 'price': t(f.get('price_ko')), 'solo_ok': f.get('solo_ok'), 'kind': f.get('kind'), 'near_ids': f.get('near_ids'),
                 'map_q': f.get('map_q'), 'address_ko': f.get('address_ko'), 'name_show': f.get('name_show'),
                 'src': ((f.get('sources') or [{}])[0] or {}).get('url')}
            if f.get('photo'):
                p = f['photo']; y['photo'] = {'url': '/static/plan/' + p['url'], 'credit': p.get('credit'), 'dish': t(p.get('dish_ko')), 'shop': p.get('shop'), 'page': p.get('page')}
            fo[c].append(y)
    ph = [{'tag': p['tag'], 'image_url': '/static/plan/' + p['image_url'] if p.get('image_url') else None, 'credit_line': p.get('credit_line'), 'missing': p.get('missing')} for p in photos]
    pagen = {}
    for f in (R / 'content' / lang).glob('*.md'):
        mm = re.search(r'^title:\s*(.+)$', f.read_text(encoding='utf-8'), re.M)
        if mm: pagen[f.stem] = re.split(r'[:：]', mm.group(1).strip().strip('"'))[0].strip()
    return {'mods': out, 'food': fo, 'photos': ph, 'clusters': clusters, 'pagen': pagen}
if __name__ == '__main__':
    allow = '--allow-missing' in sys.argv
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT / 'photos').mkdir(parents=True)
    used = set()
    bad = {}
    for lang in LANGS:
        tf = D / 'i18n' / (lang + '.json')
        tr = json.loads(tf.read_text(encoding='utf-8')) if tf.exists() else {}
        for xf in sorted((D / 'i18n').glob('extra-*.json')):  # sentences added after the main translation batch (translated by the coordinator session)
            for k, v in json.loads(xf.read_text(encoding='utf-8')).items():
                if lang in v: tr.setdefault(k, v[lang])
        missing = set()
        data = build(lang, tr, missing)
        if missing: bad[lang] = len(missing)
        body = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        data['v'] = hashlib.sha1(body.encode()).hexdigest()[:8]
        (OUT / ('data-' + lang + '.js')).write_text('window.NPLAN=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\n', encoding='utf-8')
        used |= set(re.findall(r'/static/plan/(photos/[\w/.-]+\.webp)', body))
    for u in sorted(used):
        src = D / 'pub' / u
        (OUT / u).parent.mkdir(parents=True, exist_ok=True); shutil.copy(src, OUT / u)
    eng = (D / 'sim-engine.js').read_text(encoding='utf-8')
    eng = re.sub(r'^/\*.*?\*/', '/* Nadri Seoul trip planner engine: fixed rules (answers -> score half-day places -> 3 different plans). Source: drafts/sim/sim-engine.js */', eng, count=1, flags=re.S)
    (OUT / 'engine.js').write_text(eng, encoding='utf-8')
    shutil.copy(D / 'app.js', OUT / 'app.js'); shutil.copy(D / 'plan.css', OUT / 'plan.css')
    print('static/plan:', len(used), 'photos', {l: (OUT / ('data-' + l + '.js')).stat().st_size for l in LANGS}, 'missing', bad or 0)
    if bad and not allow: sys.exit('missing translations: ' + json.dumps(bad))
