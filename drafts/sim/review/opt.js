const fs=require('fs');const R='/home/user/gibyeol-board';const S=require(R+'/drafts/sim/sim-engine.js');
const mods=JSON.parse(fs.readFileSync(R+'/data/sim/modules-draft.json','utf8')).map(m=>{ if((m.tags||[]).includes('rest')) m.rest=true; if(m.id==='slow-last-morning') m.only_last=true; if(m.walk==null) m.walk=1; return m;});
S.setClusters(JSON.parse(fs.readFileSync(R+'/drafts/sim/clusters.json','utf8')));
const TAGS=['food_market','food_restaurant','cafe_alley','beauty_shopping','fashion_shopping','palace_history','kpop','night_view','nature_walk','han_river','museum_exhibit','performance','experience','rest'];
let s=99;const r=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};const pick=a=>a[Math.floor(r()*a.length)];
let base=0,rain=0,n=0,changed=0,changedLW=0;const ind=id=>mods.find(m=>m.id===id).indoor===true;
for(let i=0;i<500;i++){const a={days:pick(['2','3','4','5-6']),who:pick(['solo','couple','friends','kids','seniors']),visit:pick(['first','again','many']),tags:[...TAGS].sort(()=>r()-0.5).slice(0,3+Math.floor(r()*5)),pace:pick(['slow','normal','full'])};
 const p0=S.ids(S.plans(mods,a,{})[0]),p1=S.ids(S.plans(mods,a,{rain:true})[0]),p2=S.ids(S.plans(mods,a,{lessWalk:true})[0]);
 base+=p0.filter(ind).length/p0.length;rain+=p1.filter(ind).length/p1.length;n++; if(p0.join()!==p1.join())changed++; if(p0.join()!==p2.join())changedLW++;}
console.log('실내 비율 평균: 기본',(base/n*100).toFixed(0)+'%','비 옵션',(rain/n*100).toFixed(0)+'%','/ 비 옵션으로 ①이 바뀐 비율',(changed/n*100).toFixed(0)+'%','/ 많이 걷기 싫어요로 바뀐 비율',(changedLW/n*100).toFixed(0)+'%');
