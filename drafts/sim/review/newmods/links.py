import sys,re
s=open(sys.argv[1],encoding='utf-8',errors='replace').read()
pat=sys.argv[2] if len(sys.argv)>2 else r'/EN[A-Za-z0-9]+'
for h in sorted(set(re.findall(r'href="([^"]*'+pat+r'[^"]*)"',s))): print(h)
