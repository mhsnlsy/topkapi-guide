# Settings > Reset: listened marks and every tp* key are cleared, caches deleted, page reloads.
import os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 1200, 'height': 800}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    g.evaluate("hosKapat()")
    g.evaluate("localStorage.setItem('tpDinle','{\"x.mp3\":{\"p\":50,\"d\":60,\"k\":1}}');localStorage.setItem('tpHiz','1.5');localStorage.setItem('dil','en')")
    g.is_visible('#bAyar') or g.click('#bMenu' if g.is_visible('#bMenu') else '#bDaha'); g.click('#bAyar'); g.wait_for_timeout(500)
    g.click('#ayRB'); assert 'again' in g.inner_text('#ayRB').lower(), g.inner_text('#ayRB')
    assert g.evaluate("localStorage.getItem('tpDinle')") is not None
    with g.expect_navigation(): g.click('#ayRB')
    g.wait_for_timeout(1500)
    assert g.evaluate("localStorage.getItem('tpDinle')") is None and g.evaluate("localStorage.getItem('tpHiz')") is None
    assert g.evaluate("localStorage.getItem('dil')") == 'en'
    print('sifirla ok', errs)
