"""Add ?v=<content hash> to every local .js/.css reference in the HTML pages,
so browsers always load the latest file after an update. Run before each push."""
import hashlib,re,pathlib
root=pathlib.Path(__file__).parent
def h(rel):
    p=root/rel
    return hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else None
pat=re.compile(r'((?:src|href)=")((?:assets/vendor/)?[\w.\-]+\.(?:js|css))(\?v=[0-9a-f]+)?(")')
n=0
for f in list(root.glob('*.html'))+list(root.glob('products/*.html'))+list(root.glob('tools/*.html')):
    s=f.read_text(encoding='utf-8')
    def rep(m):
        v=h(m.group(2));return m.group(1)+m.group(2)+(f'?v={v}' if v else '')+m.group(4)
    t=pat.sub(rep,s)
    if t!=s: f.write_text(t,encoding='utf-8');n+=1
print('pages stamped:',n)
