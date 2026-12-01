import sys, re
from bs4 import BeautifulSoup
for p in sys.argv[1:]:
    s = BeautifulSoup(open(p, encoding='utf-8', errors='replace').read(), 'lxml')
    for t in s(['script','style','noscript','svg']): t.decompose()
    txt = s.get_text('\n')
    txt = re.sub(r'[ \t\xa0]+', ' ', txt)
    txt = re.sub(r'\n\s*\n+', '\n', txt)
    open(p.rsplit('.',1)[0]+'.txt','w').write(txt)
