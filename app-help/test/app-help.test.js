const { JSDOM } = require('jsdom');
const fs = require('fs'), path = require('path');
const dist = process.argv[2] || path.join(__dirname, '..', 'dist');
let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
async function run(app, cases) {
  const dom = new JSDOM('<!doctype html><html lang="ar"><head></head><body></body></html>', { runScripts: 'outside-only', url: 'https://localhost/' });
  const w = dom.window, posts = [];
  w.fetch = async (u, o) => { posts.push({ u, b: JSON.parse(o.body) }); return { ok: true, status: 200 }; };
  w.HTMLAnchorElement.prototype.click = function () { w.__opened = this.href; };
  for (const f of ['minisearch.min.js', 'tp-help-data.js', 'tp-help.js']) w.eval(fs.readFileSync(path.join(dist, app, f), 'utf8'));
  ok(!!w.TPHelp, app + ': TPHelp loaded');
  let bought = 0;
  w.TPHelp.open({ lang: 'ar', version: '1.0.0', platform: 'android', deviceId: 'AB12-CD34', whatsapp: '+20 111 903 4758', email: 'info@trigpointstudio.com', onBuy: () => bought++ });
  const box = w.document.querySelector('.tph');
  ok(box && !box.hidden && box.dir === 'rtl', app + ': opens, RTL in Arabic');
  ok(w.document.querySelectorAll('.tph-b .tph-chip').length >= 3, app + ': greeting shows popular questions');
  for (const [lang, q, want] of cases) {
    w.TPHelp.open({ lang });
    const before = w.document.querySelectorAll('.tph-b').length;
    w.TPHelp.ask(q);
    const msgs = w.document.querySelectorAll('.tph-b'), last = msgs[msgs.length - 1];
    const txt = last.querySelector('.tph-txt') ? last.querySelector('.tph-txt').textContent : last.textContent;
    const D = w.TPHELP_DATA, l = D.t[lang] ? lang : 'en';
    const got = Object.keys(D.t[l]).find(k => D.t[l][k][2] === txt) || Object.keys(D.t.en).find(k => D.t.en[k][2] === txt) || (/tph-chip/.test(last.innerHTML) && txt.length < 200 ? 'notSure?' : '?');
    ok(want === '*' ? got !== 'notSure?' : got === want || (want === 'notSure' && got === 'notSure?'), `${app} [${lang}] "${q}" -> ${got} (want ${want})`);
  }
  // no prices or offers anywhere in what users can read
  const shown = JSON.stringify(Object.values(w.TPHELP_DATA.t).map(o => Object.entries(o).filter(([k]) => k !== 'pay_eg').map(([, v]) => [v[0], v[2], v[3]])));
  const eg = JSON.stringify(Object.values(w.TPHELP_DATA.t).map(o => o.pay_eg));
  ok(!/\d{8,}|01[0125]\d{7}|خصم|LAUNCH10|discount/i.test(eg), app + ': Egypt answer has no wallet numbers or offers');
  const own = { 'baseline-pmp': '1,600', 'waypoint107': '1,750', 'benchmark-gisp': '1,950' }[app];
  ok(eg.includes(own) && ['1,600', '1,750', '1,950'].filter(x => x !== own).every(x => !eg.includes(x)), app + ': Egypt answer gives this app\'s own price in pounds (' + own + ')');
  ok(!/عايز|إزاي|بيرد|أيوه|لو إنت/.test(JSON.stringify(w.TPHELP_DATA.t.ar)), app + ': Arabic answers in simple Fusha');
  ok(!/\$\s?3[259]|35 دولار|32 دولار|39 دولار|خصم|فودافون|InstaPay|Vodafone|LAUNCH10/.test(shown), app + ': no prices, discounts or wallets in shown text');
  // buy button
  w.TPHelp.ask('بكام التطبيق');
  const buyBtn = [...w.document.querySelectorAll('[data-a="buy"]')].pop();
  ok(!!buyBtn, app + ': buy answer has the purchase-page button');
  if (buyBtn) { buyBtn.click(); ok(bought === 1 && w.document.querySelector('.tph').hidden, app + ': button calls onBuy and closes'); }
  // WhatsApp with device id
  w.TPHelp.open({ lang: 'ar' });
  w.document.querySelector('.tph-foot [data-a="wa"]').click();
  [...w.document.querySelectorAll('[data-a="go-wa"]')].pop().click();
  const m = decodeURIComponent((w.__opened || '').split('text=')[1] || '');
  ok(/^https:\/\/wa\.me\/201119034758\?/.test(w.__opened) && m.includes('AB12-CD34') && m.includes('1.0.0'), app + ': WhatsApp message has version and device ID');
  // feedback: needs stars, then queued + sent, unanswered included
  w.document.querySelector('.tph-foot [data-a="rate"]').click();
  let card = [...w.document.querySelectorAll('.tph-card')].pop();
  card.querySelector('[data-a="fb"]').click();
  ok(/النجوم/.test([...w.document.querySelectorAll('.tph-b')].pop().textContent), app + ': asks for stars first');
  card.querySelector('[data-a="star"][data-v="4"]').click();
  card.querySelector('textarea').value = 'محتاج أسئلة أكتر';
  card.querySelector('[data-a="fb"]').click();
  await new Promise(r => setTimeout(r, 50));
  ok(app !== 'baseline-pmp' || (posts[0] && posts[0].b.unanswered.includes('فين أحسن مطعم في القاهرة')), app + ': unanswered question goes with the rating');
  ok(posts.length === 1 && posts[0].b.stars === 4 && posts[0].b.app === app && Array.isArray(posts[0].b.unanswered), app + ': feedback posted ' + JSON.stringify(posts[0] && posts[0].b).slice(0, 160));
  ok(posts.length && posts[0].u === 'https://count.trigpointstudio.com/feedback', app + ': goes to the feedback endpoint');
  ok(!JSON.stringify(posts).includes('AB12-CD34'), app + ': device ID is not in the feedback');
  // Play build: buying and Egypt payment answers are left out
  w.TPHelp.open({ lang: 'ar', hideBuy: true });
  w.TPHelp.ask('ينفع ادفع بالجنيه المصري');
  const lastP = [...w.document.querySelectorAll('.tph-b')].pop().textContent;
  ok(!/فودافون|إنستاباي/.test(lastP), app + ': hideBuy hides the Egypt payment answer');
  for (const l of Object.keys(w.TPHELP_DATA.t)) {
    w.TPHelp.open({ lang: l, hideBuy: true });
    for (const q of ['ينفع ادفع بالجنيه المصري', 'how do I activate', 'activation code', 'كود التفعيل']) {
      w.TPHelp.ask(q);
      const lb = [...w.document.querySelectorAll('.tph-b')].pop(), cl = lb.cloneNode(true); [...cl.querySelectorAll('.tph-chip')].filter(c => /💬|✉️/.test(c.textContent)).forEach(c => c.remove()); const t = cl.textContent;
      if (/(دفع|ادفع|اطلب|واتساب|WhatsApp|\bpay|\border|Polar|payer|commande|pagar|pedido|ödeme|sipariş|zahlen|Bestell|ادائیگی|آرڈر)/i.test(t)) { ok(false, app + ' [' + l + '] Play answer mentions paying: ' + t.slice(0, 90)); }
    }
  }
  ok(true, app + ': Play answers say nothing about paying, in every language');
  w.TPHelp.open({ lang: 'ar', hideBuy: false });
  w.close();
}
(async () => {
  await run('baseline-pmp', [
    ['ar', 'ازاي افعل النسخة الكاملة', 'activate'], ['ar', 'غيرت موبايلي هنقل الترخيص ازاي', 'transfer'], ['ar', 'التطبيق بيشتغل من غير نت؟', 'offline'],
    ['ar', 'ايه هو مؤشر CPI', 'pmp_cpi'], ['en', 'what is the critical path', 'pmp_critical'], ['en', 'do you have a discount code', 'buy'],
    ['fr', 'comment activer la version complète', 'activate'], ['ar', 'فين أحسن مطعم في القاهرة', 'notSure'],
    ['ar', 'ينفع ادفع بالجنيه المصري', 'pay_eg'], ['ar', 'انا من مصر ادفع ازاي فودافون كاش', 'pay_eg'], ['en', 'can I pay in egyptian pounds', 'pay_eg']]);
  await run('waypoint107', [
    ['ar', 'ايه الفرق بين AGL و MSL', 'wp_agl'], ['ar', 'ازاي اطلع رخصة درون في السعودية', 'sa_license'], ['ur', 'ایکٹیویشن کیسے کریں', 'activate'],
    ['en', 'how do I read a METAR', 'wp_metar'], ['ar', 'عايز كود خصم', 'buy'], ['ar', 'ادفع بانستاباي ازاي', 'pay_eg']]);
  await run('benchmark-gisp', [
    ['ar', 'الفرق بين الداتم والإسقاط', 'gisp_datum'], ['en', 'raster vs vector', 'gisp_raster'], ['ar', 'كام جهاز اقدر استخدم عليه', 'devices']]);
  console.log(fails ? `\n${fails} FAILED` : '\nALL PASSED'); process.exit(fails ? 1 : 0);
})();
