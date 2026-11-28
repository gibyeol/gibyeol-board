// Diversity test (design draft §6): 20 answer sets -> overlap of plan ① between pairs, and between a person's 3 plans.
const fs=require('fs'), path=require('path'), S=require('./sim-engine.js');
const R=path.join(__dirname,'..','..');
const mods=JSON.parse(fs.readFileSync(path.join(R,'data/sim/modules-draft.json'),'utf8')).map(m=>{ if((m.tags||[]).includes('rest')) m.rest=true; if(m.id==='slow-last-morning') m.only_last=true; if(m.walk==null) m.walk=1; return m;});
S.setClusters(JSON.parse(fs.readFileSync(path.join(__dirname,'clusters.json'),'utf8')));
const sets=[
 ['3','friends','first',['food_market','cafe_alley','beauty_shopping'],'normal'],
 ['3','couple','first',['palace_history','night_view','food_restaurant'],'normal'],
 ['4','solo','first',['beauty_shopping','fashion_shopping','kpop'],'full'],
 ['4','kids','first',['palace_history','han_river','rest'],'slow'],
 ['4','seniors','first',['palace_history','museum_exhibit','food_restaurant'],'slow'],
 ['3','friends','again',['cafe_alley','fashion_shopping','night_view'],'normal'],
 ['5-6','couple','first',['palace_history','cafe_alley','night_view','food_market'],'normal'],
 ['2','solo','first',['beauty_shopping','food_market','cafe_alley'],'full'],
 ['4','friends','many',['cafe_alley','fashion_shopping','food_market'],'normal'],
 ['3','solo','again',['museum_exhibit','palace_history','cafe_alley'],'slow'],
 ['4','couple','first',['kpop','fashion_shopping','night_view'],'full'],
 ['day','friends','first',['beauty_shopping','food_market','cafe_alley'],'normal'],
 ['5-6','kids','first',['experience','palace_history','food_market'],'slow'],
 ['3','seniors','first',['palace_history','food_restaurant','rest'],'slow'],
 ['4','friends','first',['food_market','food_restaurant','night_view','cafe_alley','beauty_shopping'],'full'],
 ['7-9','couple','first',['palace_history','cafe_alley','beauty_shopping','night_view','museum_exhibit'],'normal'],
 ['3','friends','first',['kpop','beauty_shopping','fashion_shopping'],'normal'],
 ['4','solo','many',['cafe_alley','night_view','food_restaurant'],'slow'],
 ['3','couple','again',['nature_walk','cafe_alley','food_restaurant'],'normal'],
 ['4','friends','first',['palace_history','beauty_shopping','food_market'],'normal'],
].map(x=>({days:x[0],who:x[1],visit:x[2],tags:x[3],pace:x[4]}));
const P=sets.map(a=>S.plans(mods,a,{}));
const n=sets.length; let pairs=0, ok=0, low=[];
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  const a=sets[i],b=sets[j]; if(a.days!==b.days) continue;
  const core=['who','visit','pace'].filter(k=>a[k]!==b[k]).length + (a.tags.join()!==b.tags.join()?1:0);
  const d=S.diff(P[i][0],P[j][0]); pairs++; const need=core>=2?0.5:(core>=1?1/3:0);
  if(d>=need) ok++; else low.push(`#${i+1} vs #${j+1} (일수 ${a.days}, 다른 답 ${core}개): ${Math.round(d*100)}% 다름 (기준 ${Math.round(need*100)}%)`);
}
let inner=[]; P.forEach((p,i)=>{ const d=[S.diff(p[0],p[1]),S.diff(p[0],p[2]),S.diff(p[1],p[2])]; inner.push(`#${i+1}: ${d.map(x=>Math.round(x*100)+'%').join(' / ')}`); });
const used={}; P.forEach(p=>p.forEach(q=>S.ids(q).forEach(id=>used[id]=(used[id]||0)+1)));
console.log(`같은 일수 쌍 ${pairs}개 중 기준 통과 ${ok}개`); console.log('미달:\n'+low.join('\n'));
console.log('한 사람의 일정 3개끼리 다른 비율(①-② / ①-③ / ②-③):\n'+inner.join('\n'));
console.log('재료별 사용 횟수(60개 일정):', JSON.stringify(Object.entries(used).sort((a,b)=>b[1]-a[1])));
console.log('안 쓰인 재료:', mods.filter(m=>!used[m.id]).map(m=>m.id).join(', ')||'없음');
P.slice(0,3).forEach((p,i)=>console.log(`#${i+1} ①`, p[0].days.map(d=>d.day+':'+d.blocks.map(b=>b.m.id).join('+')).join(' | ')));
