"""About, pricing and legal pages in every site language. Called by i18n_pages.build().

Sources (edit these, never the generated pages):
- pages_src/about.<lang>.html, pages_src/legal.<lang>.html: the page body for each language.
  legal.ar and legal.en are the binding texts; the other languages are translated summaries.
- pages_src/pricing.<lang>.json: the pricing page texts.
- pages_src/contribute.<lang>.json: the "Share your tool" page and form (sent to the counter Worker, see counter/src/community.js).
  TURNSTILE_SITEKEY below must hold the site key of the Turnstile widget; while it is empty the form shows "opening soon".
- pages_src/chrome.json: header/footer words for ar and en (other languages come from the
  pricing json "chrome" block).
Prices are read from site.js (APPS base prices) and shop.js (BUNDLE, CODE_OFFERS) every build,
so the pricing page always shows what the apps and the cart use.

Output: about.html, pricing.html, legal.html, contribute.html at the root (Arabic) and <lang>/<page> for the rest."""
import nav_labels
import html as H, json, pathlib, re
import i18n_pages as I

root = pathlib.Path(__file__).parent
SRC = root / 'pages_src'
NAMES = {'ar': 'العربية', 'en': 'English', 'ur': 'اردو', 'tr': 'Türkçe', 'fr': 'Français', 'de': 'Deutsch', 'es': 'Español'}
EMAIL = 'info@trigpointstudio.com'
TURNSTILE_SITEKEY = '0x4AAAAAAG3PMfZRuc-Dsgyc'   # public site key of the Turnstile widget for trigpointstudio.com (Cloudflare dashboard > Turnstile)
WA = '201119034758'
SOCIAL = [('YouTube', 'https://www.youtube.com/@trigpointstudio'),
          ('Facebook', 'https://www.facebook.com/trigpointstudio'),
          ('LinkedIn', 'https://www.linkedin.com/company/trigpointstudio/')]
LOGO = ('<span class="brand-symbol tp-logo"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 5 28 26H4z" fill="none" '
        'stroke="#d7f16f" stroke-width="2.6" stroke-linejoin="round"/><circle cx="16" cy="19" r="2.8" fill="#d7f16f"/>'
        '<path d="M16 10.5v4.5" stroke="#d7f16f" stroke-width="1.8" stroke-linecap="round"/></svg></span>')
