const fs=require('fs');const R='/home/user/gibyeol-board';
const S=require(R+'/drafts/sim/sim-engine.js');
const mods=JSON.parse(fs.readFileSync(R+'/data/sim/modules-draft.json','utf8')).map(m=>{ if((m.tags||[]).includes('rest')) m.rest=true; if(m.id==='slow-last-morning') m.only_last=true; if(m.walk==null) m.walk=1; return m;});
S.setClusters(JSON.parse(fs.readFileSync(R+'/drafts/sim/clusters.json','utf8')));
// intra criterion from result file
const txt=fs.readFileSync(R+'/drafts/sim/diversity-result-2026-11-29.txt','utf8');
let below=0,tot=0;(txt.match(/#\d+: [\d% /]+/g)||[]).forEach(l=>{(l.match(/(\d+)%/g)||[]).forEach(x=>{tot++; if(parseInt(x)<33.4) below++;});});
console.log('한 사람 3개 일정 비교',tot,'개 중 1/3 미만(33% 이하 포함)',below);
// random people, same days, with "first" and 3-5 days (the expected cluster)
const TAGS=['food_market','food_restaurant','cafe_alley','beauty_shopping','fashion_shopping','palace_history','kpop','night_view','nature_walk','han_river','museum_exhibit','performance','experience','rest'];
let s=12345;const r=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};
const pick=a=>a[Math.floor(r()*a.length)];
for(const days of ['3','4','5-6','7-9']){
 const people=[];for(let i=0;i<200;i++){const k=3+Math.floor(r()*5);people.push({days,who:pick(['solo','couple','friends','kids','seniors']),visit:'first',tags:[...TAGS].sort(()=>r()-0.5).slice(0,k),pace:pick(['slow','normal','full'])});}
 const P=people.map(a=>S.plans(mods,a,{})[0]);let pairs=0,ok=0;
 for(let i=0;i<people.length;i+=2){const a=people[i],b=people[i+1];const core=['who','pace'].filter(k=>a[k]!==b[k]).length+(a.tags.join()!==b.tags.join()?1:0);const need=core>=2?0.5:1/3;pairs++; if(S.diff(P[i],P[i+1])>=need) ok++;}
 const short=P.filter(p=>p.days.length<S.DAYS[days]).length;
 console.log(`일수 ${days}, 처음, 무작위 100쌍: 기준 통과 ${ok}/${pairs}, 요청 일수보다 짧은 일정 ${short}/200`);
}
