/* learn.js — the guide pages under /learn/: practice quizzes, EVM calculator, land-area calculator.
   Everything runs in the browser; nothing is sent anywhere. */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const lang=document.documentElement.lang||'en';
const T=(window.LP_T||{});
const fmt=(n,d=2)=>Number.isFinite(n)?n.toLocaleString('en-US',{maximumFractionDigits:d,minimumFractionDigits:0}):'—';

/* Quizzes: each <li class="lq-q" data-a="i"> holds option buttons and a hidden explanation. */
$$('.lq').forEach(q=>{
  const items=$$('.lq-q',q),out=$('.lq-score',q);let done=0,right=0;
  items.forEach(li=>{
    const a=+li.dataset.a,btns=$$('.lq-opt',li);
    btns.forEach((b,i)=>b.addEventListener('click',()=>{
      if(li.classList.contains('answered'))return;
      li.classList.add('answered');done++;
      btns.forEach((x,j)=>{x.disabled=true;if(j===a)x.classList.add('ok')});
      if(i===a){right++;li.classList.add('is-ok')}else{b.classList.add('bad');li.classList.add('is-bad')}
      const w=$('.lq-why',li);if(w)w.hidden=false;
      if(out){out.hidden=false;out.textContent=(T.score||'{r} / {n}').replace('{r}',right).replace('{n}',items.length)+(done===items.length?' — '+(right/items.length>=(+q.dataset.pass||0.7)?(T.pass||'✓'):(T.again||'')):'')}
    }));
  });
  const reset=$('.lq-reset',q);
  if(reset)reset.addEventListener('click',()=>{done=right=0;items.forEach(li=>{li.className='lq-q';$$('.lq-opt',li).forEach(x=>{x.disabled=false;x.classList.remove('ok','bad')});const w=$('.lq-why',li);if(w)w.hidden=true});if(out)out.hidden=true;q.scrollIntoView({behavior:'smooth'})});
});

const numberInput=el=>{
  const raw=el.value.trim();
  return /^(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d*)?$|^\.\d+$/.test(raw)?Number(raw.replace(/,/g,'')):NaN;
};
function clearResults(root){
  $$('[data-o]',root).forEach(el=>{el.textContent='-';el.classList.remove('good','bad')});
}

/* EVM calculator */
const evm=$('#evm');
if(evm){
  const v=id=>numberInput($('#'+id,evm));
  const run=()=>{
    const BAC=v('bac'),PV=v('pv'),EV=v('ev'),AC=v('ac');
    if(![BAC,PV,EV,AC].every(Number.isFinite)||BAC<=0)return clearResults(evm);
    /* No division by zero: with AC = 0 there is no CPI, so no CPI-based forecast (EAC, ETC, VAC). */
    const CV=EV-AC,SV=EV-PV,CPI=AC>0?EV/AC:NaN,SPI=PV>0?EV/PV:NaN,EAC=Number.isFinite(CPI)&&CPI>0?BAC/CPI:NaN,ETC=EAC-AC,VAC=BAC-EAC,TCPI=BAC>AC?(BAC-EV)/(BAC-AC):NaN;
    const set=(k,x,d,good)=>{const el=$('[data-o="'+k+'"]',evm);if(!el)return;el.textContent=fmt(x,d);el.className=Number.isFinite(x)?(good===undefined?'':(good?'good':'bad')):''};
    set('cv',CV,2,CV>=0);set('sv',SV,2,SV>=0);set('cpi',CPI,3,CPI>=1);set('spi',SPI,3,SPI>=1);
    set('eac',EAC,2);set('etc',ETC,2);set('vac',VAC,2,VAC>=0);set('tcpi',TCPI,3,TCPI<=1);
    const s=$('[data-o="say"]',evm);
    if(s){
      const notes=[];
      if(Number.isFinite(CPI)&&Number.isFinite(SPI))notes.push((CPI>=1?T.under:T.over)+' '+(SPI>=1?T.ahead:T.behind));
      if(!(AC>0))notes.push(T.noAC||'');else if(!(CPI>0))notes.push(T.noEV||'');
      if(!(PV>0))notes.push(T.noPV||'');
      s.textContent=notes.filter(Boolean).join(' ');
    }
  };
  $$('input',evm).forEach(i=>i.addEventListener('input',run));run();
}

