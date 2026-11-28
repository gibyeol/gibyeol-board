const fs=require('fs'),path=require('path');const R='/home/user/gibyeol-board';
const S=require(R+'/drafts/sim/sim-engine.js');
const mods=JSON.parse(fs.readFileSync(R+'/drafts/sim/modules-merged.json','utf8')).map(m=>{ if((m.tags||[]).includes('rest')) m.rest=true; if(m.id==='slow-last-morning') m.only_last=true; if(m.walk==null) m.walk=1; return m;});
const CL=JSON.parse(fs.readFileSync(R+'/drafts/sim/clusters-merged.json','utf8'));S.setClusters(CL);
const TAGS=['food_market','food_restaurant','cafe_alley','beauty_shopping','fashion_shopping','palace_history','kpop','night_view','nature_walk','han_river','museum_exhibit','performance','experience','rest'];
const DAYS=['day','2','3','4','5-6','7-9','10+'],WHO=['solo','couple','friends','kids','seniors'],VIS=['first','again','many'],PACE=['slow','normal','full'];
function rnd(seed){let s=seed;return ()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;}}
const r=rnd(7);const cnt={};const ex={};
function note(k,e){cnt[k]=(cnt[k]||0)+1; if(!ex[k]) ex[k]=e;}
let total=0;
for(let it=0;it<3000;it++){
  const k=3+Math.floor(r()*5); const tags=[...TAGS].sort(()=>r()-0.5).slice(0,k);
  const a={days:DAYS[Math.floor(r()*7)],who:WHO[Math.floor(r()*5)],visit:VIS[Math.floor(r()*3)],tags,pace:PACE[Math.floor(r()*3)]};
  const ps=S.plans(mods,a,{});
  ps.forEach((p,pi)=>{ total++;
    const n={day:1,'2':2,'3':3,'4':4,'5-6':5,'7-9':7,'10+':10}[a.days];
    const desc=JSON.stringify(a)+' plan'+pi+' '+p.days.map(d=>d.day+':'+d.blocks.map(b=>b.m.id+'@'+b.slot[0]).join('+')).join(' | ');
    if(p.days.length<n) note('일수보다 날이 적음(재료 부족으로 끊김)',desc);
    p.days.forEach((d,di)=>{
      if(!d.blocks.length) note('빈 날',desc);
      const cl=d.blocks.map(b=>CL[b.m.id]).filter(c=>c!=='any');
      const u=[...new Set(cl)];
      if(u.length>=3) note('하루 3개 이상 동네',desc);
      for(let i=2;i<cl.length;i++) if(cl[i]===cl[i-2]&&cl[i]!==cl[i-1]) note('하루 안 A→B→A 왕복',desc);
      const isLast=n>1&&di===n-1;
      if(isLast && d.blocks.some(b=>!b.m.rest)) note('마지막 날에 새 장소(페이지: 마지막 날 새 동네 넣지 말 것)',desc);
      if(isLast && d.blocks.length===0) note('마지막날 빔',desc);
      if((a.who==='kids'||a.who==='seniors') && d.blocks.some(b=>b.m.walk===3)) note('아이/어르신에 많이 걷는 곳(walk3)',desc);
      if(a.who==='kids' && d.blocks.some(b=>b.m.id==='euljiro-hipjiro-evening')) note('아이와 가족에 을지로 술집 골목',desc);
      if(a.who==='kids' && d.blocks.some(b=>b.m.id==='hongdae-r3-fashion'&&b.slot==='evening')) note('아이와 가족에 홍대 저녁',desc);
      if(d.blocks.some(b=>b.m.id==='national-museum-of-korea'&&b.slot==='evening')) note('박물관 저녁(수·토만 가능)',desc);
      if(d.blocks.some(b=>b.m.id==='cu-ramyun-library-hongdae') && !d.blocks.some(b=>CL[b.m.id]==='hongdae'&&b.m.id!=='cu-ramyun-library-hongdae')) note('CU 라면(짧은 체험)이 홍대 다른 곳 없이 혼자',desc);
      if(d.blocks.some(b=>b.m.id==='midday-hotel-break') && di===0 && n>1) note('도착일에 숙소 낮 휴식',desc);
      if(a.pace==='slow' && d.blocks.length>2) note('느긋하게인데 3곳 이상',desc);
      if(a.who==='solo' && d.blocks.some(b=>b.m.id==='korean-bbq-evening')) note('혼자인데 고깃집',desc);
      const ids=d.blocks.map(b=>b.m.id); if(ids.includes('gyeongbokgung-morning')&&ids.includes('hanbok-palace')) {}
      if(ids.filter(x=>CL[x]==='jongno'&&mods.find(m=>m.id===x).tags.includes('palace_history')).length>=3) note('하루 궁 관련 3곳 이상',desc);
    });
    const all=S.ids(p); if(new Set(all).size!==all.length) note('같은 곳 반복',desc);
    const tagHit=all.filter(id=>mods.find(m=>m.id===id).tags.some(t=>a.tags.includes(t))).length;
    if(all.length && tagHit/all.length<0.5 && pi===0) note('①관심 가득인데 고른 사진과 무관한 곳이 절반 넘음',desc);
  });
}
console.log('plans',total);for(const k in cnt) console.log(cnt[k],k,'\n   예:',ex[k].slice(0,600));
