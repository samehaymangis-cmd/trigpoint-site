/* Renders every page in Arabic and in English with jsdom and prints JSON for stamp.py.
   Not part of the website. Run from anywhere: node scripts/prerender/render.cjs <repoRoot> <page> [<page> ...] */
'use strict';
const path = require('path'), fs = require('fs');
const { JSDOM, VirtualConsole } = require('jsdom');
const root = path.resolve(process.argv[2] || '.');
const pages = process.argv.slice(3);
const BOXES = ['product-grid', 'steps-grid', 'product-content', 'tools-content', 'tool-content'];
const LANGS = (process.env.TP_LANGS || 'ar,en').split(',');
const PACKS = ['ur', 'tr', 'fr', 'de', 'es'];
const stripPr = s => s.replace(/<!--pr-->[\s\S]*?<!--\/pr-->/g, '');

function render(rel, lang) {
  return new Promise(resolve => {
    const file = path.join(root, rel);
    let html = stripPr(fs.readFileSync(file, 'utf8'));
    html = html.replace(/<html\b/, `<html data-url-lang="${lang}"`);
    if (PACKS.includes(lang)) html = html.replace('</body>', `<script defer src="i18n/${lang}.js"></script></body>`);
    const errors = [];
    const vc = new VirtualConsole();
    vc.on('jsdomError', e => errors.push(String(e.message || e).slice(0, 160)));
    const dom = new JSDOM(html, {
      url: 'file://' + file, runScripts: 'dangerously', resources: 'usable', pretendToBeVisual: true, virtualConsole: vc,
      beforeParse(w) {
        Object.defineProperty(w.navigator, 'language', { get: () => lang });
        Object.defineProperty(w.navigator, 'languages', { get: () => [lang] });
        w.matchMedia = () => ({ matches: false, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} });
        w.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} };
        w.ResizeObserver = class { observe() {} unobserve() {} disconnect() {} };
        w.scrollTo = () => {};
        w.HTMLMediaElement.prototype.play = () => Promise.resolve();
        w.HTMLMediaElement.prototype.pause = () => {};
        w.HTMLCanvasElement.prototype.getContext = () => null;
        w.fetch = () => Promise.reject(new Error('offline'));
      }
    });
    setTimeout(() => {
      const d = dom.window.document;
      const clean = el => {
        const c = el.cloneNode(true);
        c.querySelectorAll('script,style,template').forEach(x => x.remove());
        return c.innerHTML.replace(/\s+\n/g, '\n').trim();
      };
      const boxes = {};
      for (const id of BOXES) { const el = d.getElementById(id); if (el && el.innerHTML.trim()) boxes[id] = clean(el); }
      const di = {};
      const inBox = el => BOXES.some(id => { const b = d.getElementById(id); return b && b.contains(el); });
      d.querySelectorAll('[data-i]').forEach(el => { const k = el.dataset.i; if (!(k in di) && !inBox(el)) di[k] = el.innerHTML; });
      const main = d.querySelector('main');
      const lead = main && [...main.querySelectorAll('.lead,[data-app-summary],p')].map(p => p.textContent.replace(/\s+/g, ' ').trim()).find(t => t.length > 40);
      resolve({ title: d.title, lead: lead || '', htmlLang: d.documentElement.lang, boxes, di, errors });
      dom.window.close();
    }, 2000);
  });
}

(async () => {
  const out = {};
  for (const rel of pages) { out[rel] = {}; for (const l of LANGS) out[rel][l] = await render(rel, l); }
  process.stdout.write(JSON.stringify(out), () => process.exit(0));
})();
