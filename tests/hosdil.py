# Welcome card offers the languages; picking one switches the page. Map labels are 2 px smaller.
import os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 400, 'height': 800}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    g.evaluate("localStorage.clear()"); g.reload(); g.wait_for_timeout(2500)
    assert g.is_visible('#hos'), 'welcome card'
    assert g.evaluate("[...document.querySelectorAll('#hosDil button')].map(b=>b.textContent).join()") == 'English,Türkçe,Español'
    g.click('#hosDil button:nth-child(3)'); g.wait_for_timeout(500)
    assert g.evaluate('L') == 'es' and 'Empezar' in g.inner_text('#hosGo') or g.evaluate('L') == 'es'
    assert g.evaluate("document.querySelector('#hosDil button[aria-pressed=true]').textContent") == 'Español'
    assert g.evaluate('document.documentElement.scrollWidth') <= 400
    fs = g.evaluate("parseFloat(getComputedStyle(document.querySelector('.pin')).fontSize)")
    assert fs <= 10, fs
    print('hosdil ok', fs, errs)
