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
import html as H, json, pathlib, re, subprocess, sys

SITE = 'https://trigpointstudio.com'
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
EN_PAGE = re.compile(r'^(?:|index\.html|tools\.html|tools/[a-z0-9-]+\.html|products/[a-z0-9-]+\.html)$')


def pages():
    return ['index.html', 'tools.html'] + sorted(f'products/{p.name}' for p in (root / 'products').glob('*.html')) \
        + sorted(f'tools/{p.name}' for p in (root / 'tools').glob('*.html'))


def url(rel, en=False):
    p = '' if rel == 'index.html' else rel[:-5]
    return SITE + ('/en/' if en else '/') + p


def esc(s):
    return H.escape(s, quote=True)


def strip_pr(s):
    return re.sub(r'<!--pr-->.*?<!--/pr-->', '', s, flags=re.S)


def alt_block(rel, en):
    return (f'<!--alt--><link rel="canonical" href="{url(rel, en)}">'
            f'<link rel="alternate" hreflang="ar" href="{url(rel)}">'
            f'<link rel="alternate" hreflang="en" href="{url(rel, True)}">'
            f'<link rel="alternate" hreflang="x-default" href="{url(rel)}"><!--/alt-->')


def set_alt(s, rel, en):
    s = re.sub(r'\n?\s*<!--alt-->.*?<!--/alt-->', '', s, flags=re.S)
    return s.replace('</head>', '  ' + alt_block(rel, en) + '\n</head>', 1)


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


def en_links(s, rel, had_base):
    own = 'en/' if rel == 'index.html' else 'en/' + rel

    def rep(m):
        href = H.unescape(m.group(2))
        if re.match(r'^(?:[a-z][a-z0-9+.-]*:|/|\.\./)', href, re.I):
            return m.group(0)
        if href.startswith('#'):
            new = ('en/' if had_base else own) + href
        else:
            p = re.split(r'[?#]', href, 1)[0]
            p2 = p[2:] if p.startswith('./') else p
            if not EN_PAGE.match(p2):
                return m.group(0)
            new = ('en/' if p2 in ('', 'index.html') else 'en/' + p2) + href[len(p):]
        return m.group(1) + esc(new) + m.group(3)
    return re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)(")', rep, s)


def make_en(src, rel, r):
    had_base = bool(re.search(r'<base\b', src))
    s = strip_pr(src)
    s = re.sub(r'<html\b[^>]*>', '<html lang="en" dir="ltr" data-url-lang="en">', s, count=1)
    base = '../' * (rel.count('/') + 1)
    if had_base:
        s = re.sub(r'<base\b[^>]*>', f'<base href="{base}">', s, count=1)
    else:
        s = re.sub(r'(<head[^>]*>)', rf'\1\n  <base href="{base}">', s, count=1)
    s = set_alt(s, rel, True)
    title, desc = EN_META.get(rel, (None, None))
    if r:
        title = title or r.get('title')
        desc = desc or short(r.get('lead'))
        s = set_texts(s, r.get('di', {}))
        s = set_boxes(s, r.get('boxes', {}))
    s = set_head_text(s, title, desc)
    s = en_links(s, rel, had_base)
    s = s.replace('href="/learn/ar/', 'href="/learn/en/')
    note = '<!-- Made by stamp.py from the Arabic page; edit that page, not this one. -->\n'
    return s.replace('<!doctype html>\n', '<!doctype html>\n' + note, 1) if s.startswith('<!doctype html>\n') else note + s


def render(rels):
    try:
        out = subprocess.run(['node', str(root / 'scripts/prerender/render.cjs'), str(root)] + rels,
                             capture_output=True, text=True, timeout=900)
        if out.returncode == 0 and out.stdout.startswith('{'):
            data = json.loads(out.stdout)
            RENDERED.write_text(json.dumps(data, ensure_ascii=False, indent=0, sort_keys=True), encoding='utf-8')
            errs = {k: v[l]['errors'] for k, v in data.items() for l in ('ar', 'en') if v[l]['errors']}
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
    s = re.sub(r'\n\s*<url><loc>' + re.escape(SITE) + r'/en/[^<]*</loc></url>', '', f.read_text(encoding='utf-8'))
    for rel in rels:
        ar, en = url(rel), url(rel, True)
        s = s.replace(f'<url><loc>{ar}</loc></url>', f'<url><loc>{ar}</loc></url>\n  <url><loc>{en}</loc></url>', 1)
    f.write_text(s, encoding='utf-8')


def build():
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
        out = root / 'en' / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(make_en(t, rel, r.get('en')), encoding='utf-8')
    sitemap(rels)
    print('bilingual pages:', len(rels), '(rendered)' if data else '(no rendered content)')


if __name__ == '__main__':
    build()
