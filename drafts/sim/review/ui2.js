const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:390,height:844}})).newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));
const a={a:{days:'4',who:'seniors',visit:'first',tags:['palace_history','museum_exhibit','food_market'],pace:'normal'},opt:{avoid:[],skip:[],must:[]}};
await p.goto('file:///home/user/gibyeol-board/drafts/sim/index.html#'+encodeURIComponent(JSON.stringify(a)));
await p.waitForTimeout(300);
const n=await p.locator('details.blk').count();
for(let i=0;i<n;i++) await p.locator('details.blk summary').nth(i).click();
const txt=await p.evaluate(()=>[...document.querySelectorAll('details.blk')].map(d=>d.innerText).join('\n-----\n'));
console.log(txt.slice(0,9000));
await p.locator('details.blk').nth(1).scrollIntoViewIfNeeded();
await p.screenshot({path:process.argv[2]+'/shots/blk.png'});
// links
const links=await p.evaluate(()=>[...new Set([...document.querySelectorAll('a')].map(a=>a.getAttribute('href')))]);
console.log('LINKS',links);
// empty plan test: avoid all tags
const a2={a:{days:'3',who:'kids',visit:'many',tags:['performance','nature_walk','han_river'],pace:'full'},opt:{avoid:['palace_history','food_market','food_restaurant','cafe_alley','beauty_shopping','fashion_shopping','kpop','night_view','museum_exhibit','experience'],skip:[],must:[]}};
await p.goto('file:///home/user/gibyeol-board/drafts/sim/index.html#'+encodeURIComponent(JSON.stringify(a2)));await p.waitForTimeout(300);
console.log('EMPTYTEST',await p.evaluate(()=>[...document.querySelectorAll('.day,.empty')].map(d=>d.innerText.replace(/\n/g,' | ').slice(0,300)).join('\n')));
await p.screenshot({path:process.argv[2]+'/shots/empty.png',fullPage:true});
console.log('ERR',errs);await b.close();})();
