import json,re,os,glob
d=json.load(open('/home/user/gibyeol-board/drafts/deals-boost/deals-boost.json'))
SP='/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/src/'
ST='/home/user/wondu-archive/staging/shop-trends-2026-11-26/'
fmap={'kh-puffers':SP+'kh-puffers.txt','cj-brooks':ST+'cj-musinsa-brooks.txt','kh-fur-collars':ST+'kh-fur-collars.txt','kh-collabs-fleece':SP+'kh-collabs-fleece.txt',
'kt-lotte-744':SP+'kt-lotte-744.txt','kt-dept-h1':SP+'kt-dept-h1.txt','kt-shinsegae-holiday':SP+'kt-shinsegae-holiday.txt','kh-tourists-dept':SP+'kh-tourists-dept.txt','kh-grand-festival':SP+'kh-grand-festival.txt',
'cj-oy-dec2025-sale':ST+'cj-oy-dec2025-sale.txt','cj-oy-foreign-1t':ST+'cj-oy-foreign-1t.txt','cj-oy-awards-2024':ST+'cj-oy-awards-2024.txt','cj-oy-awards-2025':ST+'cj-oy-awards-2025.txt',
'kh-haircare':SP+'kh-haircare.txt','kh-althea':SP+'kh-althea.txt','kh-black-puffer':ST+'kh-black-puffer.txt','kh-highneck':SP+'kh-highneck.txt','kt-kimjang-vest':SP+'kt-kimjang-vest.txt',
'kh-coupang-global':SP+'kh-coupang-global.txt','korea-kr-customs-2024':SP+'kr-156655742.html','kh-klook-rail':SP+'kh-klook-rail.txt','kt-kgs-2026':SP+'kt-kgs-2026.txt',
'seoul-winterfesta-2025-result':SP+'seoul-531388.html','seoul-mediahub-2016544':SP+'seoul-2016544.html',
'wondu-musinsa-bf-1625':'/home/user/gibyeol-board/data/shop-trends.json','wondu-musinsa-ranking-1788':ST+'wondu-musinsa-ranking-facts.md','wondu-musinsa-lp-reviews-1827':ST+'wondu-musinsa-lightpuffer-reviewsort.md'}
import html as H
def norm(s): return re.sub(r'\s+','',H.unescape(re.sub('<[^>]+>',' ',s))).replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
bad=0
for k,s in d['sources'].items():
    if s['opened']=='owner-screen' : continue
    t=norm(open(fmap[k],encoding='utf-8',errors='replace').read())
    frags=[f.strip() for f in re.split(r' / |…|\.\.\.',s['quote']) if len(f.strip())>12]
    for f in frags:
        if norm(f) not in t: print('MISS',k,'|',f[:90]); bad+=1
print('sources',len(d['sources']),'missing fragments',bad)
