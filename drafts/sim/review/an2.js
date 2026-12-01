const fs=require('fs');const R='/home/user/gibyeol-board';
const S=require(R+'/drafts/sim/sim-engine.js');
const mods=JSON.parse(fs.readFileSync(R+'/data/sim/modules-draft.json','utf8')).map(m=>{ if((m.tags||[]).includes('rest')) m.rest=true; if(m.id==='slow-last-morning') m.only_last=true; if(m.walk==null) m.walk=1; return m;});
const CL=JSON.parse(fs.readFileSync(R+'/drafts/sim/clusters.json','utf8'));S.setClusters(CL);
function show(a,opt){const ps=S.plans(mods,a,opt||{});console.log('\n=== ',JSON.stringify(a),JSON.stringify(opt||{}));
 ps.forEach((p,i)=>console.log(' plan'+i+' ('+p.days.length+'일)',p.days.map(d=>d.day+':'+d.blocks.map(b=>b.m.id+'['+CL[b.m.id]+'/'+b.slot[0]+']').join(' + ')).join('\n        ')));}
show({days:'7-9',who:'couple',visit:'first',tags:['palace_history','cafe_alley','night_view'],pace:'normal'});
show({days:'10+',who:'friends',visit:'again',tags:['food_market','cafe_alley','night_view'],pace:'slow'});
show({days:'3',who:'kids',visit:'first',tags:['han_river','performance','nature_walk'],pace:'normal'});
show({days:'4',who:'seniors',visit:'first',tags:['palace_history','museum_exhibit','food_market'],pace:'normal'});
show({days:'4',who:'kids',visit:'first',tags:['cafe_alley','food_market','kpop'],pace:'normal'});
show({days:'day',who:'solo',visit:'many',tags:['museum_exhibit','performance','nature_walk'],pace:'full'});
show({days:'3',who:'couple',visit:'first',tags:['kpop','performance','night_view'],pace:'normal'},{concert:true});
show({days:'4',who:'solo',visit:'first',tags:['beauty_shopping','fashion_shopping','kpop'],pace:'full'});
show({days:'2',who:'friends',visit:'first',tags:['palace_history','food_market','beauty_shopping'],pace:'normal'},{arriveEarly:true,leaveLate:true});
show({days:'5-6',who:'seniors',visit:'again',tags:['rest','palace_history','food_restaurant'],pace:'slow'},{lessWalk:true});
