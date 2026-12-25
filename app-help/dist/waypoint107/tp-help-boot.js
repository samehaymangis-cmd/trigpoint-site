/* Trigpoint Studio: puts the help assistant and the rating form into an app with one line in index.html,
   with no change to the app's own code:
     <script src="tp-help/tp-help-boot.js" defer></script>
   It adds a small box to the support page (and the purchase page where the app has one) with two buttons:
   «Ask the assistant» and «Rate the app». The assistant's files (search library, answers, panel) load only when tapped.
   Version and device ID are read from the support page's own WhatsApp message, the contact numbers from the app's config.
   Google Play build: found from APP_CONFIG.channel (or W107_CONFIG.channel) === "play", or set window.TPHELP_PLAY = true before this file. */
(function () {
'use strict';
const BASE = (document.currentScript && document.currentScript.src || '').replace(/[^/]*$/, '');
const T = {
  ar: { h: 'لديك سؤال؟', p: 'يجيب المساعد فوراً عن أسئلة التفعيل والشراء ونقل الترخيص واستخدام التطبيق، حتى دون إنترنت.', pp: 'يجيب المساعد فوراً عن أسئلة التفعيل ونقل الترخيص واستخدام التطبيق، حتى دون إنترنت.', ask: '💬 اسأل المساعد', rate: '⭐ قيّم التطبيق' },
  en: { h: 'Got a question?', p: 'The assistant answers questions about activation, buying, moving your license and using the app instantly, even offline.', pp: 'The assistant instantly answers questions about activation, moving your license and using the app, even offline.', ask: '💬 Ask the assistant', rate: '⭐ Rate the app' },
  ur: { h: 'کوئی سوال ہے؟', p: 'اسسٹنٹ ایکٹیویشن، خریداری، لائسنس منتقلی اور ایپ کے استعمال کے سوالوں کا فوری جواب دیتا ہے، انٹرنیٹ کے بغیر بھی۔', pp: 'اسسٹنٹ ایکٹیویشن، لائسنس منتقلی اور ایپ کے استعمال کے سوالوں کا فوری جواب دیتا ہے، انٹرنیٹ کے بغیر بھی۔', ask: '💬 اسسٹنٹ سے پوچھیں', rate: '⭐ ایپ کو ریٹ کریں' },
  tr: { h: 'Bir sorunuz mu var?', p: 'Asistan etkinleştirme, satın alma, lisans taşıma ve uygulama kullanımı sorularını anında yanıtlar, internetsiz bile.', pp: 'Asistan etkinleştirme, lisans taşıma ve uygulama kullanımıyla ilgili soruları çevrimdışı bile anında yanıtlar.', ask: '💬 Asistana sor', rate: '⭐ Uygulamayı değerlendir' },
  fr: { h: 'Une question ?', p: 'L’assistant répond tout de suite sur l’activation, l’achat, le transfert de licence et l’utilisation de l’appli, même hors ligne.', pp: 'L’assistant répond tout de suite aux questions sur l’activation, le transfert de licence et l’utilisation de l’appli, même hors ligne.', ask: '💬 Demander à l’assistant', rate: '⭐ Noter l’appli' },
  de: { h: 'Eine Frage?', p: 'Der Assistent beantwortet Fragen zu Aktivierung, Kauf, Lizenzumzug und Nutzung der App sofort, auch offline.', pp: 'Der Assistent beantwortet sofort Fragen zu Aktivierung, Lizenzumzug und Nutzung der App, auch offline.', ask: '💬 Assistent fragen', rate: '⭐ App bewerten' },
  es: { h: '¿Tienes una pregunta?', p: 'El asistente responde al instante sobre activación, compra, traslado de licencia y uso de la app, incluso sin internet.', pp: 'El asistente responde al instante preguntas sobre la activación, el traslado de la licencia y el uso de la app, incluso sin conexión.', ask: '💬 Preguntar al asistente', rate: '⭐ Valorar la app' }
};
const lang = () => String(document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
const tx = (k) => (T[lang()] || T.en)[k];
const cfg = () => { const c = window.APP_CONFIG || window.W107_CONFIG || {}; return c.support || {}; };
const route = () => (location.hash || '#').slice(1).split(/[/?]/)[0];
/* Google Play build: the buying and Egypt-payment answers are left out. Baseline 1.0.0 keeps PLAY private, so read the config. */
const play = () => window.TPHELP_PLAY === true || ['APP_CONFIG', 'W107_CONFIG'].some(k => window[k] && String(window[k].channel || '').toLowerCase() === 'play');
/* version, device ID: the support page's own WhatsApp message already carries them */
function facts() {
  const a = document.querySelector('a[href^="https://wa.me/"]'), out = { version: '', deviceId: '' };
  let m = ''; try { m = a ? decodeURIComponent((a.getAttribute('href').split('text=')[1] || '')) : ''; } catch (e) {}
  const v = m.match(/\bv?(\d+\.\d+\.\d+)\b/); if (v) out.version = v[1];
  const d = m.match(/\b(?:[A-Z]{2}-)?[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}(?:-[A-Z0-9]{4})?\b/);   // WP-XXXX-XXXX-XXXX, BG-…, XXXX-XXXX-XXXX-XXXX
  if (d) out.deviceId = d[0];
  if (!out.version) { const c = document.querySelector('.ver-chip .num'); if (c) out.version = c.textContent.replace(/^v/, '').trim(); }
  return out;
}
const platform = () => /Android/i.test(navigator.userAgent) ? 'android' : /Windows|Electron/i.test(navigator.userAgent) ? 'windows' : 'web';
let loading = null;
function load() {
  if (window.TPHelp) return Promise.resolve();
  if (loading) return loading;
  const one = (f) => new Promise((ok, no) => { const s = document.createElement('script'); s.src = BASE + f; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  loading = one('minisearch.min.js').then(() => one('tp-help-data.js')).then(() => one('tp-help.js'));
  return loading;
}
function opts() {
  const f = facts(), c = cfg();
  return { lang: lang(), version: f.version, deviceId: f.deviceId, platform: platform(), whatsapp: c.whatsapp || '', email: c.email || '',
    hideBuy: play(), onBuy: () => { if (document.querySelector('a[href="#buy"]')) location.hash = '#buy'; else location.hash = '#support'; } };
}
function go(what) { load().then(() => what === 'rate' ? window.TPHelp.rate(opts()) : window.TPHelp.open(opts())).catch(() => {}); }
function place() {
  const r = route();
  if (r !== 'support' && r !== 'buy') return;
  const main = document.querySelector('main .wrap') || document.querySelector('main');
  if (!main || main.querySelector('.tph-entry')) return;
  const head = main.querySelector('.page-head');
  const box = document.createElement('div');
  box.className = 'panel stack tph-entry';
  box.innerHTML = `<h2 style="margin:0">${tx('h')}</h2><p class="small muted" style="margin:0">${tx(play() ? 'pp' : 'p')}</p>
    <div class="row" style="gap:8px;flex-wrap:wrap"><button type="button" class="btn primary" data-tph="ask">${tx('ask')}</button><button type="button" class="btn" data-tph="rate">${tx('rate')}</button></div>`;
  box.style.marginBottom = '14px';
  box.addEventListener('click', (e) => { const b = e.target.closest('[data-tph]'); if (b) go(b.dataset.tph); });
  if (head && head.parentNode === main) head.after(box); else main.prepend(box);
}
let t = 0;
const later = () => { clearTimeout(t); t = setTimeout(place, 60); };
function start() {
  const app = document.getElementById('app') || document.body;
  new MutationObserver(later).observe(app, { childList: true, subtree: true });
  window.addEventListener('hashchange', later);
  later();
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
window.TPHelpBoot = { open: () => go('ask'), rate: () => go('rate') };
})();
