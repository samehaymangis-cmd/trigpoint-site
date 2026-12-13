"""Country share pages: /eg/, /sa/, /us/, /ae/, /kw/, /qa/, /bh/ (home + the three app pages).
Social networks (WhatsApp, Facebook, X, LinkedIn) read the link preview from the page HTML and never
run scripts, so each country needs its own address with its own picture and text.
Each copy: own og:image/title/description, canonical to the main page, noindex (no duplicate pages
in Google), and presets the visitor's region (only if they have not chosen one).
Called by stamp.py after the English pages are built; never edit the copies by hand.
Share images: assets/share/<cc>-<page>.jpg (1200x630), made by scripts/share/make_share.py."""
import json, pathlib, re

SITE = 'https://trigpoint-studio.pages.dev'
root = pathlib.Path(__file__).parent
DATA = json.loads((root / 'scripts/share/share.json').read_text(encoding='utf-8'))
PAGES = {'home': 'index.html', 'drone': 'products/waypoint107.html', 'gisp': 'products/benchmark-gisp.html', 'pmp': 'products/baseline-pmp.html'}


def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def build():
    n = 0
    for cc, c in DATA.items():
        lang = c['lang']
        for key, rel in PAGES.items():
            src = root / ('en/' + rel if lang == 'en' else rel)
            s = src.read_text(encoding='utf-8')
            t = c['pages'][key]
            main = SITE + ('/en/' if lang == 'en' else '/') + ('' if rel == 'index.html' else rel[:-5])
            img = f'{SITE}/assets/share/{cc.lower()}-{key}.jpg'
            # strip old preview / canonical / alternate tags, then add ours
            s = re.sub(r'<meta property="og:[^"]+" content="[^"]*">', '', s)
            s = re.sub(r'<meta name="twitter:[^"]+" content="[^"]*">', '', s)
            s = re.sub(r'<!--alt-->.*?<!--/alt-->', '', s, flags=re.S)
            s = re.sub(r'<link rel="canonical"[^>]*>', '', s)
            s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(t["d"])}">', s, count=1)
            s = re.sub(r'<title>[^<]*</title>', f'<title>{esc(t["t"])}</title>', s, count=1)
            depth = rel.count('/') + 1
            s = re.sub(r'<base href="[^"]*">', f'<base href="{"../" * depth}">', s, count=1)
            if '<base ' not in s:
                s = re.sub(r'(<head[^>]*>)', rf'\1<base href="{"../" * depth}">', s, count=1)
            head = (f'<meta name="robots" content="noindex,follow"><link rel="canonical" href="{main}">'
                    f'<meta property="og:title" content="{esc(t["t"])}"><meta property="og:description" content="{esc(t["d"])}">'
                    f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                    f'<meta property="og:url" content="{SITE}/{cc.lower()}/{"" if rel == "index.html" else rel[:-5]}"><meta property="og:type" content="website">'
                    f'<meta property="og:locale" content="{c["locale"]}"><meta name="twitter:card" content="summary_large_image">'
                    f'<script>try{{if(!localStorage.getItem("tp-region"))localStorage.setItem("tp-region","{cc.lower()}");if(!localStorage.getItem("afaqware-language"))localStorage.setItem("afaqware-language","{lang}")}}catch(e){{}}</script>')
            s = s.replace('</head>', head + '</head>', 1)
            s = re.sub(r'^<!--[^\n]*-->\n', '', s)
            s = '<!-- Country share page made by share_pages.py; edit the Arabic page instead. -->\n' + s
            out = root / cc.lower() / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(s, encoding='utf-8'); n += 1
    print('country share pages:', n)


if __name__ == '__main__':
    build()
