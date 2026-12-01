"""Collect every Korean string the simulator shows from data (not the interface words), for translation.
Output drafts/sim/i18n/src-ko.json: {key: korean}. Key = stable hash of the Korean text, so a changed sentence
gets a new key and shows in Korean until it is translated again (never a stale translation)."""
import json, pathlib, hashlib, re
D = pathlib.Path(__file__).resolve().parent
mods = json.loads((D / 'modules-merged.json').read_text(encoding='utf-8'))
food = json.loads((D / 'food-merged.json').read_text(encoding='utf-8'))
H = re.compile(r'[가-힣]')
def key(s): return hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
out = {}
def add(s):
    if isinstance(s, str) and H.search(s): out[key(s)] = s
for m in mods:
    for k in ('area_display', 'story_ko', 'conflict_ko', 'getting_there', 'caution_ko', 'badge', 'walk_note'): add(m.get(k))
    for f in m.get('facts') or []: add(f.get('text_ko'))
    for u in m.get('unverified_display') or []: add(u)
    if m.get('photo'): add(m['photo'].get('caption'))
    r = m.get('route') or {}
    for k in ('exit', 'arrive_ko', 'warn_ko'): add(r.get(k))
    for x in r.get('landmark_ko') or []: add(x)
    for x in r.get('unverified_ko') or []: add(x)
    for x in r.get('steps_ko') or []:
        if isinstance(x, str): add(x)
        elif isinstance(x, dict):
            add(x.get('title'))
            for y in x.get('steps') or []: add(y)
for c, items in food.items():
    for f in items:
        for k in ('list_ko', 'what_ko', 'area_ko', 'getting_there_ko', 'price_ko'): add(f.get(k))
        if f.get('photo'): add(f['photo'].get('dish_ko'))
(D / 'i18n' / 'src-ko.json').write_text(json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True), encoding='utf-8')
print(len(out), 'strings', sum(len(v) for v in out.values()), 'chars')
