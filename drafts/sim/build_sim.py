"""Assemble the simulator prototype into one HTML file (drafts/sim/index.html) for preview. Not part of the site build."""
import json, pathlib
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
        if pt.get('conflicts'): m['unverified_display'] = (m.get('unverified_display') or []) + ['출처끼리 값이 다른 것이 있음(%s)' % c['text_ko'].split(' — ')[0][:60] for c in pt['conflicts']]
nf = R / 'data/sim/modules-new-1.json'
if nf.exists():
    new = json.loads(nf.read_text(encoding='utf-8'))
    have = {m['id'] for m in mods}
    for m in new:
        if m['id'] in have: continue
        m.setdefault('unverified_display', m.get('unverified') or [])
        mods.append(m)
pp = R / 'data/sim/q4-photos-draft.json'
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
