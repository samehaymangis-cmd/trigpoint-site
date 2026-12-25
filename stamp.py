"""Add ?v=<content hash> to every local .js/.css reference in the HTML pages,
so browsers always load the latest file after an update. Run before each push.
First it rebuilds the English pages in en/ and the search-engine content (see i18n_pages.py)."""
import hashlib,re,pathlib
import i18n_pages
root=pathlib.Path(__file__).parent
i18n_pages.build()
import share_pages
share_pages.build()
import sys as _sys; _sys.path.insert(0,'scripts/learn')
import build as learn_build  # /learn/{lang}/ guide pages + their sitemap block
learn_build.build()
# group.js carries a copy of the group-offer question from kb.js, so the FAQ shows it without kb.js
import json as _json
_kb=(root/'kb.js').read_text(encoding='utf-8');_kb=_json.loads(_kb[_kb.index('{'):_kb.rindex('}')+1])
_g={l:[v['group'][0],v['group'][3]] for l,v in _kb['t'].items() if 'group' in v}
_gp=root/'group.js';_gs=_gp.read_text(encoding='utf-8')
_gs=re.sub(r'window\.GROUP_FAQ=.*?;/\*/GROUP_FAQ\*/',lambda m:'window.GROUP_FAQ='+_json.dumps(_g,ensure_ascii=False)+';/*/GROUP_FAQ*/',_gs,flags=re.S)
_gp.write_text(_gs,encoding='utf-8')
# Every app picture (.jpg) needs a .webp copy next to it: the site shows the WebP (see assetUrl in site.js).
# Image sizes go into urllang.js so pictures get width/height and the page does not jump while they load.
_missing=[p for d in ('drone','gisp','pmp') for p in (root/'assets'/d).rglob('*') if p.suffix.lower() in ('.jpg','.jpeg') and not p.with_suffix('.webp').exists()]
_dims={}
try:
    from PIL import Image as _Im
    for _p in _missing: _Im.open(_p).convert('RGB').save(_p.with_suffix('.webp'),'WEBP',quality=80,method=6); print('webp made:',_p.name)
    for d in ('drone','gisp','pmp','icons','tools'):
        for _p in sorted((root/'assets'/d).rglob('*')):
            if _p.suffix.lower() in ('.jpg','.jpeg','.png','.webp'):
                _w,_h=_Im.open(_p).size;_dims.setdefault(f'{_w}x{_h}',[]).append(_p.relative_to(root/'assets').as_posix())
except ImportError:
    if _missing: raise SystemExit('Pillow is needed to make WebP copies of: '+', '.join(p.name for p in _missing)+'  (pip install pillow)')
    _dims=None
import a11y_i18n
_up=root/'urllang.js';_us=_up.read_text(encoding='utf-8')
_us=re.sub(r'window\.TPL=.*?;/\*/TPL\*/',lambda m:'window.TPL='+a11y_i18n.js()+';/*/TPL*/',_us,flags=re.S);
_rv={k:v for k,v in _json.loads((root/'reviews.json').read_text(encoding='utf-8')).items() if not k.startswith('_') and v}
_us=re.sub(r'window\.TP_REVIEWS=.*?;/\*/REV\*/',lambda m:'window.TP_REVIEWS='+_json.dumps(_rv,ensure_ascii=False)+';/*/REV*/',_us,flags=re.S);_up.write_text(_us,encoding='utf-8')
if _dims is not None:
    _up=root/'urllang.js';_us=_up.read_text(encoding='utf-8')
    _us=re.sub(r'const IMG_DIMS=.*?;/\*/IMG_DIMS\*/',lambda m:'const IMG_DIMS='+_json.dumps(_dims,separators=(',',':'))+';/*/IMG_DIMS*/',_us,flags=re.S)
    _up.write_text(_us,encoding='utf-8')
def h(rel):
    p=root/rel
    return hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else None
pat=re.compile(r'((?:src|href)=")((?:assets/vendor/|i18n/)?[\w.\-]+\.(?:js|css))(\?v=[0-9a-f]+)?(")')
# Preload the two font files each page needs first, so text does not jump when the fonts arrive.
FONT_PRE={'rtl':('ibm-plex-sans-arabic-arabic-400','ibm-plex-sans-arabic-arabic-700'),'ltr':('dm-sans-latin','manrope-latin')}
# the first picture on each app page (the video poster), as shown by renderProduct in site.js
def HERO_IMG(app,lg):
    if app=='waypoint107': return f"drone/vid/intro-{lg if lg in ('ar','en','ur') else 'en'}.webp"
    if app=='benchmark-gisp': return f"gisp/{'ar' if lg in ('ar','ur') else 'en'}-home.webp"
    if app=='baseline-pmp': return f"pmp/vid/tour-{lg if lg in ('ar','en','es','fr','de','tr') else 'en'}.webp"
