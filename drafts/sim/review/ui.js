const {chromium}=require('playwright');const SP=process.argv[2];
(async()=>{
const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1});
const page=await ctx.newPage();const errs=[];const failed=[];
page.on('pageerror',e=>errs.push('pageerror: '+e.message));page.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text());});
page.on('requestfailed',r=>failed.push(r.url().slice(0,80)+' '+(r.failure()&&r.failure().errorText)));
page.on('response',r=>{if(r.status()>=400)failed.push(r.status()+' '+r.url().slice(0,80));});
const combos=[
 ['3일','친구','처음',['시장·길거리 음식','카페·골목','뷰티 쇼핑'],'보통'],
 ['4일','아이와 가족','처음',['카페·골목','시장·길거리 음식','K팝·한류'],'보통'],
 ['당일','혼자','여러 번',['전시·박물관','공연','산·공원 산책'],'꽉 채워서'],
 ['10일 이상','연인·부부','2~3번째',['야경','고궁·옛길','맛집·식당','한강','찜질방·체험','쉬는 시간','옷 쇼핑'],'느긋하게'],
 ['1박 2일','어르신과 가족','처음',['고궁·옛길','전시·박물관','쉬는 시간'],'느긋하게'],
 ['7~9일','혼자','처음',['K팝·한류','뷰티 쇼핑','옷 쇼핑','야경'],'꽉 채워서'],
 ['5~6일','친구','여러 번',['한강','공연','산·공원 산책'],'보통'],
 ['4일','어르신과 가족','2~3번째',['맛집·식당','고궁·옛길','시장·길거리 음식'],'보통'],
];
const out=[];
for(let ci=0;ci<combos.length;ci++){const c=combos[ci];
 await page.goto('file:///home/user/gibyeol-board/drafts/sim/index.html');
 await page.click('text=시작하기');
 const clickBtn=async t=>{await page.locator('button.btn',{hasText:t}).first().click();};
 await page.locator('button.btn').filter({hasText:new RegExp('^'+c[0].replace(/[~]/g,'\\~'))}).first().click();
 await clickBtn(c[1]); await clickBtn(c[2]);
 for(const t of c[3]) await page.locator('button.ph',{hasText:t}).first().click();
 const nextDisabled=await page.locator('button.main').isDisabled();
 await page.click('button.main');
 await clickBtn(c[4]);
 await page.waitForTimeout(200);
 const res={combo:c.join(' / '),nextDisabled};
 for(let t=0;t<3;t++){
  await page.locator('button.tab').nth(t).click(); await page.waitForTimeout(100);
  res['tab'+t]=await page.evaluate(()=>[...document.querySelectorAll('.day')].map(d=>d.querySelector('.dayh').innerText.replace(/\n/g,' ')+' :: '+[...d.querySelectorAll('.blk summary')].map(s=>s.innerText.replace(/\n/g,' ¦ ')).join(' || ')));
 }
 res.conn=await page.evaluate(()=>[...document.querySelectorAll('.conn a')].map(a=>a.innerText.split('\n')[0]));
 res.opts=await page.evaluate(()=>[...document.querySelectorAll('details.more .opt button')].map(b=>b.innerText+(b.disabled?'[disabled]':'')));
 res.hash=(await page.evaluate(()=>location.hash)).length;
 res.empty=await page.evaluate(()=>[...document.querySelectorAll('.empty')].map(e=>e.innerText));
 // overflow check
 res.overflow=await page.evaluate(()=>{const W=document.documentElement.clientWidth;return [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>W+1&&r.width>0;}).slice(0,5).map(e=>e.tagName+'.'+e.className+' '+(e.innerText||'').slice(0,30));});
 await page.screenshot({path:SP+'/shots/c'+ci+'-result.png',fullPage:false});
 out.push(res);
}
// open first block detail & more panel on last combo
await page.locator('details.blk summary').first().click();
await page.screenshot({path:SP+'/shots/detail.png',fullPage:false});
await page.locator('details.more summary').click();
await page.screenshot({path:SP+'/shots/more.png'});
await page.locator('details.more button.back').click();
await page.waitForTimeout(100);
await page.screenshot({path:SP+'/shots/more-all.png',fullPage:false});
// toggle each option
const before=await page.evaluate(()=>document.querySelector('.day').innerText.length);
const optBtns=await page.locator('details.more .opt').first().locator('button').count();
for(let i=0;i<optBtns;i++){const btn=page.locator('details.more .opt').first().locator('button').nth(i); if(await btn.isDisabled()) continue; await btn.click(); await page.waitForTimeout(50);}
out.push({afterToggleAll:await page.evaluate(()=>[...document.querySelectorAll('.day')].map(d=>d.querySelector('.dayh').innerText.replace(/\n/g,' ')+' :: '+[...d.querySelectorAll('.blk .nm')].map(s=>s.innerText).join(' + ')))});
// reload with hash -> persists?
const url=page.url(); await page.goto('about:blank'); await page.goto(url); await page.waitForTimeout(200);
out.push({reloadHasResult:await page.locator('h1').innerText()});
// back button from Q1 & chip edit
await page.locator('.chip').first().click(); await page.waitForTimeout(50);
out.push({chipEditTitle:await page.locator('h2').innerText()});
// photo cap 7 test
await page.goto('file:///home/user/gibyeol-board/drafts/sim/index.html'); await page.click('text=시작하기');
await page.locator('button.btn').first().click();await page.locator('button.btn').first().click();await page.locator('button.btn').first().click();
const n=await page.locator('button.ph').count(); for(let i=0;i<n;i++) await page.locator('button.ph').nth(i).click();
out.push({photoCount:n, selectedAfterAll:await page.locator('button.ph.on').count(), lead:await page.locator('p.lead').innerText()});
await page.screenshot({path:SP+'/shots/photos.png',fullPage:true});
console.log(JSON.stringify(out,null,1));console.log('ERRORS',errs);console.log('FAILED',[...new Set(failed)].slice(0,20));
await b.close();})();
