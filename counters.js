/* counters.js — real visit and download counters, shown only after they pass a threshold.
   Until then the site shows honest fixed facts (tools, questions, languages).
   ---- Settings you may edit ---- */
const COUNTER = {
  url: 'https://trigpoint-counter.samehayman-gis.workers.dev',                 // the Worker address after publishing, e.g. 'https://trigpoint-counter.<name>.workers.dev'
  show: {                  // a number appears only once the REAL count reaches this
    visits: 5000,          // total visits
    total: 500,            // all downloads together (apps + free tools)
    app: 200,              // one app (Android + Windows + GitHub)
    tool: 100,             // one free tool
    week: 30               // "this week" line under the total
  }
};
/* -------------------------------- */
(function () {
  const L = () => (typeof currentLang !== 'undefined' && currentLang) || 'ar';
  const T = {
    ar: { visits: 'زيارة', dls: 'تحميل', week: 'تحميل هذا الأسبوع', tools: 'أداة مجانية', qs: 'سؤال في التطبيقات', langs: 'لغات', top: 'الأكثر تحميلًا' },
    en: { visits: 'visits', dls: 'downloads', week: 'downloads this week', tools: 'free tools', qs: 'questions across the apps', langs: 'languages', top: 'Most downloaded' },
    ur: { visits: 'وزٹس', dls: 'ڈاؤن لوڈز', week: 'اس ہفتے ڈاؤن لوڈز', tools: 'مفت ٹولز', qs: 'سوالات', langs: 'زبانیں', top: 'سب سے زیادہ ڈاؤن لوڈ' },
    tr: { visits: 'ziyaret', dls: 'indirme', week: 'bu hafta indirme', tools: 'ücretsiz araç', qs: 'soru', langs: 'dil', top: 'En çok indirilen' },
    fr: { visits: 'visites', dls: 'téléchargements', week: 'téléchargements cette semaine', tools: 'outils gratuits', qs: 'questions', langs: 'langues', top: 'Le plus téléchargé' },
    de: { visits: 'Besuche', dls: 'Downloads', week: 'Downloads diese Woche', tools: 'kostenlose Tools', qs: 'Fragen', langs: 'Sprachen', top: 'Meist geladen' },
    es: { visits: 'visitas', dls: 'descargas', week: 'descargas esta semana', tools: 'herramientas gratis', qs: 'preguntas', langs: 'idiomas', top: 'Más descargada' }
  };
  const t = k => (T[L()] || T.en)[k];
  /* round DOWN to a clean step so the shown number is never above the real one */
  function nice(n) { const step = n >= 100000 ? 10000 : n >= 10000 ? 1000 : n >= 1000 ? 500 : n >= 200 ? 100 : 50; return '+' + (Math.floor(n / step) * step).toLocaleString('en-US'); }
  const day = new Date().toISOString().slice(0, 10);
  function once(key, fn) { try { const s = 'tp-c:' + key; if (localStorage.getItem(s) === day) return; localStorage.setItem(s, day); } catch {} fn(); }
  function hit(k) { if (!COUNTER.url) return; once(k, () => { try { fetch(COUNTER.url + '/hit', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ k }), keepalive: true }).catch(() => {}); } catch {} }); }

  let S = null;
  const appTotal = id => S ? (S.counts[`dl:app:${id}:android`] || 0) + (S.counts[`dl:app:${id}:windows`] || 0) + (S.github[id] || 0) : 0;
  const toolTotal = id => S ? S.counts[`dl:tool:${id}`] || 0 : 0;
  const allTotal = () => { if (!S) return 0; let n = 0; for (const [k, v] of Object.entries(S.counts)) if (k.startsWith('dl:')) n += v; return n + Object.values(S.github).reduce((a, b) => a + b, 0); };
  const weekTotal = () => S ? Object.entries(S.week).filter(([k]) => k.startsWith('dl:')).reduce((a, [, v]) => a + v, 0) : 0;

  function statsHTML() {
    const items = [];
    const v = S ? S.counts.visit || 0 : 0, tot = allTotal();
    if (v >= COUNTER.show.visits) items.push([nice(v), t('visits')]);
    if (tot >= COUNTER.show.total) items.push([nice(tot), t('dls'), weekTotal() >= COUNTER.show.week ? `${weekTotal().toLocaleString('en-US')} ${t('week')}` : '']);
    /* honest fixed facts fill the strip until real numbers are big enough */
    const facts = [[String((window.FREE_TOOLS || []).length || 12), t('tools')], ['+3,000', t('qs')], ['7', t('langs')]];
    while (items.length < 3 && facts.length) items.push(facts.shift());
    return `<div class="stat-strip shell">${items.map(([n, l, s]) => `<div><b dir="ltr">${n}</b><span>${l}</span>${s ? `<small>${s}</small>` : ''}</div>`).join('')}</div>`;
  }
  function render() {
    const home = document.body.dataset.page === 'home';
    if (home) { let el = document.getElementById('stat-wrap'); if (!el) { el = document.createElement('div'); el.id = 'stat-wrap'; (document.getElementById('trust-wrap') || document.querySelector('.hero')).after(el); } el.innerHTML = statsHTML(); }
    /* tools page hero: swap the fixed numbers for real ones when they qualify */
    const ts = document.querySelector('.tools-stats');
    if (ts && S) { const tt = (window.FREE_TOOLS || []).reduce((a, x) => a + toolTotal(x.id), 0); if (tt >= COUNTER.show.total && !ts.querySelector('[data-real]')) ts.insertAdjacentHTML('afterbegin', `<span data-real><b dir="ltr">${nice(tt)}</b>${t('dls')}</span>`); }
    if (!S) return;
    /* per tool */
    const ranked = (window.FREE_TOOLS || []).map(x => [x.id, toolTotal(x.id)]).sort((a, b) => b[1] - a[1]);
    document.querySelectorAll('.tool-card').forEach(card => {
      const id = card.querySelector('[data-tool]')?.dataset.tool; const n = toolTotal(id); card.querySelector('.dl-badge')?.remove();
      if (n >= COUNTER.show.tool) card.querySelector('.tool-top')?.insertAdjacentHTML('beforeend', `<span class="dl-badge">${ranked[0][0] === id ? '★ ' + t('top') + ' · ' : '↓ '}<bdi>${nice(n)}</bdi></span>`);
    });
    /* per app: home cards + product page */
    document.querySelectorAll('.product-card').forEach(card => {
      const a = (typeof APPS !== 'undefined' ? APPS : []).find(x => card.querySelector(`a[href*="${x.slug}"]`)); if (!a) return; card.querySelector('.dl-badge')?.remove();
      const n = appTotal(a.id); if (n >= COUNTER.show.app) card.querySelector('.product-meta')?.insertAdjacentHTML('beforeend', `<span class="dl-badge">↓ <bdi>${nice(n)}</bdi> ${t('dls')}</span>`);
    });
    const app = typeof appFromPage === 'function' ? appFromPage() : null, dl = document.getElementById('download');
    if (app && dl) { document.querySelector('.dl-count')?.remove(); const n = appTotal(app.id); if (n >= COUNTER.show.app) dl.insertAdjacentHTML('beforebegin', `<p class="dl-count">↓ <bdi>${nice(n)}</bdi> ${t('dls')}</p>`); }
  }

  /* count real events */
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-device-download],[data-primary-dl],.mirror-row a,.mirror-toast a');
    if (a) { const app = typeof appFromPage === 'function' && appFromPage(); const p = (a.dataset.deviceDownload || a.dataset.primaryDl || (/\.apk|android/i.test(a.href + a.textContent) ? 'android' : 'windows')); if (app) hit(`dl:app:${app.id}:${p === 'android' ? 'android' : 'windows'}`); }
  });
  window.TPCount = hit;
  document.addEventListener('DOMContentLoaded', () => {
    hit('visit');
    render();
    if (COUNTER.url) fetch(COUNTER.url + '/stats').then(r => r.ok ? r.json() : null).then(d => { if (d && d.counts) { S = d; render(); } }).catch(() => {});
    if (typeof setLanguage === 'function') { const _s = setLanguage; setLanguage = function (l, s = true) { _s(l, s); setTimeout(render, 0); }; }
  });
})();
