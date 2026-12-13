"""Makes the 1200x630 link-preview images for the country share pages (assets/share/<cc>-<page>.jpg).
Run: python3 scripts/share/make_share.py [FONT_DIR]   (needs Playwright + Chromium).
FONT_DIR holds IBM Plex Sans / IBM Plex Sans Arabic .woff2 (default: the marketing kit folder)."""
import asyncio, json, pathlib, sys, base64
from playwright.async_api import async_playwright

here = pathlib.Path(__file__).parent
root = here.parents[1]
FONTS = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/wa-kit/src')
D = json.loads((here / 'share.json').read_text(encoding='utf-8'))
TH = {'home': ('#0f2a24', '#1d5b48', '#d7f16f', '#10200a'), 'drone': ('#06263d', '#1a86b0', '#ffb547', '#1b1406'),
      'gisp': ('#052b2a', '#17a093', '#c8f25a', '#0e1a05'), 'pmp': ('#0b1430', '#3555b5', '#ffd166', '#1a1300')}
ICON = {'drone': 'wp-icon.png', 'gisp': 'gisp-icon.png', 'pmp': 'pmp-icon.png'}
NAME = {'drone': 'Waypoint 107', 'gisp': 'Benchmark GISP', 'pmp': 'Baseline PMP'}


def uri(p):
    return 'data:image/png;base64,' + base64.b64encode((here / p).read_bytes()).decode()


def font(n):
    return f"url(file://{FONTS / n})"


def page(cc, key, t, rtl):
    a, b, acc, ink = TH[key]
    icons = ''.join(f'<img src="{uri(ICON[k])}">' for k in (['drone', 'gisp', 'pmp'] if key == 'home' else [key]))
    name = 'Trigpoint Studio' if key == 'home' else NAME[key]
    return f"""<!doctype html><html dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8"><style>
@font-face{{font-family:PA;src:{font('IBMPlexSansArabic-Bold.woff2')};font-weight:700}}
@font-face{{font-family:PA;src:{font('IBMPlexSansArabic-SemiBold.woff2')};font-weight:600}}
@font-face{{font-family:PL;src:{font('IBMPlexSans-Bold.woff2')};font-weight:700}}
@font-face{{font-family:PL;src:{font('IBMPlexSans-SemiBold.woff2')};font-weight:600}}
*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;overflow:hidden;font-family:{'PA,PL' if rtl else 'PL,PA'},sans-serif;color:#fff;
background:radial-gradient(900px 500px at {'15%' if rtl else '85%'} 0%,{b} 0%,transparent 70%),linear-gradient(140deg,{a},{a} 40%,{b});position:relative}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffffff10 1px,transparent 1px),linear-gradient(90deg,#ffffff10 1px,transparent 1px);background-size:60px 60px}}
.w{{position:absolute;inset:64px 70px;display:flex;flex-direction:column}}
.pill{{align-self:flex-start;background:#ffffff1c;border:2px solid #ffffff38;border-radius:999px;padding:8px 22px;font-size:26px;font-weight:600}}
.pill i{{display:inline-block;width:12px;height:12px;border-radius:50%;background:{acc};margin-inline-end:12px;vertical-align:middle}}
h1{{font-size:{62 if rtl else 64}px;line-height:1.18;font-weight:700;margin-top:34px;max-width:{820 if key != 'home' else 1060}px}}
p{{font-size:30px;font-weight:600;color:#ffffffd9;margin-top:20px;max-width:840px}}
.foot{{margin-top:auto;display:flex;align-items:center;gap:18px}}.foot b{{font-family:PL;font-size:30px}}.foot span{{font-family:PL;font-size:22px;opacity:.75;direction:ltr}}
.cta{{margin-inline-start:auto;background:{acc};color:{ink};font-weight:700;font-size:28px;border-radius:16px;padding:14px 26px}}
.icons{{position:absolute;{'left' if rtl else 'right'}:70px;top:{150 if key == 'home' else 120}px;display:flex;gap:18px}}
.icons img{{width:{120 if key == 'home' else 230}px;height:{120 if key == 'home' else 230}px;border-radius:24%;box-shadow:0 20px 50px #0007}}
</style></head><body><div class="grid"></div>{'' if key == 'home' else f'<div class="icons">{icons}</div>'}
<div class="w"><div class="pill"><i></i>{t['b']}</div><h1>{t['h']}</h1><p>{t['s']}</p>
<div class="foot">{f'<div class="icons" style="position:static;gap:10px">{icons}</div>' if key == 'home' else ''}<div><b>{name}</b><br><span>trigpoint-studio.pages.dev</span></div><div class="cta">{'حمّل مجانًا ↓' if rtl else 'Download free ↓'}</div></div></div></body></html>"""


async def main():
    out = root / 'assets/share'; out.mkdir(parents=True, exist_ok=True)
    tmp = here / '_tmp.html'
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={'width': 1200, 'height': 630})
        n = 0
        for cc, c in D.items():
            for key, t in c['pages'].items():
                tmp.write_text(page(cc, key, t, c['lang'] == 'ar'), encoding='utf-8')
                await pg.goto(tmp.as_uri()); await pg.wait_for_timeout(150)
                await pg.screenshot(path=str(out / f'{cc.lower()}-{key}.jpg'), type='jpeg', quality=86); n += 1
        await br.close()
    tmp.unlink()
    print('share images:', n)

asyncio.run(main())
