import json, sys, os, datetime
src, out = sys.argv[1], sys.argv[2]
KST = datetime.timezone(datetime.timedelta(hours=9))
def kst(s):
    if not s: return '?'
    return datetime.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(KST).strftime('%Y-%m-%d %H:%M')
c = json.load(open(src))
EX = set()
os.makedirs(out+'/text', exist_ok=True); os.makedirs(out+'/current', exist_ok=True)
rows = []; snaps = []
for x in c:
    u = x['uuid']; u8 = u[:8]
    if u in EX:
        rows.append((u, x['name'], kst(x['created_at']), 0, len(x['chat_messages']), '제외(1차 처리)')); continue
    if not x['chat_messages']:
        rows.append((u, x['name'], kst(x['created_at']), 0, 0, '메시지 없음')); continue
    L = [f"# {x['name'] or '(제목 없음)'}", '', f"uuid: {u}  ", f"생성: {kst(x['created_at'])} KST · 수정: {kst(x['updated_at'])} KST · 메시지 {len(x['chat_messages'])}개", '',
         '## claude.ai 자동 요약(summary 필드, 원문 아님)', '', (x.get('summary') or '(없음)'), '', '## 원문', '']
    for i, m in enumerate(x['chat_messages']):
        who = '원두' if m['sender'] == 'human' else 'Claude'
        L.append(f"### [{u8}#{i}] {who} · {kst(m['created_at'])}"); L.append('')
        parts = []
        for b in m.get('content', []):
            t = b.get('type')
            if t == 'text': parts.append(b.get('text') or '')
            elif t == 'tool_use': parts.append(f"[도구: {b.get('name')}]")
            elif t == 'tool_result': pass
            elif t == 'image': parts.append('[이미지]')
            elif t == 'document': parts.append(f"[문서: {b.get('title') or b.get('file_uuid')}]")
            elif t == 'flag': parts.append(f"[플랫폼 표시: {b.get('flag')}]")
            elif t == 'injected_prompt_block':
                p = b.get('prompt') or ''
                parts.append(f"[주입된 시스템 블록: {b.get('injection_source')}, {len(p.encode())}바이트 — 원문은 audit2/current/memory-snapshots.md]")
                snaps.append((u8, i, kst(b.get('start_timestamp')), b.get('injection_source'), p))
            # thinking: 생략(원두·Claude 발화 아님)
        L.append('\n\n'.join(p for p in parts if p))
        for a in m.get('attachments') or []:
            ec = a.get('extracted_content') or ''
            L.append(f"\n[첨부: {a.get('file_name') or '(이름 없음)'} · {a.get('file_type')} · {len(ec.encode())}바이트 — 아래는 첨부 원문]\n\n````\n{ec}\n````")
        for f in m.get('files') or []:
            L.append(f"[파일: {f.get('file_name') or f.get('file_uuid')}]")
        L.append('')
    txt = '\n'.join(L)
    open(f"{out}/text/{u}.md", 'w').write(txt)
    rows.append((u, x['name'], kst(x['created_at']), len(txt.encode()), len(x['chat_messages']), '대기'))
rows.sort(key=lambda r: -r[3])
with open(out+'/list.md', 'w') as f:
    f.write('# 대화 목록 (전수조사 2차)\n\n원천: conversations-000.zip (158개). 큰 순서. 텍스트 바이트 = audit2/text/<uuid>.md 크기.\n\n| uuid | 제목 | 생성(KST) | 텍스트 바이트 | 메시지 | 처리 상태 |\n|---|---|---|---|---|---|\n')
    for r in rows: f.write(f"| {r[0]} | {(r[1] or '(제목 없음)').replace('|','/')} | {r[2]} | {r[3]} | {r[4]} | {r[5]} |\n")
with open(out+'/current/memory-snapshots.md', 'w') as f:
    f.write('# 대화에 주입된 기억 스냅샷·변경 블록 (원문 그대로, 읽기 전용 보관)\n\n대화 원문에 들어 있던 injected_prompt_block. 그 시점의 기억 상태 근거로 3단계 대조에 쓴다.\n\n')
    for s in snaps: f.write(f"## [{s[0]}#{s[1]}] {s[2]} · {s[3]}\n\n````\n{s[4]}\n````\n\n")
print(len(rows), sum(r[3] for r in rows), len(snaps))
