# Trigpoint Studio — website
Static site (HTML/CSS/JS) deployed on Cloudflare Pages (no build step, output = repository root).

`counter/` is a separate Cloudflare Worker (visit and download counter, D1 database).

## Arabic and English pages (search engines)
- Edit only the Arabic pages (`index.html`, `tools.html`, `products/*.html`, `tools/*.html`).
- `python3 stamp.py` (run before each push, as before) now first runs `i18n_pages.py`, which:
  - writes the English copies to `en/` (never edit those; they are rebuilt each time),
  - adds canonical and hreflang links, and the English addresses to `sitemap.xml`,
  - writes the rendered page content into the Arabic pages between `<!--pr-->` and `<!--/pr-->` and refreshes their static texts, so search engines and link previews see real text.
- The rendering uses Node + jsdom. Install once: `npm --prefix scripts/prerender install`. Without it, stamp.py still works and reuses the last result saved in `scripts/prerender/rendered.json` (with a warning).
- `urllang.js` loads first on those pages: it clears the `<!--pr-->` content (so the other scripts start exactly as before), starts each page in the language of its address (/ = Arabic, /en/ = English; a chosen Urdu, Turkish, French, German or Spanish is still kept), opens the matching address when Arabic or English is picked, shows a one-line bar offering the visitor's language, and loads the assistant (`minisearch.min.js`, `kb.js`, `assistant.js`, marked `type="text/x-late"`) after the page has loaded.
