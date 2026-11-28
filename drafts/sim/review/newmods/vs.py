import sys,subprocess
# print main info block of a visitseoul txt file
t=open(sys.argv[1],encoding='utf-8').read().split('\n')
start=None;end=None
for i,l in enumerate(t):
    if l.startswith('Published Date') and start is None: print(l)
    if l=='Ultra-Fine Dust' and start is None: start=i+2
    if start and l=='Directions' and end is None and i>start: end=i
    if start and l.startswith('Tripadvisor') and end is None: end=i
print('\n'.join(t[start:end] if start else t[100:200]))
