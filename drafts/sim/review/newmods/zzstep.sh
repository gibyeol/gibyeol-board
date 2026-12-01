#!/bin/bash
# usage: zzstep.sh step  (fetch page html, find its page chunk, print routes + Korean strings)
step=$1
curl -s -m 20 --compressed -o "$step.html" "https://planner.zzimcar.com/survey/$step"
echo "== $step html $(wc -c < $step.html)"
chunk=$(grep -ao "/_next/static/chunks/app/survey/$step/page-[a-z0-9]*\.js" "$step.html" | head -1)
echo "chunk $chunk"
[ -n "$chunk" ] && curl -s -m 20 --compressed -o "$step.js" "https://planner.zzimcar.com$chunk"
python3 -I -c "
import re,sys
for f in sys.argv[1:]:
    try: s=open(f,encoding='utf-8',errors='replace').read()
    except: continue
    print(f, sorted(set(re.findall(r'/survey/[a-zA-Z]+',s))))
    print(sorted(set(re.findall(r'[\"\x27\`]([^\"\x27\`]{0,80}[가-힣][^\"\x27\`]{0,80})[\"\x27\`]',s))))
" "$step.js"
