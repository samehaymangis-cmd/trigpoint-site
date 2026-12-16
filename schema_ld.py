"""Structured data (schema.org JSON-LD) for the home, about and app pages in every language.
Called from stamp.py for each built page. The pricing pages get theirs from static_pages.py.
Prices come from site.js (the same numbers the pricing page shows) and versions from _redirects.
No personal names: the publisher is the studio only."""
import html as H, json, pathlib, re
import static_pages as SP

root = pathlib.Path(__file__).parent
SITE = 'https://trigpointstudio.com'
LANGS = ('en', 'ur', 'tr', 'fr', 'de', 'es')
NAMES = {'waypoint107': 'Waypoint 107', 'benchmark-gisp': 'Benchmark GISP', 'baseline-pmp': 'Baseline PMP'}
ORG = {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'Trigpoint Studio', 'url': SITE + '/',
       'logo': SITE + '/assets/logo-512.png', 'email': SP.EMAIL,
       'sameAs': [u for _, u in SP.SOCIAL],
       'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer support', 'email': SP.EMAIL,
                        'availableLanguage': ['Arabic', 'English']}}
_prices = None
_versions = None


def prices():
    global _prices
    if _prices is None: _prices = SP.prices()['apps']
    return _prices


def versions():
    global _versions
    if _versions is None:
        _versions = {}
        for m in re.finditer(r'^/download/([a-z0-9-]+)-android\s+\S+/[a-z]+-([0-9.]+)/', (root / '_redirects').read_text(encoding='utf-8'), re.M):
            _versions[m.group(1)] = m.group(2)
    return _versions


def meta(s, prop):
    m = re.search(r'<meta (?:name|property)="' + re.escape(prop) + r'" content="([^"]*)"', s)
    return H.unescape(m.group(1)) if m else ''


def ld_for(rel, s):
    parts = rel.split('/')
    lang = parts[0] if parts[0] in LANGS else 'ar'
    rest = '/'.join(parts[1:] if lang != 'ar' else parts)
    pre = '' if lang == 'ar' else '/' + lang
    if rest == 'index.html':
        return [ORG, {'@type': 'WebSite', '@id': SITE + '/#site', 'name': 'Trigpoint Studio', 'url': SITE + pre + '/',
                      'inLanguage': lang, 'publisher': {'@id': SITE + '/#org'}}]
    if rest == 'about.html':
        return [ORG]
    m = re.fullmatch(r'products/([a-z0-9-]+)\.html', rest)
    if m and m.group(1) in NAMES and m.group(1) in prices():
        aid = m.group(1)
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        app = {'@type': 'SoftwareApplication', 'name': NAMES[aid], 'description': meta(s, 'description'),
               'url': canon.group(1) if canon else SITE + pre + '/products/' + aid,
               'image': meta(s, 'og:image') or SITE + '/assets/icons/' + aid + '.png',
               'operatingSystem': 'Android, Windows', 'applicationCategory': 'EducationalApplication',
               'inLanguage': lang,
               'offers': {'@type': 'Offer', 'price': f'{prices()[aid]:g}', 'priceCurrency': 'USD',
                          'availability': 'https://schema.org/InStock', 'url': SITE + pre + '/pricing'},
               'publisher': {'@type': 'Organization', 'name': 'Trigpoint Studio', 'url': SITE + '/'}}
        if aid in versions(): app['softwareVersion'] = versions()[aid]
        return [app]
    return None


TAG = re.compile(r'<script type="application/ld\+json" id="tp-ld">.*?</script>', re.S)


def apply(rel, s):
    """Return the page with its structured-data block added or refreshed (unchanged if none applies)."""
    items = ld_for(rel, s)
    s2 = TAG.sub('', s)
    if not items or '</head>' not in s2: return s2
    data = {'@context': 'https://schema.org', '@graph': items}
    block = '<script type="application/ld+json" id="tp-ld">' + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + '</script>'
    return s2.replace('</head>', block + '</head>', 1)
