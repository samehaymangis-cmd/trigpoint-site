"""Builds the WhatsApp bot's answers from the site assistant (kb.js) and wraps the search library for the worker.
Run after any change to kb.js:  python3 whatsapp-bot/build.py"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s = open(os.path.join(ROOT, 'kb.js'), encoding='utf8').read()
kb = json.loads(s[s.index('{'):s.rindex('}') + 1])
data = {'meta': kb['meta'], 't': kb['t']}
with open(os.path.join(HERE, 'src', 'kb-data.js'), 'w', encoding='utf8') as f:
    f.write('/* Built by whatsapp-bot/build.py from the site assistant (kb.js). Do not edit by hand. */\nexport default ')
    json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    f.write(';\n')
ms = open(os.path.join(ROOT, 'app-help', 'minisearch.min.js'), encoding='utf8').read()
with open(os.path.join(HERE, 'src', 'minisearch.js'), 'w', encoding='utf8') as f:
    f.write('/* MiniSearch (MIT license, see minisearch-LICENSE.txt), wrapped as a module for the worker. */\n'
            'const module = { exports: {} }; const exports = module.exports;\n'
            + ms + '\nexport default module.exports;\n')
import shutil; shutil.copy(os.path.join(ROOT, 'app-help', 'minisearch-LICENSE.txt'), os.path.join(HERE, 'src'))
print('topics:', {l: len(v) for l, v in kb['t'].items()})