/* Land-area calculator: value + unit -> every unit; or a polygon from projected coordinates. */
const area=$('#area');
if(area){
  const U={};$$('[data-u]',area).forEach(r=>U[r.dataset.u]=parseFloat(r.dataset.m2));
  const show=m2=>$$('[data-u]',area).forEach(r=>{$('output',r).textContent=fmt(m2/U[r.dataset.u],4)});
  const val=$('#area-v',area),unit=$('#area-u',area);
  const run=()=>{const x=numberInput(val);show(Number.isFinite(x)?x*U[unit.value]:NaN)};
  val.addEventListener('input',run);unit.addEventListener('change',run);run();
  const poly=$('#area-xy',area),pbtn=$('#area-calc',area),pout=$('#area-xy-out',area);
  if(poly&&pbtn)pbtn.addEventListener('click',()=>{
    const pts=poly.value.split(/\n/).map(l=>l.trim()).filter(Boolean).map(l=>l.split(/\s*[,;]\s*|\s+/).map(x=>x===''?NaN:Number(x)));
    const reject=msg=>{val.value='';show(NaN);pout.textContent=msg};
    if(pts.some(p=>p.length!==2||!p.every(Number.isFinite)))return reject('⚠ X, Y');
    const same=(a,b)=>a[0]===b[0]&&a[1]===b[1];
    if(pts.length>1&&same(pts[0],pts.at(-1)))pts.pop();
    if(pts.length<3)return reject(T.need3||'3+');
    const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
    const overlaps=(a,b,c,d)=>Math.max(Math.min(a,b),Math.min(c,d))<=Math.min(Math.max(a,b),Math.max(c,d));
    const n=pts.length;
    for(let i=0;i<n;i++){
      const a=pts[i],b=pts[(i+1)%n];
      if(same(a,b))return reject('⚠');
      for(let j=i+2;j<n;j++){
        if(i===0&&j===n-1)continue;
        const c=pts[j],d=pts[(j+1)%n];
        if(overlaps(a[0],b[0],c[0],d[0])&&overlaps(a[1],b[1],c[1],d[1])
           &&cross(a,b,c)*cross(a,b,d)<=0&&cross(c,d,a)*cross(c,d,b)<=0)return reject('⚠ ×');
      }
    }
    let s=0,per=0;for(let i=0;i<pts.length;i++){const [x1,y1]=pts[i],[x2,y2]=pts[(i+1)%pts.length];s+=cross(pts[0],pts[i],pts[(i+1)%n]);per+=Math.hypot(x2-x1,y2-y1)}
    if(!s||!Number.isFinite(s))return reject("⚠");
    const m2=Math.abs(s)/2;val.value=String(Math.round(m2*1000)/1000);unit.value='m2';run();
    pout.textContent=(T.polyOut||'{a} m² · {p} m').replace('{a}',fmt(m2,3)).replace('{p}',fmt(per,3));
  });
}

/* Survey flight planner: GSD, footprint, photo and line spacing, photo count, height for a target GSD. */
const gsd=$('#gsd');
if(gsd){
  const v=id=>numberInput($('#'+id,gsd));
  const o=(k,x,d)=>{const el=$('[data-o="'+k+'"]',gsd);if(el)el.textContent=fmt(x,d)};
  const run=()=>{
    const sw=v('g-sw'),f=v('g-f'),iw=v('g-iw'),ih=v('g-ih'),h=v('g-h'),fo=v('g-fo')/100,so=v('g-so')/100,ha=v('g-ha'),tg=v('g-tg');
    if(![sw,f,iw,ih,h].every(x=>Number.isFinite(x)&&x>0)||!Number.isInteger(iw)||!Number.isInteger(ih)
       ||![fo,so].every(x=>x>=0&&x<1))return clearResults(gsd);
    const g=sw*h*100/(f*iw);
    const W=g*iw/100,H=g*ih/100;
    const dp=H*(1-fo),dl=W*(1-so);
    o('gsd',g,2);o('fw',W,1);o('fh',H,1);o('dp',dp,1);o('dl',dl,1);
    o('n',ha>0&&dp>0&&dl>0?Math.ceil(ha*10000/(dp*dl)):NaN,0);
    o('ht',tg>0?tg*f*iw/(sw*100):NaN,1);
  };
  $$('input',gsd).forEach(i=>i.addEventListener('input',run));
  run();
}

/* PERT three-point estimate: beta (PERT) and triangular means, standard deviation and ranges. */
const pert=$('#pert');
if(pert){
  const v=id=>numberInput($('#'+id,pert));
  const o=(k,x,d)=>{const el=$('[data-o="'+k+'"]',pert);if(el)el.textContent=fmt(x,d)};
  const run=()=>{const O=v('p-o'),M=v('p-m'),P=v('p-p');
    if(![O,M,P].every(Number.isFinite)||O>M||M>P)return clearResults(pert);
    const E=(O+4*M+P)/6,T3=(O+M+P)/3,sd=(P-O)/6;
    o('e',E,2);o('t',T3,2);o('sd',sd,2);o('var',sd*sd,2);
    o('r1a',E-sd,2);o('r1b',E+sd,2);o('r2a',E-2*sd,2);o('r2b',E+2*sd,2);o('r3a',E-3*sd,2);o('r3b',E+3*sd,2)};
  $$('input',pert).forEach(i=>i.addEventListener('input',run));run();
}

/* App buttons: open the product page in this page's language (kept by urllang.js for ur/tr/fr/de/es). */
$$('a[data-app]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('afaqware-language',lang)}catch(e){}}));
const y=$('#year');if(y)y.textContent=new Date().getFullYear();
})();