HERO={'waypoint107','benchmark-gisp','baseline-pmp'}
css_link=re.compile(r'(<link rel="stylesheet" href="[./]*styles\.css(?:\?v=[0-9a-f]+)?">)')
def preload(s):
    s=re.sub(r'<link rel="preload" href="/assets/fonts/[\w.-]+" as="font" type="font/woff2" crossorigin>|<link rel="preload" href="/assets/[\w./-]+" as="image" fetchpriority="high">','',s)
    if not css_link.search(s): return s
    m=re.search(r'<html lang="([a-z]+)"',s);lg=m.group(1) if m else 'ar'
    links=''.join(f'<link rel="preload" href="/assets/fonts/{x}.woff2" as="font" type="font/woff2" crossorigin>' for x in FONT_PRE['rtl' if lg in ('ar','ur') else 'ltr'])
    a=re.search(r'<body data-page="product" data-app="([a-z0-9-]+)"',s)
    if a and a.group(1) in HERO: links+=f'<link rel="preload" href="/assets/{HERO_IMG(a.group(1),lg)}" as="image" fetchpriority="high">'
    elif re.search(r'<body data-page="home"',s): links+=f'<link rel="preload" href="/assets/hero/hero-{"ar" if lg=="ar" else "en"}.webp" as="image" fetchpriority="high">'
    return css_link.sub(lambda m:links+m.group(1),s,count=1)
import schema_ld
# titles: drop the " | Trigpoint Studio" ending when the title is already long, so search results show the words that matter
_SUF=' | Trigpoint Studio'
def short_title(s):
    def r(m):
        t=m.group(1)
        return f'<title>{t[:-len(_SUF)]}</title>' if t.endswith(_SUF) and len(t)>62 else m.group(0)
    return re.sub(r'<title>(.*?)</title>',r,s,count=1,flags=re.S)
# links to our own pages use the clean address (Cloudflare redirects every .html address to it,
# and search engines count each of those links as a redirect)
_html_link=re.compile(r'(<a\b[^>]*?\shref=")(?!https?:|//|mailto:|tel:|#|/?assets/)([^"?#]*?)\.html((?:[?#][^"]*)?")')
def clean_links(s):
    def r(m):
        path=m.group(2)
        if path=='index' : path='./'
        elif path.endswith('/index'): path=path[:-5]
        return m.group(1)+path+m.group(3)
    return _html_link.sub(r,s)
CC=('eg','sa','us','ae','kw','qa','bh')
n=0
for f in list(root.glob('*.html'))+list(root.glob('products/*.html'))+list(root.glob('tools/*.html'))+[p for lg in ('en','ur','tr','fr','de','es') for p in root.glob(lg+'/**/*.html')]+[p for cc in ('eg','sa','us','ae','kw','qa','bh') for p in root.glob(cc+'/**/*.html')]:
    s=f.read_text(encoding='utf-8')
    def rep(m):
        v=h(m.group(2));return m.group(1)+m.group(2)+(f'?v={v}' if v else '')+m.group(4)
    rel=f.relative_to(root).as_posix()
    t=clean_links(short_title(pat.sub(rep,preload(a11y_i18n.apply(s if rel.split('/')[0] in CC else schema_ld.apply(rel,s))))))
    if t!=s: f.write_text(t,encoding='utf-8');n+=1
# the guide pages (/learn/) get the same screen-reader labels
for f in root.glob('learn/**/*.html'):
    s=f.read_text(encoding='utf-8');t=clean_links(short_title(a11y_i18n.apply(s)))
    if t!=s: f.write_text(t,encoding='utf-8')

# sitemap: a real last-changed date on every address (the guides get theirs from their checked date)
import subprocess as _sp,datetime as _dt
def _lastmod(rel):
    for c in ([rel+'.html',rel+'/index.html'] if rel else ['index.html']):
        f=root/c
        if f.is_file():
            if _sp.run(['git','diff','--quiet','HEAD','--',c],cwd=root).returncode or not _sp.run(['git','ls-files','--error-unmatch',c],cwd=root,capture_output=True).returncode==0:
                return _dt.date.today().isoformat()
            return _sp.run(['git','log','-1','--format=%cs','--',c],cwd=root,capture_output=True,text=True).stdout.strip()
    return ''
_sm=root/'sitemap.xml';_s=_sm.read_text(encoding='utf-8')
def _lm(m):
    d=_lastmod(m.group(2).strip('/'))
    return m.group(0) if not d else f'<url><loc>{m.group(1)}{m.group(2)}</loc><lastmod>{d}</lastmod></url>'
_s=re.sub(r'<url><loc>(https://trigpointstudio\.com/)([^<]*)</loc></url>',_lm,_s);_sm.write_text(_s,encoding='utf-8')
print('pages stamped:',n)