CSS = """
.sp{max-width:980px;margin:0 auto;padding:44px 20px 80px;line-height:1.85}
.sp.narrow{max-width:820px}
.sp h1{font:700 clamp(30px,4.4vw,46px)/1.2 Manrope,"IBM Plex Sans Arabic",sans-serif;margin:0 0 10px;letter-spacing:-1px}
.sp h1 em{color:var(--green2);font-style:normal}
.sp h2{margin:44px 0 10px;font-size:24px;padding-top:16px;border-top:1px solid var(--line)}
.sp h3{margin:22px 0 4px;font-size:17px}
.sp p,.sp li{color:#3b3b36}
.sp .lead{font-size:16px;color:var(--muted);max-width:680px}
.sp .toc{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 8px}
.sp .toc a{padding:6px 14px;border:1px solid rgba(0,0,0,.18);border-radius:999px}
.sp a.text-link{text-decoration:underline}
.sp-note{background:#fbf6e9;border-inline-start:3px solid var(--gold);padding:12px 16px;border-radius:0 10px 10px 0;color:#69532d;font-size:14px}
.sp-head .main-nav{margin-inline-start:auto}
.sp-langs{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:12px;color:var(--muted);padding:10px 0}
.sp-langs a{color:#57645d}.sp-langs b{color:var(--ink)}
.sp-foot{background:#f0f1ec;margin-top:30px}.sp-foot .shell{display:flex;flex-wrap:wrap;gap:14px 26px;align-items:center;padding-block:26px;font-size:13px;color:#57645d}
.sp-foot nav,.sp-foot .soc{display:flex;flex-wrap:wrap;gap:8px 18px}.sp-foot .soc{margin-inline-start:auto}
.cur-row{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:22px 0 6px;font-size:14px}
.cur-row select{border:1px solid var(--line);border-radius:9px;background:#fff;padding:8px 12px;font:inherit}
.cur-note{font-size:12.5px;color:var(--muted);margin:4px 0 0}
.price-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}
.price-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px;display:flex;flex-direction:column;gap:10px}
.price-card h2,.price-card h3{margin:0;font-size:20px}.price-card p{margin:0;font-size:14px;color:var(--muted);line-height:1.7}
.price-big{font:800 34px Manrope,sans-serif;color:var(--green);direction:ltr;text-align:start}
.price-big small{font:600 13px var(--font);color:var(--muted);margin-inline-start:6px}
.price-loc{font-size:13px;color:#4b5b51;min-height:20px}
.price-lic{font-size:12.5px;background:#eef2eb;border-radius:8px;padding:6px 10px;color:#566859}
.price-launch{font-size:12.5px;border:1px dashed #c9a55a;background:#fbf6e9;border-radius:10px;padding:8px 10px;color:#69532d}
.price-launch code{direction:ltr;display:inline-block;font-size:11.5px}
.price-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:6px}
.price-actions .button{padding:11px 14px}
.bundle-grid,.disc-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.disc-grid{grid-template-columns:repeat(4,1fr)}
.box{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.box b{display:block;font-size:15px}.box .big{font:800 24px Manrope,sans-serif;color:var(--green)}
.box p{margin:4px 0 0;font-size:13px;color:var(--muted);line-height:1.65}
.box del{color:#646a64;margin-inline-end:8px;direction:ltr;display:inline-block}
.cmp{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;border:1px solid var(--line)}
.cmp th,.cmp td{padding:11px 14px;border-bottom:1px solid var(--line);text-align:start;font-size:14px}
.cmp td:not(:first-child),.cmp th:not(:first-child){text-align:center;width:22%}
.steps{counter-reset:s;list-style:none;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.steps li{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px;font-size:13.5px;line-height:1.65}
.steps li:before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--green);color:var(--lime);font-weight:800;margin-bottom:8px}
.steps b{display:block;font-size:15px;margin-bottom:4px}
.faq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-bottom:8px}
.faq summary{cursor:pointer;font-weight:700}
.rates-src{font-size:12px;color:var(--muted);margin-top:24px}
[data-pay]:not([href]){display:none}
.price-eg{display:none;font-weight:700;color:var(--green);font-size:14px}.tp-eg .price-eg{display:block}
.eg-jump{display:inline-block;margin:0 0 18px;font-weight:700}
.eg-pay{background:#fff;border:2px solid var(--green2);border-radius:18px;padding:20px 22px;margin:34px 0}
.eg-pay h2{margin-top:0}.eg-pay .lead{margin-top:0}
.eg-table{width:100%;border-collapse:collapse;margin:8px 0 6px}
.eg-table td{padding:10px 8px;border-bottom:1px solid var(--line);font-size:15px;vertical-align:middle}
.eg-table td.egp{font:800 20px Manrope,sans-serif;color:var(--green);white-space:nowrap}
.eg-table td:last-child{text-align:end}.eg-table small{display:block;color:var(--muted);font-size:12.5px;font-weight:400}
.eg-table .button{padding:9px 12px;font-size:14px}
.eg-pay .steps{margin-top:10px}.eg-warn{font-size:13.5px;color:#69532d;margin:10px 0 0}
.eg-trust{list-style:none;padding:0;margin:4px 0 14px;display:grid;grid-template-columns:1fr 1fr;gap:6px 18px}
.eg-trust li{padding-inline-start:22px;position:relative;font-size:14.5px}.eg-trust li:before{content:"✓";position:absolute;inset-inline-start:0;color:var(--green2);font-weight:800}
.eg-pay h3{margin:22px 0 8px;font-size:18px}.eg-steps{grid-template-columns:repeat(3,1fr)}
@media(max-width:860px){.eg-steps{grid-template-columns:1fr}}@media(max-width:560px){.eg-trust{grid-template-columns:1fr}}
.cf-hero{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:18px 0 0}
.cf-list{display:grid;grid-template-columns:repeat(2,1fr);gap:8px 22px;padding:0;list-style:none}
.cf-list li{padding-inline-start:22px;position:relative}.cf-list li:before{content:"✓";position:absolute;inset-inline-start:0;color:var(--green2);font-weight:800}
.cf-steps{grid-template-columns:repeat(5,1fr)}
.cf-rules{padding:0;list-style:none;display:grid;gap:8px}.cf-rules li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 14px;font-size:14.5px}
.cf-rules b{margin-inline-end:6px}
#cf-form fieldset{border:1px solid var(--line);border-radius:16px;background:#fff;padding:16px 18px 6px;margin:0 0 14px}
#cf-form legend{font-weight:800;padding:0 8px;font-size:16px}
#cf-form label{display:block;margin:0 0 14px;font-weight:600;font-size:14.5px}
#cf-form label small{display:block;font-weight:400;color:var(--muted);font-size:12.5px;line-height:1.6}
#cf-form input[type=text],#cf-form input[type=url],#cf-form input[type=email],#cf-form select,#cf-form textarea{display:block;width:100%;box-sizing:border-box;margin-top:5px;border:1px solid #cfd3c9;border-radius:10px;padding:9px 12px;font:inherit;font-weight:400;background:#fcfcfa}
#cf-form textarea{min-height:88px;resize:vertical}
#cf-form input:focus,#cf-form select:focus,#cf-form textarea:focus{outline:2px solid var(--green2);outline-offset:1px;border-color:transparent}
#cf-form .cf-two{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
#cf-form .cf-check{display:flex;gap:10px;align-items:flex-start;font-weight:400}
#cf-form .cf-check input{margin-top:6px;width:18px;height:18px;flex:none;accent-color:var(--green)}
#cf-form details{border:1px solid var(--line);border-radius:16px;background:#fff;padding:12px 18px;margin:0 0 14px}
#cf-form details summary{cursor:pointer;font-weight:800}
#cf-form details[open] summary{margin-bottom:12px}
#cf-form .req{color:#b3261e}
#cf-form .cf-bad input,#cf-form .cf-bad select,#cf-form .cf-bad textarea,#cf-form label.cf-bad{border-color:#b3261e;color:#b3261e}
.cf-hp{position:absolute;inset-inline-start:-9999px;width:1px;height:1px;overflow:hidden}
#cf-ts{min-height:70px;margin:6px 0 10px}
.cf-msg{min-height:22px;font-size:14px;margin:8px 0}.cf-msg.err{color:#b3261e}.cf-msg.warn{color:#69532d}
.cf-done{background:#e9f4e4;border:1px solid #bcd9b1;border-radius:14px;padding:16px 18px;font-weight:700}
.cf-privacy{font-size:13px;color:var(--muted)}
@media(max-width:860px){.cf-steps{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.cf-list,#cf-form .cf-two,.cf-steps{grid-template-columns:1fr}}
@media(max-width:860px){.price-grid,.steps{grid-template-columns:1fr 1fr}.disc-grid{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.price-grid,.steps,.bundle-grid,.disc-grid{grid-template-columns:1fr}.sp-head .main-nav{display:none}}
"""


