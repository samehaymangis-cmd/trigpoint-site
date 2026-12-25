"""Builds the guide pages under /learn/{lang}/{slug}.html from the content modules next to this file
(pages_*.py). Run by stamp.py before each push, or alone:  python3 scripts/learn/build.py
- Every page gets its title, description, canonical, hreflang for the languages it exists in,
  Open Graph, JSON-LD (FAQPage + BreadcrumbList), a link to the related app and to its sister pages.
- sitemap.xml gets the pages between the <!--learn--> markers (replaced on every run)."""
import hashlib, html, json, pathlib, re, importlib, sys
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
SITE = 'https://trigpointstudio.com'
sys.path.insert(0, str(HERE))
from ui import UI, APPS, LANG_NAMES, RTL
sys.path.insert(0, str(HERE.parent.parent))
import nav_labels

LEGAL_LABEL = {'ar': 'الخصوصية · الشروط · الاسترداد', 'en': 'Privacy · Terms · Refunds', 'ur': 'رازداری · شرائط · رقم کی واپسی', 'tr': 'Gizlilik · Koşullar · İadeler', 'fr': 'Confidentialité · Conditions · Remboursements', 'de': 'Datenschutz · AGB · Erstattungen', 'es': 'Privacidad · Términos · Reembolsos'}
PRICING_LABEL = {'ar': 'الأسعار', 'en': 'Pricing', 'ur': 'قیمتیں', 'tr': 'Fiyatlar', 'fr': 'Tarifs', 'de': 'Preise', 'es': 'Precios'}

def load():
    pages = {}
    for f in sorted(HERE.glob('pages_*.py')):
        m = importlib.import_module(f.stem)
        for slug, langs in m.PAGES.items():
            pages.setdefault(slug, {}).update(langs)
    return pages

def path(lang, slug):
    return f'/learn/{lang}/' if slug == 'index' else f'/learn/{lang}/{slug}'

def esc(s):
    return html.escape(s, quote=True)

def app_url(app, lang):
    a = APPS[app]
    return a['url'] if lang == 'ar' else f'/{lang}' + a['url']

def cta(app, lang, big=True):
    a = APPS[app]; t = a['text'].get(lang) or a['text']['en']
    pts = ''.join(f'<li>{p}</li>' for p in t['points'])
    btn2 = f' <a class="button button-ghost" href="/{"" if lang=="ar" else lang + "/"}#apps">{UI[lang]["allApps"]}</a>' if a.get('paid') else ''
    if big:
        return (f'<aside class="lp-cta"><img src="{a["icon"]}" alt="{esc(a["name"])}" width="76" height="76" loading="lazy">'
                f'<div><span class="section-kicker" style="color:#d7f16f">{t["kicker"]}</span><h2>{t["title"]}</h2><p>{t["lead"]}</p><ul>{pts}</ul>'
                f'<a class="button button-lime" data-app="{app}" href="{app_url(app, lang)}">{t["button"]}</a>{btn2}</div></aside>')
    return (f'<div class="lp-card"><img src="{a["icon"]}" alt="{esc(a["name"])}" width="56" height="56" loading="lazy">'
            f'<h3>{t["title"]}</h3><p>{t["lead"]}</p><a class="button button-dark button-small" data-app="{app}" href="{app_url(app, lang)}">{t["button"]}</a></div>')

def quiz(qs, lang, pass_mark=0.7):
    u = UI[lang]; items = []
    for q in qs:
        opts = ''.join(f'<button type="button" class="lq-opt">{o}</button>' for o in q['o'])
        cite = f'<cite>{q["cite"]}</cite>' if q.get('cite') else ''
        items.append(f'<li class="lq-q" data-a="{q["a"]}"><p>{q["q"]}</p><div class="lq-opts">{opts}</div>'
                     f'<p class="lq-why" hidden><b>{u["answer"]}: {q["o"][q["a"]]}.</b> {q["why"]}{cite}</p></li>')
    return (f'<div class="lq" data-pass="{pass_mark}"><ol>{"".join(items)}</ol>'
            f'<div class="lq-foot"><span class="lq-score" hidden></span><button type="button" class="lq-reset">{u["retry"]}</button></div></div>')

