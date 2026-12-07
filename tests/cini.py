# Tiles tab opens the tile guide card (EN/TR/ES, no horizontal scroll at 400 px); museum texts exist.
import os, json
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
V = json.load(open(root + '/veri.json'))
assert V['ES'] == 1
for L in ('en', 'es'):
    assert len(V['CN'][L]['s']) == 12
txt = json.dumps(V, ensure_ascii=False)
for w in ('Clock Museum', 'Darphane', 'Şerbethane', 'Museo de Relojes', 'Mabeyn'):
    assert w in txt, w
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 400, 'height': 800}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    g.evaluate("hosKapat()")
    for want, key in (('en', 'İznik'), ('tr', 'İznik'), ('es', 'İznik')):
        g.evaluate("L!=='%s'&&document.querySelector('#bDil').click()" % want) if False else None
        for _ in range(3):
            if g.evaluate('L') == want: break
            g.evaluate("document.querySelector('#bDil').click()"); g.wait_for_timeout(300)
        g.evaluate("document.querySelector('#bCini').click()"); g.wait_for_timeout(600)
        g.evaluate("document.querySelector('#panel .genis').click()"); g.wait_for_timeout(300)
        t = g.inner_text('#panel')
        assert key in t and '1616' in t, (want, t[:200])
        assert g.evaluate('document.documentElement.scrollWidth') <= 400
        g.evaluate("document.querySelector('#bCini').click()"); g.wait_for_timeout(300)
    print('cini ok', errs)