def langs():
    return I.LANGS


def P(l):
    """Relative path prefix for a language (pages use <base href="/">)."""
    return '' if l == 'ar' else f'{l}/'


def esc(s):
    return H.escape(str(s), quote=True)


def prices():
    site = (root / 'site.js').read_text(encoding='utf-8')
    shop = (root / 'shop.js').read_text(encoding='utf-8')
    apps = {}
    for m in re.finditer(r"id:'([a-z0-9-]+)'[^\n]*?base:([0-9.]+)", site):
        apps[m.group(1)] = float(m.group(2))
    b = re.search(r'BUNDLE=\{([^}]*)\}', shop).group(1)
    bundle = {int(k): float(v) for k, v in re.findall(r'(\d+):([0-9.]+)', b)}
    codes = {}
    for m in re.finditer(r"'([a-z0-9-]+)':\{code:'([^']+)',price:([0-9.]+),until:'([0-9-]+)'\}", shop):
        codes[m.group(1)] = {'code': m.group(2), 'price': float(m.group(3)), 'until': m.group(4)}
    sc = re.search(r"SITE_CODE=\{code:'([A-Z0-9]+)',pct:([0-9.]+),until:'([0-9-]+)'\}", shop)
    site_code = {'code': sc.group(1), 'pct': float(sc.group(2)), 'until': sc.group(3)} if sc else None
    eg = re.search(r"EGP=\{rate:([0-9.]+)", shop)
    egp = {'rate': float(eg.group(1))} if eg else None
    return {'apps': apps, 'bundle': bundle, 'codes': codes, 'egp': egp, 'site_code': site_code}