def faq_html(faq, lang):
    if not faq: return ''
    return f'<section class="lp-faq"><h2>{UI[lang]["faq"]}</h2>' + ''.join(
        f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</section>'

def strip_tags(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()

FACTS_FIG = {('drone-rules-saudi-arabia', 'ar'): ('sa', 'رخصة الدرون في السعودية: الجهة واللائحة وعدد الأسئلة والوقت ونسبة النجاح'),
             ('drone-rules-uae', 'ar'): ('ae', 'رخصة الدرون في الإمارات: الجهة ولغة الأسئلة'),
             ('drone-rules-egypt', 'ar'): ('eg', 'خطوات تصريح الدرون في مصر'),
             ('drone-rules-qatar', 'ar'): ('qa', 'رخصة الدرون في قطر: الجهة ولغة الأسئلة'),
             ('drone-rules-kuwait', 'ar'): ('kw', 'قوانين الدرون في الكويت'),
             ('drone-rules-bahrain', 'ar'): ('bh', 'قوانين الدرون في البحرين'),
             ('drone-rules-usa', 'en'): ('us', 'FAA Part 107 knowledge test: authority, rule, questions, time and passing score')}

def render(pages, slug, lang):
    p = pages[slug][lang]; u = UI[lang]
    langs = [l for l in LANG_NAMES if l in pages[slug]]
    xdef = 'en' if 'en' in langs else langs[0]
    alt = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{path(l, slug)}">' for l in langs)
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{path(xdef, slug)}">'
    canon = SITE + path(lang, slug)
    title = p['title'] + ' | Trigpoint Studio'
    img = SITE + p.get('img', APPS[p['app']]['share'] if p.get('app') else '/assets/share/sa-home.jpg')
    hub = path(lang, 'index')
    crumbs = [(u['home'], '/' if lang == 'ar' else f'/{lang}/'), (u['hub'], hub)]
    if slug != 'index': crumbs.append((p.get('crumb', p['h1']), path(lang, slug)))
    ld = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': strip_tags(n), 'item': SITE + h} for i, (n, h) in enumerate(crumbs)]}]
    if p.get('faq'):
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': strip_tags(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in p['faq']]})
    ld.append({'@context': 'https://schema.org', '@type': 'Article', 'headline': strip_tags(p['h1']), 'description': p['desc'],
               'inLanguage': lang, 'dateModified': p.get('checked', '2026-12-15'), 'mainEntityOfPage': canon,
               'author': {'@type': 'Organization', 'name': 'Trigpoint Studio', 'url': SITE},
               'publisher': {'@type': 'Organization', 'name': 'Trigpoint Studio', 'url': SITE}})
    langnav = ''.join(f'<a href="{path(l, slug)}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else '') + f'>{LANG_NAMES[l]}</a>' for l in langs)
    crumb_html = ' › '.join(f'<a href="{h}">{n}</a>' if i < len(crumbs) - 1 else f'<span>{n}</span>' for i, (n, h) in enumerate(crumbs))
    related = [s for s in p.get('related', []) if s in pages and lang in pages[s]]
    rel_html = ''.join(f'<li><a href="{path(lang, s)}">{pages[s][lang].get("crumb", pages[s][lang]["h1"])}</a></li>' for s in related)
    side = ''
    if p.get('app'): side += cta(p['app'], lang, big=False)
    if rel_html: side += f'<div class="lp-card"><h3>{u["related"]}</h3><ul>{rel_html}</ul></div>'
    srcs = ''
    if p.get('sources'):
        srcs = f'<section><h2>{u["sources"]}</h2><ol class="lp-src">' + ''.join(
            f'<li><a href="{h}" rel="noopener" target="_blank">{n}</a></li>' for n, h in p['sources']) + '</ol></section>'
    body = p['body']
    fig = FACTS_FIG.get((slug, lang))
    if fig:  # campaign picture of the country's exam facts, in the page's own language
        body = f'<figure class="lp-fig"><img src="/assets/learn/drone-{fig[0]}-facts.webp" width="720" height="900" alt="{esc(fig[1])}" loading="lazy" decoding="async"></figure>' + body
    body = body.replace('{{CTA}}', cta(p['app'], lang) if p.get('app') else '')
    for k, v in p.get('quizzes', {}).items():
        body = body.replace('{{QUIZ:' + k + '}}', quiz(v, lang, p.get('pass', 0.7)))
    if '{{CTA}}' not in p['body'] and p.get('app'):
        body += cta(p['app'], lang)
    checked = (f'<p class="lp-meta lp-by">{TEAM[lang]}' + (f' · {u["checked"].format(d=p["checked"])}' if p.get('checked') else '') + '</p>') if slug != 'index' else ''
    home = '/' if lang == 'ar' else f'/{lang}/'   # every guide links to the home and tools pages in its own language
    tools = home + 'tools'
    nl = nav_labels.labels(lang)
    tjs = json.dumps(u['js'], ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{lang}" dir="{"rtl" if lang in RTL else "ltr"}">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f5f5f1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(p['desc'])}">
  <link rel="canonical" href="{canon}">{alt}
  <meta property="og:type" content="article"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(p['desc'])}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{img}"><meta property="og:locale" content="{u['locale']}"><meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/learn/learn.css">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  <script>window.LP_T={tjs}</script><script defer src="/learn/learn.js?v={hashlib.sha1((ROOT / 'learn/learn.js').read_bytes()).hexdigest()[:8]}"></script>
</head>
<body data-page="learn">
  <header class="site-header"><div class="shell header-inner lp-top">
    <a class="brand" href="{home}" aria-label="Trigpoint Studio"><span class="brand-symbol tp-logo"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 5 28 26H4z" fill="none" stroke="#d7f16f" stroke-width="2.6" stroke-linejoin="round"/><circle cx="16" cy="19" r="2.8" fill="#d7f16f"/><path d="M16 10.5v4.5" stroke="#d7f16f" stroke-width="1.8" stroke-linecap="round"/></svg></span><span>Trigpoint Studio</span></a>
    <nav class="main-nav"><a href="{home}#apps">{esc(nl['apps'])}</a><a href="{tools}">{esc(nl['tools'])}</a><a href="{hub}" aria-current="page">{esc(nl['learn'])}</a><a href="{home}pricing">{esc(nl['pricing'])}</a><a href="{home}about">{esc(nl['about'])}</a><a href="{home}#support">{esc(nl['support'])}</a></nav>
    <nav class="lp-langs" aria-label="Language">{langnav}</nav>
  </div></header>
  <main class="shell">
    <nav class="lp-crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
    <section class="lp-hero"><span class="eyebrow"><span class="status-dot"></span>{p['eyebrow']}</span><h1>{p['h1']}</h1><p class="lead">{p['lead']}</p>{checked}</section>
    <div class="lp-wrap"><article class="lp-body">{body}{faq_html(p.get('faq'), lang)}{srcs}<p class="lp-meta">{u['disclaimer']}</p></article>
    <aside class="lp-side">{side}</aside></div>
  </main>
  <footer class="site-footer"><div class="shell footer-main"><a class="brand brand-footer" href="{home}"><span>Trigpoint Studio</span></a><div class="footer-nav"><a href="{hub}">{u['hub']}</a><a href="{tools}">{u['tools']}</a><a href="{home}#apps">{u['apps']}</a><a href="mailto:info@trigpointstudio.com">{u['support']}</a><a href="{home}about">{esc(nl['about'])}</a><a href="{'/pricing' if lang == 'ar' else f'/{lang}/pricing'}">{PRICING_LABEL.get(lang, 'Pricing')}</a><a href="{'/legal' if lang == 'ar' else f'/{lang}/legal'}">{LEGAL_LABEL.get(lang, 'Privacy · Terms · Refunds')}</a></div><div class="footer-social"><a href="https://www.youtube.com/@trigpointstudio" target="_blank" rel="noopener">YouTube ↗</a><a href="https://www.facebook.com/trigpointstudio" target="_blank" rel="noopener">Facebook ↗</a><a href="https://www.linkedin.com/company/trigpointstudio/" target="_blank" rel="noopener">LinkedIn ↗</a></div></div><div class="shell footer-bottom"><span>© <span id="year"></span> Trigpoint Studio</span></div></footer>
  {assistant_tags()}
</body>
</html>
'''


def _v(name):
    return hashlib.sha1((ROOT / name).read_bytes()).hexdigest()[:8]


def assistant_tags():
    """The site assistant on every guide: a light chat bubble (asst.js); the assistant itself loads when tapped."""
    late = ''.join(f'<script type="text/x-late" data-src="/{n}?v={_v(n)}"></script>' for n in ('minisearch.min.js', 'kb.js', 'guides.js', 'assistant.js'))
    return f'<script defer src="/asst.js?v={_v("asst.js")}"></script>' + late

TEAM = {'ar': 'كتابة ومراجعة فريق Trigpoint Studio', 'en': 'Written and reviewed by the Trigpoint Studio team', 'ur': 'تحریر و نظرِ ثانی: Trigpoint Studio ٹیم', 'tr': 'Hazırlayan ve kontrol eden: Trigpoint Studio ekibi', 'fr': 'Rédigé et vérifié par l’équipe Trigpoint Studio', 'de': 'Verfasst und geprüft vom Team von Trigpoint Studio', 'es': 'Redactado y revisado por el equipo de Trigpoint Studio'}

def picker():
    """/learn/ itself: opens the guides in the visitor's saved or browser language; lists all seven otherwise."""
    links = ''.join(f'<li><a href="/learn/{l}/" hreflang="{l}" lang="{l}">{esc(UI[l]["hub"])} · {LANG_NAMES[l]}</a></li>' for l in UI)
    return f'''<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trigpoint Studio · أدلة واختبارات مجانية · Free guides</title><meta name="robots" content="noindex,follow">
<link rel="canonical" href="{SITE}/learn/ar/"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/styles.css">
<script>(function(){{var L=["ar","en","ur","tr","fr","de","es"],l=null;try{{l=localStorage.getItem("afaqware-language")}}catch(e){{}}
if(L.indexOf(l)<0){{var n=(navigator.languages||[navigator.language||""]);for(var i=0;i<n.length&&L.indexOf(l)<0;i++)l=String(n[i]).slice(0,2).toLowerCase()}}
if(L.indexOf(l)<0)l="ar";location.replace("/learn/"+l+"/"+location.search+location.hash)}})()</script>
</head><body><main class="shell" style="padding:48px 0"><h1>Trigpoint Studio</h1><ul>{links}</ul></main></body></html>
'''


def build():
    pages = load()
    out = ROOT / 'learn'
    for old in out.glob('*/*.html'):
        old.unlink()
    urls = []
    for slug, langs in pages.items():
        for lang in langs:
            f = out / lang / ('index.html' if slug == 'index' else slug + '.html')
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(render(pages, slug, lang), encoding='utf-8')
            urls.append((SITE + path(lang, slug), langs[lang].get('checked') or max((v.get('checked', '') for l2 in pages.values() for v in l2.values()), default='')))
    (out / 'index.html').write_text(picker(), encoding='utf-8')
    sm = ROOT / 'sitemap.xml'
    s = sm.read_text(encoding='utf-8')
    s = re.sub(r'\s*<!--learn-->.*?<!--/learn-->', '', s, flags=re.S)
    block = '\n  <!--learn-->' + ''.join(f'\n  <url><loc>{u}</loc>' + (f'<lastmod>{d}</lastmod>' if d else '') + '</url>' for u, d in sorted(urls)) + '\n  <!--/learn-->'
    s = s.replace('</urlset>', block + '\n</urlset>')
    sm.write_text(s, encoding='utf-8')
    print('learn pages:', len(urls))

if __name__ == '__main__':
    build()
