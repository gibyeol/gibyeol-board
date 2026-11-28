import json, glob, importlib.util, sys
sys.path.insert(0,'/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/bin')
from common import check_quote
OUT='/home/user/gibyeol-board/data/sim/modules-new-1.json'
mods=[]
for f in sorted(glob.glob('/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/bin/mods/b*.py')):
    spec=importlib.util.spec_from_file_location('m',f); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    mods+=m.MODS
existing={m['id'] for m in json.load(open('/home/user/gibyeol-board/data/sim/modules-draft.json'))}
ids=[m['id'] for m in mods]; assert len(ids)==len(set(ids)), 'dup id'
bad=0
for m in mods:
    assert m['id'] not in existing, m['id']
    for fct in m['facts']:
        if not check_quote(fct.get('source_url'), fct.get('source_page'), fct['quote']):
            print('QUOTE MISS', m['id'], fct['quote'][:80]); bad+=1
    gs=m.get('getting_there_source')
    if gs and not check_quote(gs['url'],None,gs['quote']): print('GT MISS',m['id']); bad+=1
    ss=m.get('story_source')
    if ss and not check_quote(ss['url'],None,ss['quote']): print('STORY MISS',m['id']); bad+=1
    for p in m.get('pair_with',[]):
        if p not in existing and p not in ids: print('PAIR?',m['id'],p); bad+=1
json.dump(mods, open(OUT,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote',len(mods),'modules; problems',bad)
