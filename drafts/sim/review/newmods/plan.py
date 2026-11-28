import os,re,json,sys
A='/home/user/wondu-archive/audit2'
rows=[l.split(' | ') for l in open(A+'/list.md') if l.startswith('| ') and '대기' in l]
units=[]
for r in rows:
    u=r[0][2:]; size=int(r[3])
    lines=open(f'{A}/text/{u}.md',encoding='utf-8').read().split('\n')
    if size<=110000:
        units.append(dict(uuid=u,title=r[1],part=1,parts=1,start=1,end=len(lines),bytes=size)); continue
    # split at message headers
    heads=[i for i,l in enumerate(lines) if re.match(r'### \[[0-9a-f]{8}#\d+\]',l)]
    n=-(-size//100000); target=size/n
    cuts=[0]; acc=0; last=0
    b=[len(l.encode())+1 for l in lines]
    cum=[0]
    for x in b: cum.append(cum[-1]+x)
    for k in range(1,n):
        goal=k*target
        h=min(heads,key=lambda i:abs(cum[i]-goal))
        if h>cuts[-1]: cuts.append(h)
    cuts.append(len(lines))
    N=len(cuts)-1
    for k in range(N):
        s,e=cuts[k],cuts[k+1]
        m=[re.search(r'#(\d+)\]',lines[i]).group(1) for i in heads if s<=i<e]
        units.append(dict(uuid=u,title=r[1],part=k+1,parts=N,start=s+1,end=e,bytes=cum[e]-cum[s],msgs=f'#{m[0]}~#{m[-1]}' if m else ''))
# pack into tasks <=100KB (big first)
units.sort(key=lambda x:-x['bytes'])
tasks=[]
for un in units:
    for t in tasks:
        if t['bytes']+un['bytes']<=100000 and len(t['units'])<12: t['units'].append(un); t['bytes']+=un['bytes']; break
    else: tasks.append(dict(units=[un],bytes=un['bytes']))
for i,t in enumerate(tasks): t['id']=f't{i+1:02d}'
json.dump(tasks,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
print(len(units),len(tasks),[ (t['id'],t['bytes'],len(t['units'])) for t in tasks])