def chrome(l):
    c = json.loads((SRC / 'chrome.json').read_text(encoding='utf-8'))
    if l in c:
        return c[l]
    return json.loads((SRC / f'pricing.{l}.json').read_text(encoding='utf-8'))['chrome']


def egp_amount(usd, rate):
    """EGP price: USD x the fixed rate, in whole pounds (35 x 50 = 1750)."""
    return int(round(usd * rate))


def egp_txt(v, l):
    return f'{v:,}'


def money(v):
    return ('$%d' % v) if float(v).is_integer() else ('$%.2f' % v)


def head(l, page, title, desc):
    rel = page + '.html'
    return (f'<!doctype html>\n<html lang="{l}" dir="{"rtl" if l in I.RTL else "ltr"}" data-url-lang="{l}">\n<head>\n'
            f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<base href="/">\n'
            f'<meta name="theme-color" content="#f5f5f1">\n'
            f'<meta name="description" content="{esc(desc)}">\n<title>{esc(title)}</title>\n'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">'
            f'<meta property="og:locale" content="{I.OG_LOCALE.get(l, l)}"><meta property="og:image" content="https://trigpointstudio.com/assets/{"og-home-ar" if l == "ar" else "og-home"}.jpg">\n'
            f'<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="favicon.svg">\n'
            f'<link rel="stylesheet" href="styles.css">\n<style>{CSS}</style>\n'
            f'{I.alt_block(rel, l)}\n</head>\n')


def header(l, page):
    c = chrome(l)
    p = P(l)
    n = nav_labels.labels(l)   # the same menu, words and order as the home, tools and app pages
    nav = (f'<a href="{p}index.html#apps">{esc(n["apps"])}</a><a href="{p}tools.html">{esc(n["tools"])}</a>'
           f'<a href="learn/{l}/">{esc(n["learn"])}</a><a href="{p}pricing.html"{' aria-current="page"' if page == 'pricing' else ''}>{esc(n["pricing"])}</a>'
           f'<a href="{p}about.html"{' aria-current="page"' if page == 'about' else ''}>{esc(n["about"])}</a><a href="{p}index.html#support">{esc(n["support"])}</a>')
    lang_links = ' '.join(f'<b>{NAMES[x]}</b>' if x == l else f'<a href="{P(x)}{page}.html" hreflang="{x}" lang="{x}">{NAMES[x]}</a>'
                          for x in I.LANGS)
    return (f'<body data-page="{page}">\n<header class="site-header sp-head"><div class="shell header-inner">'
            f'<a class="brand" href="{p}index.html">{LOGO}<span>Trigpoint Studio</span></a>'
            f'<nav class="main-nav">{nav}</nav></div></header>\n'
            f'<div class="shell sp-langs" aria-label="Language">{lang_links}</div>\n')


# the site assistant: a light bubble now, the assistant itself loads when it is tapped (see asst.js)
ASSISTANT = '<script defer src="asst.js"></script><script type="text/x-late" data-src="minisearch.min.js"></script><script type="text/x-late" data-src="kb.js"></script><script type="text/x-late" data-src="guides.js"></script><script type="text/x-late" data-src="assistant.js"></script>\n'


def footer(l):
    c = chrome(l)
    p = P(l)
    soc = ''.join(f'<a href="{u}" rel="noopener" target="_blank">{n}</a>' for n, u in SOCIAL)
    return (f'<footer class="sp-foot"><div class="shell"><a class="brand brand-footer" href="{p}index.html">{LOGO}<span>Trigpoint Studio</span></a>'
            f'<nav><a href="{p}pricing.html">{esc(c["pricing"])}</a><a href="{p}tools.html">{esc(c["tools"])}</a><a href="{p}contribute.html">{esc(c.get("contribute", ""))}</a>'
            f'<a href="learn/{l}/">{esc(c["learn"])}</a><a href="{p}about.html">{esc(c["about"])}</a><a href="{p}legal.html">{esc(c["legal"])}</a>'
            f'<a href="mailto:{EMAIL}">{EMAIL}</a><a href="https://wa.me/{WA}" rel="noopener" target="_blank">{esc(c["wa"])}</a></nav>'
            f'<div class="soc">{soc}</div></div></footer>\n' + ASSISTANT)


