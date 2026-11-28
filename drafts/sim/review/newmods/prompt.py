import json,sys
tasks={t['id']:t for t in json.load(open(sys.argv[1]))}
A='/home/user/wondu-archive/audit2'
for tid in sys.argv[2:]:
    t=tasks[tid]
    L=[f"[{tid}] 먼저 {A}/BRIEF.md를 끝까지 읽고 그대로 따르세요. 한국어로 작업합니다. 맡은 원문(각각 지정 줄 범위를 처음부터 끝까지 Read):"]
    for u in t['units']:
        outp=f"{A}/out/{u['uuid']}.md" if u['parts']==1 else f"{A}/out/parts/{u['uuid']}.p{u['part']}.md"
        rng=f"{u['start']}~{u['end']}줄" + (f" (메시지 {u.get('msgs')}, 파트 {u['part']}/{u['parts']})" if u['parts']>1 else " (전체)")
        L.append(f"- 원문 {A}/text/{u['uuid']}.md {rng} → 출력 {outp}")
    L.append("각 원문마다 출력 파일을 따로 Write하세요(파트 파일이면 그 파트 범위만). 다른 파일은 만들거나 고치지 마세요. 마지막 답은 출력 파일 경로별 항목 수 한 줄씩만.")
    print('=====',tid); print('\n'.join(L))
