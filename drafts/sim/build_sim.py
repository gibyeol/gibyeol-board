"""Assemble the simulator prototype into one HTML file (drafts/sim/index.html) for preview. Not part of the site build."""
import json, pathlib
D = pathlib.Path(__file__).resolve().parent
R = D.parent.parent
t = (D / 'template.html').read_text(encoding='utf-8')
eng = (D / 'sim-engine.js').read_text(encoding='utf-8')
mods = json.loads((R / 'data/sim/modules-draft.json').read_text(encoding='utf-8'))
pp = R / 'data/sim/q4-photos-draft.json'
for m in mods:
    if 'rest' in (m.get('tags') or []): m['rest'] = True
    if m['id'] == 'slow-last-morning': m['only_last'] = True
    if m.get('walk') is None: m['walk'] = 1
photos = json.loads(pp.read_text(encoding='utf-8')) if pp.exists() else []
if isinstance(photos, dict): photos = photos.get('photos', [])
cl = json.loads((D / 'clusters.json').read_text(encoding='utf-8')) if (D / 'clusters.json').exists() else {}
def js(o): return json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
import re
pagen = {}
for f in (R / 'content/ko').glob('*.md'):
    m = re.search(r'^title:\s*(.+)$', f.read_text(encoding='utf-8'), re.M)
    if m: pagen[f.stem] = m.group(1).strip().strip('"').split(':')[0].strip()
out = t.replace('/*PAGEN*/', js(pagen)).replace('/*ENGINE*/', eng).replace('/*MODULES*/', js(mods)).replace('/*PHOTOS*/', js(photos)).replace('/*CLUSTERS*/', js(cl))
(D / 'index.html').write_text(out, encoding='utf-8')
print('ok', len(mods), 'modules', len(photos), 'photos', len(out), 'bytes')