def fill_links(frag, l, page=''):
    p = P(l)
    frag = frag.replace('href="#', f'href="{p}{page}.html#')
    return (frag.replace('{P}', p).replace('{L}', l).replace('href="/learn/ar/"', f'href="learn/{l}/"')
            .replace('href="/learn/en/"', f'href="learn/{l}/"').replace('href="en/tools.html"', f'href="{p}tools.html"')
            .replace('href="tools.html"', f'href="{p}tools.html"').replace('href="legal.html"', f'href="{p}legal.html"')
            .replace('href="index.html"', f'href="{p}index.html"').replace('info@trigpointstudio.com', EMAIL))


def text_page(l, page):
    c = chrome(l)
    frag = fill_links((SRC / f'{page}.{l}.html').read_text(encoding='utf-8'), l, page)
    return (head(l, page, c[page + 'T'], c[page + 'D']) + header(l, page) +
            f'<main class="sp narrow">\n{frag}\n</main>\n' + footer(l) + '</body>\n</html>\n')


def pricing_page(l, pr):
    t = json.loads((SRC / f'pricing.{l}.json').read_text(encoding='utf-8'))
    p = P(l)
    apps = pr['apps']
    eg = t.get('eg') if pr.get('egp') else None

    def eg_line(aid, base):
        if not eg:
            return ''
        return f'<div class="price-eg">{esc(eg["cardLine"]).replace("{egp}", egp_txt(egp_amount(base, pr["egp"]["rate"]), l))}</div>'
    cards = []
    for aid, base in apps.items():
        name, blurb = t['apps'][aid]
        msg = t['waMsg'].replace('{app}', name)
        launch = ''
        code = pr['codes'].get(aid)
        if code:
            d = code['until']
            launch = (f'<div class="price-launch" data-until="{d}">' +
                      esc(t['launch']).replace('{p}', ('%g' % code['price'])).replace('{d}', f'<span data-date="{d}">{d}</span>') +
                      f' <code>{esc(code["code"])}</code></div>')
        cards.append(
            f'<article class="price-card" data-app="{aid}"><a class="price-shot" href="{p}products/{aid}.html" tabindex="-1" aria-hidden="true"><img src="assets/pricing/{aid}-{l if l == "ar" or (l == "ur" and aid == "waypoint107") else "en"}.webp" width="640" height="320" alt="" loading="lazy" decoding="async"></a><h2>{esc(name)}</h2><p>{esc(blurb)}</p>'
            f'<div class="price-big"><span data-usd="{base:g}">{money(base)}</span><small>USD · {esc(t["oneTime"])}</small></div>'
            f'<div class="price-loc" data-loc="{base:g}"></div>{eg_line(aid, base)}<div class="price-lic">{esc(t["license"])}</div>{launch}'
            f'<div class="price-actions"><a class="button button-dark" href="https://wa.me/{WA}?text={H.escape(__import__("urllib.parse").parse.quote(msg))}" rel="noopener" target="_blank">{esc(t["order"])}</a>'
            f'<a class="button button-light" href="{p}products/{aid}.html">{esc(t["details"])}</a>'
            f'<a class="button button-lime" data-pay="{aid}" rel="noopener" target="_blank">{esc(t["payOnline"])}</a></div></article>')
    total = sum(apps.values())
    bx = []
    for n, key in ((2, 'bundle2'), (3, 'bundle3')):
        off = pr['bundle'].get(n)
        if not off:
            continue
        offtxt = esc(t['off']).replace('{n}', f'{off:g}')
        if n == 3:
            after = round(total * (1 - off / 100), 2)
            bx.append(f'<div class="box box-shot"><img src="assets/hero/hero-{l if l in ("ar", "ur") else "en"}.webp" width="1100" height="840" alt="" loading="lazy" decoding="async"><b>{esc(t[key])}</b><div class="big"><del>{money(total)}</del>'
                      f'<span data-usd="{after:g}">{money(after)}</span></div><div class="price-loc" data-loc="{after:g}"></div><p>{offtxt}</p></div>')
        else:
            bx.append(f'<div class="box"><b>{esc(t[key])}</b><div class="big">{offtxt}</div></div>')
    disc = ''.join(f'<div class="box"><b>{esc(a)}</b><div class="big">{esc(b)}</div><p>{esc(c)}</p></div>' for a, b, c in t['disc'])
    scode = pr.get('site_code')
    if scode and t.get('siteCode'):
        d = scode['until']
        h, big, note = t['siteCode']
        disc = (f'<div class="box" data-until="{d}"><b>{esc(h)}</b><div class="big">{esc(big).replace("{p}", "%g" % scode["pct"])}</div>'
                f'<p>{esc(note).replace("{code}", f"<code>{esc(scode["code"])}</code>")}</p></div>') + disc
    cmp = ''.join(f'<tr><td>{esc(a)}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in t['cmp'])
    how = ''.join(f'<li><b>{esc(a)}</b>{esc(b)}</li>' for a, b in t['how'])
    faq = ''.join(f'<details><summary>{esc(a)}</summary><p>{esc(b)}</p></details>' for a, b in t['faq'])
    ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'item': {'@type': 'SoftwareApplication', 'name': t['apps'][aid][0],
         'operatingSystem': 'Android, Windows', 'applicationCategory': 'EducationalApplication',
         'url': 'https://trigpointstudio.com' + ('' if l == 'ar' else '/' + l) + '/products/' + aid,
         'offers': {'@type': 'Offer', 'price': f'{base:g}', 'priceCurrency': 'USD', 'availability': 'https://schema.org/InStock'}}}
        for i, (aid, base) in enumerate(apps.items())]}
    ld = [ld, {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': l, 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']]}]
    data = {'lang': l, 'apps': apps, 'rateSrc': t['rateSrc'], 'rateFail': t['rateFail'], 'pay': {}}
    egsec = eg_section(l, t, pr) if eg else ''
    egjump = f'<a class="eg-jump text-link" href="{p}pricing.html#egypt">{esc(eg["jump"])}</a>' if eg else ''
    body = f"""<main class="sp">
<h1>{t['h1']}</h1>
<p class="lead">{esc(t['lead'])}</p>
<div class="cur-row"><label for="cur">{esc(t['curLabel'])}</label><select id="cur"></select></div>
<p class="cur-note" id="cur-note">{esc(t['curNote'])}</p>
{egjump}
<div class="price-grid">{''.join(cards)}</div>
{('<p class="cur-note price-terms">' + esc(t['termsNote']) + '</p>') if t.get('termsNote') else ''}
{egsec}
<h2>{esc(t['bundleH'])}</h2>
<div class="bundle-grid">{''.join(bx)}</div>
<p class="cur-note">{esc(t['bundleNote'])}</p>
<h2>{esc(t['discH'])}</h2>
<div class="disc-grid">{disc}</div>
<p class="cur-note">{esc(t['discNote'])}</p>
<h2>{esc(t['cmpH'])}</h2>
<table class="cmp"><thead><tr><th></th><th>{esc(t['cmpFree'])}</th><th>{esc(t['cmpFull'])}</th></tr></thead><tbody>{cmp}</tbody></table>
<h2>{esc(t['howH'])}</h2>
<ol class="steps">{how}</ol>
<h2>{esc(t['refundH'])}</h2>
<p>{esc(t['refund'])} <a class="text-link" href="{p}legal.html">{esc(t['refundLink'])}</a></p>
<h2>{esc(t['faqH'])}</h2>
<div class="faq">{faq}</div>
<p class="rates-src" id="rates-src"></p>
</main>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>
<script>window.TP_PRICING={json.dumps(data, ensure_ascii=False)};</script>
<script defer src="pricing.js"></script>
"""
    c = chrome(l)
    return head(l, 'pricing', t['title'], t['desc']) + header(l, 'pricing') + body + footer(l) + '</body>\n</html>\n'


