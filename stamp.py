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
def h(rel):
    p=root/rel
    return hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else None
pat=re.compile(r'((?:src|href)=")((?:assets/vendor/|i18n/)?[\w.\-]+\.(?:js|css))(\?v=[0-9a-f]+)?(")')
n=0
for f in list(root.glob('*.html'))+list(root.glob('products/*.html'))+list(root.glob('tools/*.html'))+[p for lg in ('en','ur','tr','fr','de','es') for p in root.glob(lg+'/**/*.html')]+[p for cc in ('eg','sa','us','ae','kw','qa','bh') for p in root.glob(cc+'/**/*.html')]:
    s=f.read_text(encoding='utf-8')
    def rep(m):
        v=h(m.group(2));return m.group(1)+m.group(2)+(f'?v={v}' if v else '')+m.group(4)
    t=pat.sub(rep,s)
    if t!=s: f.write_text(t,encoding='utf-8');n+=1
print('pages stamped:',n)
