const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
const errs=[];
async function run(a,name){const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/gibyeol-board/drafts/sim/index.html#'+encodeURIComponent(JSON.stringify(a)));await p.waitForTimeout(300);
console.log('==',name);console.log(await p.evaluate(()=>[...document.querySelectorAll('.day .dayh, .day .nm, .day .why, p.empty, .lead')].map(d=>d.innerText.replace(/\n/g,' ')).join(' / ')));
await p.screenshot({path:process.argv[2]+'/shots/'+name+'.png',fullPage:true});await p.close();}
await run({a:{days:'3',who:'kids',visit:'many',tags:['performance','nature_walk','han_river'],pace:'full'},opt:{avoid:['palace_history','food_market','food_restaurant','cafe_alley','beauty_shopping','fashion_shopping','kpop','night_view','museum_exhibit','experience'],skip:[],must:[]}},'empty');
await run({a:{days:'3',who:'kids',visit:'first',tags:['performance','nature_walk','han_river'],pace:'normal'},opt:{avoid:[],skip:[],must:[]}},'perf');
await run({a:{days:'2',who:'seniors',visit:'first',tags:['palace_history','museum_exhibit','rest'],pace:'slow'},opt:{avoid:[],skip:[],must:[]}},'seniors2');
console.log('ERR',errs);await b.close();})();
