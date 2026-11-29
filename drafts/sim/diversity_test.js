// Diversity test (design draft §6), v2 after review D:
//  - random answer sets (fixed seed), not hand-picked; all pairs, different day counts compared over the shorter plan
//  - criterion between people: plan ①s differ >= 50% when 2+ core answers differ, >= 33% when 1 differs
//  - criterion inside one person: the 3 plans differ from each other >= 33% (judged, not just printed)
//  - rest blocks (hotel break, last morning) are not counted
const fs=require('fs'), path=require('path'), S=require('./sim-engine.js');
const R=path.join(__dirname,'..','..');
const mods=JSON.parse(fs.readFileSync(path.join(__dirname,'modules-merged.json'),'utf8')).map(m=>{ if((m.tags||[]).includes('rest')) m.rest=true; if(m.walk==null) m.walk=1; return m;});
S.setClusters(JSON.parse(fs.readFileSync(path.join(__dirname,'clusters-merged.json'),'utf8')));
// v3: answer = official activity categories (2~5) + optional sub choice for 식도락·쇼핑 [7eb4ec94#6197]
const TAGS=['o_food','o_shop','o_nature','o_rest','o_heritage','o_tradition','o_museum','o_kpop'];
const SUB={o_food:['food_market','food_restaurant'],o_shop:['beauty_shopping','fashion_shopping']};
const pickTags=(k)=>{ const t=[...TAGS].sort(()=>r()-0.5).slice(0,k); t.slice().forEach(o=>{ if(SUB[o]&&r()<0.5) t.push(SUB[o][Math.floor(r()*2)]); }); return t; };
const DAYS=['day','2','3','4','5-6','7-9','10+'],WHO=['solo','couple','friends','kids','seniors'],VIS=['first','again','many'],PACE=['slow','normal','full'];
const N={day:1,'2':2,'3':3,'4':4,'5-6':5,'7-9':7,'10+':10};
let s=20261129; const r=()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};
const sets=[]; for(let i=0;i<200;i++){ const k=2+Math.floor(r()*4); sets.push({days:DAYS[Math.floor(r()*7)],who:WHO[Math.floor(r()*5)],visit:VIS[Math.floor(r()*3)],tags:pickTags(k),pace:PACE[Math.floor(r()*3)]}); }
const P=sets.map(a=>S.plans(mods,a,{}));
const byDays={}; let pairs=0, ok=0;
for(let i=0;i<sets.length;i++)for(let j=i+1;j<sets.length;j++){
  const a=sets[i],b=sets[j]; const core=['days','who','visit','pace'].filter(k=>a[k]!==b[k]).length+(a.tags.slice().sort().join()!==b.tags.slice().sort().join()?1:0);
  if(core===0) continue;
  const upto=Math.min(P[i][0].built,P[j][0].built); if(!upto) continue;
  const d=Math.min(S.diff(P[i][0],P[j][0],upto),S.diff(P[j][0],P[i][0],upto)); const need=core>=2?0.5:1/3;
  const key=N[a.days]===N[b.days]?a.days:'일수 다름'; byDays[key]=byDays[key]||[0,0]; byDays[key][0]++; pairs++;
  if(d>=need){ok++;byDays[key][1]++;}
}
let innerOk=0, innerN=0; const innerByDays={};
P.forEach((p,i)=>{ const d=[S.diff(p[0],p[1]),S.diff(p[0],p[2]),S.diff(p[1],p[2])]; const k=sets[i].days; innerByDays[k]=innerByDays[k]||[0,0]; innerByDays[k][0]++; innerN++; if(d.every(x=>x>=1/3)){innerOk++;innerByDays[k][1]++;} });
let short=0; P.forEach((p,i)=>{ if(p[0].built<N[sets[i].days]) short++; });
const used={}; P.forEach(p=>p.forEach(q=>S.ids(q).forEach(id=>used[id]=(used[id]||0)+1)));
const pct=(a,b)=>b?Math.round(a/b*100)+'%':'-';
console.log(`무작위 답 ${sets.length}세트(고정 seed), 재료 ${mods.length}곳`);
console.log(`사람 사이(①끼리): ${pairs}쌍 중 기준 통과 ${ok} (${pct(ok,pairs)})`);
Object.keys(byDays).forEach(k=>console.log(`  ${k}: ${byDays[k][1]}/${byDays[k][0]} (${pct(byDays[k][1],byDays[k][0])})`));
console.log(`한 사람의 일정 3개끼리 모두 1/3 이상 다름: ${innerOk}/${innerN} (${pct(innerOk,innerN)})`);
Object.keys(innerByDays).forEach(k=>console.log(`  ${k}: ${innerByDays[k][1]}/${innerByDays[k][0]}`));
console.log(`요청 일수보다 짧은 ① 일정: ${short}/${sets.length} (재료 부족)`);
console.log('재료별 사용 횟수:', JSON.stringify(Object.entries(used).sort((a,b)=>b[1]-a[1])));
const weak=Object.keys(byDays).filter(k=>byDays[k][1]/byDays[k][0]<0.7).map(k=>`${k} ${pct(byDays[k][1],byDays[k][0])}`);
const weakIn=Object.keys(innerByDays).filter(k=>innerByDays[k][1]/innerByDays[k][0]<0.7).map(k=>`${k} ${innerByDays[k][1]}/${innerByDays[k][0]}`);
const top=Object.entries(used).sort((a,b)=>b[1]-a[1]); 
console.log(`해석(자동): 재료 ${mods.length}곳. 약한 곳 — 사람 사이: ${weak.join(', ')||'없음'} / 한 사람의 일정 3개끼리: ${weakIn.join(', ')||'없음'}. 가장 많이 쓰인 재료 ${top[0][0]} ${top[0][1]}회, 가장 적게 쓰인 재료 ${top[top.length-1][0]} ${top[top.length-1][1]}회(쏠림). 긴 일정일수록 거의 모든 재료를 쓰게 되어 비슷해진다 — 재료를 더 늘려야 하는 곳.`);
