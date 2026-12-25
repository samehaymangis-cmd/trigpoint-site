"""Bilingual pages for search engines. Called by stamp.py before it stamps versions.

For every page in PAGES:
- the Arabic page (the source you edit) gets canonical + hreflang links, urllang.js as its first
  script, the assistant's three scripts marked to load after the page, its static texts refreshed and its empty content boxes filled with the rendered
  Arabic content between <!--pr--> and <!--/pr--> (urllang.js clears them before the other
  scripts run, so visitors see exactly what they saw before);
- an English copy is written to en/<page> (never edit those: they are rebuilt every time);
- sitemap.xml gets the English addresses.

The rendered content comes from scripts/prerender/render.cjs (Node + jsdom). If Node or jsdom
is missing, the last result saved in scripts/prerender/rendered.json is used and a warning is
printed: install once with  npm --prefix scripts/prerender install"""
import html as H, json, os, pathlib, re, subprocess, sys

SITE = 'https://trigpointstudio.com'
LANGS = ['ar', 'en', 'ur', 'tr', 'fr', 'de', 'es']   # ar lives at /, every other language at /<lang>/
XLANGS = LANGS[1:]
RTL = {'ar', 'ur'}
root = pathlib.Path(__file__).parent
RENDERED = root / 'scripts/prerender/rendered.json'
BOXES = ['product-grid', 'steps-grid', 'product-content', 'tools-content', 'tool-content']
EN_META = {
    'index.html': ('Trigpoint Studio | Apps that make a difference',
                   'Trigpoint Studio: practical apps for PMP, GISP and drone license exam prep, plus free AutoCAD and GIS tools for surveyors and engineers.'),
    'tools.html': (None, 'Free AutoCAD survey LISP and GIS tools for surveyors and GIS engineers: map legend, KML to DWG, coordinate export, area labels, Arabic SOSA text and online coordinate converters. Free download, no sign-up.'),
    'products/benchmark-gisp.html': (None, 'GISP exam prep for 2027: lessons, GISP practice questions with explanations and interactive tools, in Arabic and English. Try it free.'),
    'products/baseline-pmp.html': (None, "PMP exam simulator for 2026 on PMI's new outline, with full mock exams and scenario questions, plus offline PMP exam prep and a project workspace. Try it free."),
    'products/waypoint107.html': (None, 'Prepare for the Saudi drone license exam and the FAA Part 107 test in Arabic, with practice tests, explanations and mapping tools. Free for Android and Windows.'),
    'tools/geoconvert.html': (None, 'Free online coordinate converter: WGS84 to UTM, Egypt Red Belt and Purple Belt, and Saudi, UAE, Qatar and Kuwait systems, for one point or a whole Excel file.'),
    'tools/xyz2cad.html': (None, 'Excel to AutoCAD DXF online: upload survey points from Excel or CSV and get a DXF with point numbers, levels, codes and one layer per code. Free, in your browser.'),
}
HOME_TITLE = {'ur': 'Trigpoint Studio | فرق پیدا کرنے والی ایپس', 'tr': 'Trigpoint Studio | Fark yaratan uygulamalar',
              'fr': 'Trigpoint Studio | Des applis qui font la différence', 'de': 'Trigpoint Studio | Apps, die den Unterschied machen',
              'es': 'Trigpoint Studio | Apps que marcan la diferencia'}
EN_PAGE = re.compile(r'^(?:|index\.html|tools\.html|about\.html|pricing\.html|legal\.html|contribute\.html|tools/[a-z0-9-]+\.html|products/[a-z0-9-]+\.html)$')


def pages():
    return ['index.html', 'tools.html'] + sorted(f'products/{p.name}' for p in (root / 'products').glob('*.html')) \
        + sorted(f'tools/{p.name}' for p in (root / 'tools').glob('*.html'))


def url(rel, lang='ar'):
    if lang is True:
        lang = 'en'
    elif lang is False:
        lang = 'ar'
    p = '' if rel == 'index.html' else rel[:-5]
    return SITE + ('/' if lang == 'ar' else f'/{lang}/') + p


def esc(s):
    return H.escape(s, quote=True)


def strip_pr(s):
    return re.sub(r'<!--pr-->.*?<!--/pr-->', '', s, flags=re.S)


def alt_block(rel, lang, langs=None):
    langs = langs or LANGS
    return (f'<!--alt--><link rel="canonical" href="{url(rel, lang)}">'
            + ''.join(f'<link rel="alternate" hreflang="{l}" href="{url(rel, l)}">' for l in langs)
            + f'<link rel="alternate" hreflang="x-default" href="{url(rel)}"><!--/alt-->')


