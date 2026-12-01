import json, importlib, os, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
from data import S, DEALS
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'batch*.py'))):
    importlib.import_module(os.path.basename(f)[:-3])
OUT = '/home/user/gibyeol-board/drafts/deals-boost'
board = json.load(open('/home/user/gibyeol-board/data/deals.json'))
order = [it['id'] for it in board['items']]
byid = {it['id']: it for it in board['items']}
def title(it):
    t = it['text'].get('ko') or it['text'].get('en')
    return t['title']
# check every source used is registered
for d, v in DEALS.items():
    assert d in byid, d
    for x in v['buys'] + v['brands'] + v['search_interest'] + v['context']:
        assert x['source'] in S, (d, x['source'])
out = {"status": "draft", "made": "2026-11-26", "board_checked": board['checked'],
       "note": "data/deals.json·상황판은 건드리지 않음. 원두 검토용 초안.",
       "fields": {"buys": "주로 사는 것 — 출처가 말한 것만", "brands": "출처가 쓴 분류 그대로 + 브랜드 + 출처 있는 이유 한 줄",
                  "certainty": "확실=회사·기관 공식 발표 또는 원두 휴대폰 화면 / 경향=언론 보도 수치",
                  "search_interest": "검색량 증가 — 구매가 아니라 관심. 주로 사는 것과 섞지 않음", "context": "할인 품목·참여 브랜드 같은 참고 사실 — 구매 자료 아님", "unverified_leads": "검색 결과 요약에만 보이고 원문을 열지 못한 것 — 상황판에 쓰면 안 됨, 원두 확인용"},
       "deals": {}, "sources": S}
for i in order:
    v = DEALS.get(i)
    if v is None: continue
    out['deals'][i] = {"title": title(byid[i]), "end": byid[i]['end'], **v}
pending = [i for i in order if i not in DEALS]
out['not_done_yet'] = pending
json.dump(out, open(f'{OUT}/deals-boost.json', 'w'), ensure_ascii=False, indent=1)

# preview
L = ["# 할인 상황판 보강 초안 — 미리 보기 (원두 검토용, 공개 안 함)", "",
     "범위(원두 [7eb4ec94#2684]): 할인 항목마다 ① 사람들이 주로 사는 것(출처가 말한 것만) ② 출처가 쓴 분류별 대표 브랜드 + 출처 있는 이유 한 줄.",
     "규칙: 우리가 분류하지 않음 [7eb4ec94#1605] · 출처 없는 '좋다고 알려짐'은 뺌 · 숫자는 출처 그대로 · 차단된 곳은 '확인 못 함'.",
     "확실 = 회사 공식 발표·원두 휴대폰 화면 / 경향 = 언론 보도 수치.", "",
     f"상황판 {len(order)}개 중 이 초안에 들어간 것 {len(out['deals'])}개" + (f", 아직 안 한 것 {len(pending)}개" if pending else "") + ".", ""]
def esc(s): return (s or '').replace('|', '/').replace('\n', ' ')
for i, v in out['deals'].items():
    L.append(f"## {v['title']}  `{i}` · ~{v['end'][5:].replace('-', '/')}")
    if v['buys']:
        L += ["", "**주로 사는 것**", "", "| 무엇 | 종류 | 출처 · 날짜 | 확실도 |", "|---|---|---|---|"]
        for b in v['buys']:
            L.append(f"| {esc(b['item'])} | {esc(b['kind'])} | {esc(S[b['source']]['publisher'])} · {b['date']} | {b['certainty']} |")
    else:
        L += ["", "**주로 사는 것**: 출처 있는 자료 없음"]
    if v['brands']:
        L += ["", "**대표 브랜드 (분류는 출처 그대로)**", "", "| 분류(출처) | 브랜드 | 이유 한 줄 | 출처 · 날짜 | 확실도 |", "|---|---|---|---|---|"]
        for r in v['brands']:
            reason = r['reason'] + (f" ※{r['note']}" if r.get('note') else '')
            L.append(f"| {esc(r['category_from_source'])} | {esc(r['brand'])} | {esc(reason)} | {esc(S[r['source']]['publisher'])} · {r['date']} | {r['certainty']} |")
    else:
        L += ["", "**대표 브랜드**: " + (v['not_applicable'] or "출처 있는 자료 없음")]
    if v['brands'] and v.get('not_applicable'):
        L += ["", f"참고: {v['not_applicable']}"]
    if v['search_interest']:
        L += ["", "**검색이 는 것 (구매 자료 아님)**: " + " / ".join(f"{x['item']} ({S[x['source']]['publisher']} · {x['date']})" for x in v['search_interest'])]
    if v['context']:
        L += ["", "**참고**: " + " / ".join(f"{x['item']} ({S[x['source']]['publisher']} · {x['date']})" for x in v['context'])]
    if v['gaps']:
        L += ["", "빈 곳: " + " / ".join(v['gaps'])]
    if v['unverified_leads']:
        L += ["", "원문 못 연 단서(쓰지 않음): " + " / ".join(v['unverified_leads'])]
    L.append("")
if pending:
    L += ["## 아직 안 한 항목", "", ", ".join(f"`{p}`" for p in pending), ""]
open(f'{OUT}/preview.md', 'w').write('\n'.join(L))

# sources
H = {"curl-today": "오늘 이 작업에서 기사 본문을 받아 인용 문장 대조", "staged": "오늘 앞 작업이 저장한 본문(wondu-archive staging)에서 인용 문장 grep 대조",
     "owner-screen": "원두 휴대폰 화면 옮겨 적기(wondu-archive staging 텍스트로 대조)"}
L = ["# 출처 목록 — 할인 상황판 보강 초안", "", "모든 줄은 오늘(2026-11-26) 확인. '어떻게 열었나'가 출처 확실성의 근거.", "",
     "| id | 매체 | 발행일 | URL | 어떻게 열었나 | 가져온 것 | 원문(대조한 문장) |", "|---|---|---|---|---|---|---|"]
used = set()
for v in out['deals'].values():
    for x in v['buys'] + v['brands'] + v['search_interest'] + v['context']: used.add(x['source'])
for k, s in S.items():
    flag = '' if k in used else ' (참고만, 항목에 안 씀)'
    L.append(f"| {k}{flag} | {esc(s['publisher'])} | {s['date']} | {s['url'] or '없음(화면)'} | {H.get(s['opened'], s['opened'])} | {esc(s['took'])} | {esc(s['quote'])} |")
L += ["", open(os.path.join(os.path.dirname(__file__), 'blocked.md')).read()]
open(f'{OUT}/sources.md', 'w').write('\n'.join(L))
print('deals done', len(out['deals']), 'pending', len(pending))
