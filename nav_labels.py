"""nav_labels.py: the header menu labels, read from the same tables the pages use at run time
(site.js UI and free.js FREE_UI), so the guides and the static pages show the very same menu.
labels(lang) -> {'apps','tools','learn','pricing','about','support'}"""
import re
from pathlib import Path

root = Path(__file__).resolve().parent
ORDER = ('ar', 'en', 'ur', 'tr', 'fr', 'de', 'es')
KEYS = {'apps': 'navApps', 'tools': 'navTools', 'learn': 'navLearn', 'pricing': 'navActivation',
        'about': 'navAbout', 'support': 'navSupport'}


def _blocks(src, start):
    s = (root / src).read_text(encoding='utf-8')
    i = s.find(start)
    pos = [(l, m.start()) for l in ORDER for m in [re.search(r'\n\s*' + l + r'\s*:\s*\{', s[i:])] if m]
    pos = sorted((l, i + p) for l, p in pos)
    pos.sort(key=lambda x: x[1])
    out = {}
    for n, (l, p) in enumerate(pos):
        end = pos[n + 1][1] if n + 1 < len(pos) else len(s)
        out[l] = s[p:end]
    return out


_cache = None


def labels(lang):
    global _cache
    if _cache is None:
        _cache = {}
        ui = _blocks('site.js', 'const UI={')
        fr = _blocks('free.js', 'const FREE_UI = {')
        for l in ORDER:
            d = {}
            for k, js in KEYS.items():
                for b in (ui.get(l, ''), fr.get(l, '')):   # free.js wins, as it does at run time
                    v = re.findall(js + r":'([^']*)'", b)
                    if v:
                        d[k] = v[-1]
            _cache[l] = d
    return _cache[lang]


if __name__ == '__main__':
    for l in ORDER:
        print(l, labels(l))