def set_alt(s, rel, lang, langs=None):
    s = re.sub(r'\n?\s*<!--alt-->.*?<!--/alt-->', '', s, flags=re.S)
    return s.replace('</head>', '  ' + alt_block(rel, lang, langs) + '\n</head>', 1)


def add_urllang(s):
    # the assistant loads after the page (urllang.js loads these "late" scripts)
    s = re.sub(r'<script defer src="((?:minisearch\.min|kb|assistant)\.js(?:\?v=[0-9a-f]+)?)"></script>',
               r'<script type="text/x-late" data-src="\1"></script>', s)
    if 'urllang.js' in s:
        return s
    return re.sub(r'<script defer src="', '<script defer src="urllang.js"></script><script defer src="', s, count=1)


def set_texts(s, di):
    """Replace the inner HTML of every data-i element with the rendered text for its key."""
    def rep(m):
        tag, inner = m.group(2), m.group(3)
        key = re.search(r'\bdata-i="([^"]+)"', m.group(1)).group(1)
        if key not in di or re.search(rf'<{tag}\b', inner, re.I):
            return m.group(0)
        return m.group(1) + di[key] + m.group(4)
    return re.sub(r'(<(\w+)\b[^>]*\bdata-i="[^"]+"[^>]*>)(.*?)(</\2>)', rep, s, flags=re.S)


def set_boxes(s, boxes):
    s = strip_pr(s)
    for bid, inner in boxes.items():
        s = re.sub(rf'(<(\w+)\b[^>]*\bid="{bid}"[^>]*>)(</\2>)',
                   lambda m: m.group(1) + '<!--pr-->' + inner + '<!--/pr-->' + m.group(3), s, count=1)
    return s


def set_head_text(s, title, desc):
    if title:
        s = re.sub(r'<title>.*?</title>', f'<title>{H.escape(title, quote=False)}</title>', s, count=1, flags=re.S)
        s = re.sub(r'(<meta (?:property|name)="(?:og|twitter):title" content=")[^"]*(")', lambda m: m.group(1) + esc(title) + m.group(2), s)
    if desc:
        s = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*(")',
                   lambda m: m.group(1) + esc(desc) + m.group(2), s)
    return s


def short(t, n=160):
    t = re.sub(r'\s+', ' ', t or '').strip()
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(' ,.;:—-') + '…'


