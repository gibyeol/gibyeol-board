import sys,re,html,subprocess,json
url,name=sys.argv[1],sys.argv[2]
out='/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/src/'+name+'.txt'
raw=subprocess.run(['curl','-sL','-m','25','-A','Mozilla/5.0',url],capture_output=True).stdout.decode('utf-8','replace')
title=re.search(r'<title[^>]*>(.*?)</title>',raw,re.S)
date=re.findall(r'(?:datePublished|article:published_time)["\']?\s*(?:content=|:)\s*["\']([^"\']+)',raw)
body=re.sub(r'<(script|style)[^>]*>.*?</\1>','',raw,flags=re.S)
ps=re.findall(r'<p[^>]*>(.*?)</p>',body,re.S)
txt='\n'.join(html.unescape(re.sub('<[^>]+>','',p)).strip() for p in ps)
txt='\n'.join(l for l in txt.split('\n') if len(l)>30)
open(out,'w').write(f"URL: {url}\nTITLE: {html.unescape(title.group(1).strip()) if title else ''}\nDATE: {date[:2]}\n\n{txt}")
print(out, len(txt)); print(open(out).read()[:400])
