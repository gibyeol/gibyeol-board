import sys,re,html
p=sys.argv[1]
s=open(p,encoding='utf-8',errors='replace').read()
s=re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>',' ',s)
s=re.sub(r'(?i)<br\s*/?>','\n',s)
s=re.sub(r'(?i)</(p|div|li|h\d|tr|dt|dd|section|article|span)>','\n',s)
s=re.sub(r'<[^>]+>',' ',s)
s=html.unescape(s)
lines=[re.sub(r'[ \t ]+',' ',l).strip() for l in s.split('\n')]
out=[]
for l in lines:
    if l and (not out or out[-1]!=l): out.append(l)
print('\n'.join(out))