def eg_section(l, t, pr):
    """'Paying from Egypt' block: fixed EGP prices, a WhatsApp button per line with a ready message, and the steps.
    No wallet number is ever written into the page: the payment details are sent in the WhatsApp reply."""
    from urllib.parse import quote
    eg, rate, apps = t['eg'], pr['egp']['rate'], pr['apps']
    names = {aid: t['apps'][aid][0] for aid in apps}

    def wa(name, amount):
        msg = eg['waMsg'].replace('{app}', name).replace('{egp}', egp_txt(amount, l))
        return f'https://wa.me/{WA}?text={H.escape(quote(msg))}'

    def row(label, sub, amount, wa_name):
        return (f'<tr><td><b>{esc(label)}</b>{f"<small>{sub}</small>" if sub else ""}</td>'
                f'<td class="egp">{egp_txt(amount, l)} <small>{esc(eg["cur"])}</small></td>'
                f'<td><a class="button button-dark" href="{wa(wa_name, amount)}" rel="noopener" target="_blank">{esc(eg["order"])}</a></td></tr>')
    rows = []
    for aid, base in apps.items():
        sub = ''
        code = pr['codes'].get(aid)
        if code:
            d = code['until']
            sub = (f'<span data-until="{d}">' + esc(eg['launch']).replace('{egp}', egp_txt(egp_amount(code['price'], rate), l))
                   .replace('{d}', f'<span data-date="{d}">{d}</span>') + f' <code>{esc(code["code"])}</code></span>')
        rows.append(row(names[aid], sub, egp_amount(base, rate), names[aid]))
    ids = list(apps)
    off2, off3 = pr['bundle'].get(2), pr['bundle'].get(3)
    if off2:
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                a, b = ids[i], ids[j]
                usd = round((apps[a] + apps[b]) * (1 - off2 / 100), 2)
                nm = f'{names[a]} + {names[b]}'
                rows.append(row(nm, esc(t['off']).replace('{n}', f'{off2:g}'), egp_amount(usd, rate), nm))
    if off3:
        usd = round(sum(apps.values()) * (1 - off3 / 100), 2)
        rows.append(row(t['bundle3'], esc(t['off']).replace('{n}', f'{off3:g}'), egp_amount(usd, rate), t['bundle3']))
    steps = ''.join(f'<li><b>{esc(a)}</b>{esc(b)}</li>' for a, b in eg['how'])
    trust = ''.join(f'<li>{esc(x)}</li>' for x in eg.get('trust', []))
    faq = ''.join(f'<details><summary>{esc(a)}</summary><p>{esc(b)}</p></details>' for a, b in eg.get('faq', []))
    p = P(l)
    return (f'<section class="eg-pay" id="egypt"><h2>{esc(eg["h"])}</h2><p class="lead">{esc(eg["lead"])}</p>'
            f'<ul class="eg-trust">{trust}</ul>'
            f'<table class="eg-table"><tbody>{"".join(rows)}</tbody></table>'
            f'<p class="cur-note">{esc(eg["discNote"])} <a class="text-link" href="{p}index.html#apps">{esc(eg["tryLink"])}</a></p>'
            f'<h3>{esc(eg["howH"])}</h3><ol class="steps eg-steps">{steps}</ol>'
            f'<h3>{esc(eg["faqH"])}</h3><div class="faq">{faq}</div>'
            f'<p class="eg-warn">{esc(eg["warn"])}</p></section>')