def en_links(s, rel, had_base, lang='en'):
    own = f'{lang}/' if rel == 'index.html' else f'{lang}/' + rel

    def rep(m):
        href = H.unescape(m.group(2))
        if re.match(r'^(?:[a-z][a-z0-9+.-]*:|/|\.\./)', href, re.I):
            return m.group(0)
        if href.startswith('#'):
            new = (f'{lang}/' if had_base else own) + href
        else:
            p = re.split(r'[?#]', href, 1)[0]
            p2 = p[2:] if p.startswith('./') else p
            if not EN_PAGE.match(p2):
                return m.group(0)
            new = (f'{lang}/' if p2 in ('', 'index.html') else f'{lang}/' + p2) + href[len(p):]
        return m.group(1) + esc(new) + m.group(3)
    return re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)(")', rep, s)


def make_lang(src, rel, r, lang):
    """Copy of an Arabic source page for /<lang>/<rel> (never edit the copies)."""
    had_base = bool(re.search(r'<base\b', src))
    s = strip_pr(src)
    d = 'rtl' if lang in RTL else 'ltr'
    s = re.sub(r'<html\b[^>]*>', f'<html lang="{lang}" dir="{d}" data-url-lang="{lang}">', s, count=1)
    base = '../' * (rel.count('/') + 1)
    if had_base:
        s = re.sub(r'<base\b[^>]*>', f'<base href="{base}">', s, count=1)
    else:
        s = re.sub(r'(<head[^>]*>)', rf'\1\n  <base href="{base}">', s, count=1)
    s = set_alt(s, rel, lang)
    title, desc = (EN_META.get(rel, (None, None)) if lang == 'en' else (None, None))
    if rel == 'index.html' and lang in HOME_TITLE:
        title = HOME_TITLE[lang]
    if r:
        title = title or r.get('title')
        desc = desc or short(r.get('lead'))
        s = set_texts(s, r.get('di', {}))
        s = set_boxes(s, r.get('boxes', {}))
    s = set_head_text(s, title, desc)
    s = re.sub(r'(<meta property="og:locale" content=")[^"]*(")', lambda m: m.group(1) + OG_LOCALE[lang] + m.group(2), s)
    s = en_links(s, rel, had_base, lang)
    s = s.replace('href="/learn/ar/', f'href="/learn/{lang}/')
    s = s.replace('assets/hero/hero-ar.webp', f'assets/hero/hero-{"ur" if lang == "ur" else "en"}.webp').replace('assets/og-home-ar.jpg', 'assets/og-home.jpg')  # Arabic-only pictures
    if lang in PACKS and (root / 'i18n' / f'{lang}.js').exists():
        s = add_pack(s, lang)
    note = '<!-- Made by stamp.py from the Arabic page; edit that page, not this one. -->\n'
    return s.replace('<!doctype html>\n', '<!doctype html>\n' + note, 1) if s.startswith('<!doctype html>\n') else note + s


def make_en(src, rel, r):
    return make_lang(src, rel, r, 'en')


PACKS = ['ur', 'tr', 'fr', 'de', 'es']   # i18n/<lang>.js: that language's texts for the tools, guides, market cards…
OG_LOCALE = {'ar': 'ar_AR', 'en': 'en_US', 'ur': 'ur_PK', 'tr': 'tr_TR', 'fr': 'fr_FR', 'de': 'de_DE', 'es': 'es_ES'}


def add_pack(s, lang):
    """Load the language pack after the other deferred scripts (it fills in that language's texts)."""
    if f'i18n/{lang}.js' in s:
        return s
    return s.replace('</body>', f'<script defer src="i18n/{lang}.js"></script></body>', 1)


def render(rels):
    try:
        out = subprocess.run(['node', str(root / 'scripts/prerender/render.cjs'), str(root)] + rels,
                             capture_output=True, text=True, timeout=3600, env={**os.environ, 'TP_LANGS': ','.join(LANGS)})
        if out.returncode == 0 and out.stdout.startswith('{'):
            data = json.loads(out.stdout)
            RENDERED.write_text(json.dumps(data, ensure_ascii=False, indent=0, sort_keys=True), encoding='utf-8')
            errs = {(k, l): v[l]['errors'] for k, v in data.items() for l in v if v[l].get('errors')}
            if errs:
                print('render notes:', errs)
            return data
        print('WARNING: page rendering failed, using the last saved result.\n', (out.stderr or '')[-600:])
    except (OSError, subprocess.TimeoutExpired) as e:
        print('WARNING: Node not available (', e, '), using the last saved result.')
    print('  To refresh it: install Node, then  npm --prefix scripts/prerender install')
    return json.loads(RENDERED.read_text(encoding='utf-8')) if RENDERED.exists() else {}


def sitemap(rels):
    f = root / 'sitemap.xml'
    f.write_text(re.sub(r'<lastmod>[^<]*</lastmod>', '', f.read_text(encoding='utf-8')), encoding='utf-8')  # stamp.py adds them back at the end
    s = re.sub(r'\n\s*<url><loc>' + re.escape(SITE) + r'/(?:' + '|'.join(XLANGS) + r')/[^<]*</loc></url>', '', f.read_text(encoding='utf-8'))
    for rel in rels:
        ar = url(rel)
        if f'<url><loc>{ar}</loc></url>' not in s:
            s = s.replace('</urlset>', f'  <url><loc>{ar}</loc></url>\n</urlset>', 1)
        s = s.replace(f'<url><loc>{ar}</loc></url>', f'<url><loc>{ar}</loc></url>' + ''.join(f'\n  <url><loc>{url(rel, l)}</loc></url>' for l in XLANGS), 1)
    f.write_text(s, encoding='utf-8')


def build():
    sys.path.insert(0, str(root / 'scripts' / 'i18n'))
    import build_packs
    build_packs.build()
    rels = pages()
    for rel in rels:  # head links and urllang.js first, so the render runs the real start-up
        p = root / rel
        s = p.read_text(encoding='utf-8')
        t = add_urllang(set_alt(s, rel, False))
        if t != s:
            p.write_text(t, encoding='utf-8')
    data = render(rels)
    for rel in rels:
        p = root / rel
        s = p.read_text(encoding='utf-8')
        r = data.get(rel, {})
        t = s
        if r.get('ar'):
            t = set_boxes(set_texts(strip_pr(t), r['ar'].get('di', {})), r['ar'].get('boxes', {}))
        if t != s:
            p.write_text(t, encoding='utf-8')
        for lang in XLANGS:
            out = root / lang / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(make_lang(t, rel, r.get(lang), lang), encoding='utf-8')
    import static_pages
    extra = static_pages.build()
    sitemap(rels + extra)
    print('bilingual pages:', len(rels), '(rendered)' if data else '(no rendered content)')


if __name__ == '__main__':
    build()
