/* Runs a real app build (its www folder, with tp-help added) and checks the support-page box:  node test/in-app.test.js <www folder> <name> */
const { JSDOM, ResourceLoader } = require('jsdom'); const fs=require('fs'),path=require('path');
const root=process.argv[2], app=process.argv[3];
class L extends ResourceLoader{fetch(url){const u=new URL(url);if(u.hostname!=='localhost')return null;const f=path.join(root,decodeURIComponent(u.pathname));return Promise.resolve(fs.existsSync(f)&&fs.statSync(f).isFile()?fs.readFileSync(f):Buffer.from(''))}}
const posts=[];
const dom=new JSDOM(fs.readFileSync(path.join(root,'index.html'),'utf8'),{url:'http://localhost/index.html',runScripts:'dangerously',resources:new L(),pretendToBeVisual:true,beforeParse(w){
 w.fetch=(u,o)=>{if(String(u).includes('/feedback')){posts.push({u,b:JSON.parse(o.body)});return Promise.resolve({ok:true,status:200})}return Promise.reject(new Error('offline'))};
 w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){}});w.IntersectionObserver=class{observe(){}disconnect(){}};w.HTMLElement.prototype.scrollIntoView=function(){};w.scrollTo=()=>{};
 w.speechSynthesis={getVoices:()=>[],speak(){},cancel(){},addEventListener(){}};w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;try{Object.defineProperty(w,'crypto',{value:require('crypto').webcrypto})}catch(e){}
 w.HTMLAnchorElement.prototype.click=function(){w.__opened=this.href}}});
const w=dom.window;const errs=[];w.addEventListener('error',e=>errs.push(e.message));
const wait=ms=>new Promise(r=>setTimeout(r,ms));let fails=0;const ok=(c,m)=>{if(!c)fails++;console.log((c?'ok   ':'FAIL ')+app+': '+m)};
(async()=>{await wait(2500);const d=w.document;
 for(let i=0;i<6;i++){const f=d.querySelector('[data-act=pickc],[data-act=pickbp],[data-act=start-trial],[data-act=onb-skip]');if(!f)break;f.click();await wait(500)}
 w.location.hash='#support';await wait(1200);
 const box=d.querySelector('.tph-entry');ok(!!box,'entry box on the support page');
 ok(box&&box.closest('main')&&box.previousElementSibling&&box.previousElementSibling.classList.contains('page-head'),'box sits under the page title');
 ok(!w.TPHelp,'assistant files not loaded before tapping');
 box.querySelector('[data-tph=ask]').click();for(let i=0;i<30&&!w.TPHelp;i++)await wait(100);await wait(200);
 ok(!!w.TPHelp&&!d.querySelector('.tph').hidden,'tapping opens the assistant');
 w.TPHelp.ask('ازاي افعل النسخة الكاملة');await wait(100);
 const last=[...d.querySelectorAll('.tph-b')].pop();ok(/التفعيل|الإيصال|كود|ترخيص/.test(last.textContent),'activation question answered: '+last.textContent.slice(0,70));
 w.TPHelp.ask('ينفع ادفع بالجنيه المصري');await wait(100);ok(/فودافون كاش/.test([...d.querySelectorAll('.tph-b')].pop().textContent),'Egypt payment answer');
 d.querySelector('.tph-foot [data-a="wa"]').click();[...d.querySelectorAll('[data-a="go-wa"]')].pop().click();
 const msg=decodeURIComponent(String(w.__opened||'').split('text=')[1]||'');console.log('      WA msg:',msg.replace(/\n/g,' | '));
 const sup=decodeURIComponent((d.querySelector('main a[href^="https://wa.me/"]').getAttribute('href').split('text=')[1]||''));
 const dev=(sup.match(/(?:[A-Z]{2}-)?[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}(?:-[A-Z0-9]{4})?/)||[''])[0];
 ok(dev&&msg.includes(dev),'WhatsApp message carries the device ID '+dev);ok(/\d+\.\d+\.\d+/.test(msg),'and the version');
 w.TPHelp.close();box.querySelector('[data-tph=rate]').click();await wait(200);
 const card=[...d.querySelectorAll('.tph-card')].pop();ok(card&&card.querySelector('.tph-stars'),'rate button opens the rating form');
 card.querySelector('[data-a="star"][data-v="5"]').click();card.querySelector('textarea').value='test';card.querySelector('[data-a="fb"]').click();await wait(100);
 ok(posts.length===1&&posts[0].b.stars===5,'rating posted: '+JSON.stringify(posts[0]&&posts[0].b).slice(0,120));
 ok(!JSON.stringify(posts).includes(dev),'device ID not in the rating');
 if(d.querySelector('a[href="#buy"]')){w.TPHelp.close();w.location.hash='#buy';await wait(1200);ok(!!d.querySelector('main .tph-entry'),'entry box on the purchase page too')}
 const cfg=w.APP_CONFIG||w.W107_CONFIG;cfg.channel='play';w.TPHelp.close();w.location.hash='#support';await wait(800);
 d.querySelector('main .tph-entry [data-tph=ask]').click();await wait(300);w.TPHelp.ask('ينفع ادفع بالجنيه المصري');await wait(100);
 ok(!/فودافون/.test([...d.querySelectorAll('.tph-b')].pop().textContent),'Play build (config channel "play"): no Egypt payment answer');
 w.TPHelp.ask('ازاي اشتري النسخة الكاملة');await wait(100);ok(!d.querySelector('.tph [data-a="buy"]:not([hidden])')||![...d.querySelectorAll('.tph-b')].pop().querySelector('[data-a="buy"]'),'Play build: no purchase-page button');
 delete cfg.channel;w.TPHelp.close();
 w.location.hash='#home';await wait(800);ok(!d.querySelector('main .tph-entry'),'no box on other pages');
 const bad=errs.filter(e=>!/scrollTo|Not implemented/.test(e));ok(!bad.length,'no script errors '+bad.join(';').slice(0,200));
 console.log(fails?fails+' FAILED':'ALL PASSED');process.exit(fails?1:0)})();