def contribute_page(l):
    t = json.loads((SRC / f'contribute.{l}.json').read_text(encoding='utf-8'))
    p = P(l)
    f, o = t['f'], t['opt']
    api = re.search(r"url:\s*'([^']*)'", (root / 'counters.js').read_text(encoding='utf-8')).group(1)

    def lab(k, inner, req=False):
        name, hint = f[k]
        star = ' <span class="req">*</span>' if req else ''
        return f'<label>{esc(name)}{star}{f"<small>{esc(hint)}</small>" if hint else ""}{inner}</label>'

    def inp(k, req=False, typ='text', mx=None, extra=''):
        m = f' maxlength="{mx}"' if mx else ''
        return lab(k, f'<input type="{typ}" name="{k}"{m}{" required" if req else ""}{extra}>', req)

    def area(k, req=False, mx=None):
        m = f' maxlength="{mx}"' if mx else ''
        return lab(k, f'<textarea name="{k}"{m}{" required" if req else ""}></textarea>', req)

    def sel(k, req=True):
        opts = f'<option value="">{esc(o["choose"])}</option>' + ''.join(f'<option value="{v}">{esc(n)}</option>' for v, n in o[k].items())
        return lab(k, f'<select name="{k}"{" required" if req else ""}>{opts}</select>', req)

    how = ''.join(f'<li><b>{esc(a)}</b>{esc(b)}</li>' for a, b in t['how'])
    rules = ''.join(f'<li><b>{esc(a)}:</b>{esc(b)}</li>' for a, b in t['rules'])
    acc = ''.join(f'<li>{esc(x)}</li>' for x in t['accept'])
    faq = ''.join(f'<details><summary>{esc(a)}</summary><p>{esc(b)}</p></details>' for a, b in t['faq'])
    checks = ''.join(f'<label class="cf-check"><input type="checkbox" name="{c}" required><span>{esc(t[c])} <span class="req">*</span></span></label>' for c in ('c1', 'c2', 'c3', 'c4'))
    form = f"""<form id="cf-form" autocomplete="on">
<p class="cur-note">{esc(t['req'])}</p>
<fieldset><legend>{esc(t['s1'])}</legend>
{inp('name', True, mx=80)}
<div class="cf-two">{sel('type')}{sel('cat')}</div>
{inp('summary', True, mx=160)}
{inp('url', True, 'url', 400, ' dir="ltr" placeholder="https://"')}
<div class="cf-two">{sel('license')}{sel('source')}</div>
<div data-when="license=other">{inp('licenseOther', mx=120)}</div>
{inp('platform', True, mx=300)}
</fieldset>
<fieldset><legend>{esc(t['s2'])}</legend>
{area('problem', True, 1500)}{area('features', True, 2000)}{area('usage', True, 2500)}
</fieldset>
<details><summary>{esc(t['s3'])}</summary>
<div class="cf-two">{inp('commands', mx=300, extra=' dir="ltr"')}{inp('version', mx=60)}</div>
{inp('media', mx=400, extra=' dir="ltr"')}
{area('roadmap', mx=1500)}{area('limits', mx=1000)}{area('faq', mx=2000)}
</details>
<fieldset><legend>{esc(t['s4'])}</legend>
<div class="cf-two">{inp('author', True, mx=100)}{sel('role')}</div>
<div data-when="role=permission">{area('permission', mx=500)}</div>
{area('about', True, 300)}
{inp('profile', True, 'url', 300, ' dir="ltr" placeholder="https://"')}
<div class="cf-two">{inp('email', True, 'email', 200, ' dir="ltr" autocomplete="email"')}{inp('country', mx=60, extra=' autocomplete="country-name"')}</div>
{area('links', mx=600)}
{area('note', mx=1000)}
</fieldset>
<fieldset><legend>{esc(t['s5'])}</legend>{checks}</fieldset>
<div class="cf-hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div id="cf-ts"></div>
<button type="submit" class="button button-dark">{esc(t['cta'])}</button>
<p id="cf-msg" class="cf-msg" role="status" aria-live="polite"></p>
<p class="cf-privacy">{esc(t['privacy'])} <a class="text-link" href="{p}legal.html">{esc(t['privacyLink'])}</a>.</p>
</form>"""
    body = f"""<main class="sp narrow">
<h1>{t['h1']}</h1>
<p class="lead">{esc(t['lead'])}</p>
<div class="cf-hero"><a class="button button-dark" href="{p}contribute.html#send">{esc(t['cta'])}</a><a class="text-link" href="{p}tools.html">{esc(chrome(l)['tools'])}</a></div>
<h2>{esc(t['acceptH'])}</h2>
<ul class="cf-list">{acc}</ul>
<h2>{esc(t['howH'])}</h2>
<ol class="steps cf-steps">{how}</ol>
<h2>{esc(t['rulesH'])}</h2>
<ul class="cf-rules">{rules}</ul>
<h2 id="send">{esc(t['formH'])}</h2>
<p id="cf-closed" class="sp-note" hidden></p>
<p id="cf-done" class="cf-done" role="status" hidden></p>
{form}
<h2>{esc(t['faqH'])}</h2>
<div class="faq">{faq}</div>
</main>
<script>window.TP_CONTRIB={json.dumps({'lang': l, 'api': api, 'sitekey': TURNSTILE_SITEKEY})};</script>
<script defer src="contribute.js"></script>
"""
    return head(l, 'contribute', t['title'], t['desc']) + header(l, 'contribute') + body + footer(l) + '</body>\n</html>\n'


def build():
    pr = prices()
    made = []
    for page in ('about', 'pricing', 'legal', 'contribute'):
        for l in I.LANGS:
            if page == 'pricing':
                if not (SRC / f'pricing.{l}.json').exists():
                    continue
                s = pricing_page(l, pr)
            elif page == 'contribute':
                if not (SRC / f'contribute.{l}.json').exists():
                    continue
                s = contribute_page(l)
            else:
                if not (SRC / f'{page}.{l}.html').exists():
                    continue
                s = text_page(l, page)
            out = root / (P(l) + page + '.html')
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(s, encoding='utf-8')
        made.append(page + '.html')
    print('static pages:', ', '.join(made))
    return made


if __name__ == '__main__':
    build()
