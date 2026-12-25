"""Puts the help assistant into an app's www folder:  python3 add-to-app.py <www folder> <waypoint107|benchmark-gisp|baseline-pmp>
Copies dist/<app>/ to <www>/tp-help/ and adds one script line to <www>/index.html (once)."""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
www, app = sys.argv[1], sys.argv[2]
src = os.path.join(HERE, 'dist', app)
if not os.path.isdir(src): sys.exit('unknown app: ' + app)
idx = os.path.join(www, 'index.html')
if not os.path.isfile(idx): sys.exit('no index.html in ' + www)
dst = os.path.join(www, 'tp-help')
shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst)
s = open(idx, encoding='utf8').read()
if 'tp-help/tp-help-boot.js' not in s:
    s = s.replace('</body>', '<script src="tp-help/tp-help-boot.js" defer></script>\n</body>', 1)
    open(idx, 'w', encoding='utf8').write(s)
print('done:', dst)
