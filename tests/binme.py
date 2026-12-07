# Phone layout: menu, player bar and route bar must not overlap; route starts at the Imperial Gate; settings card hides the labels.
import os, json
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
R = json.load(open(root + '/kay/rota.json'))['routes']
assert [r for r in R if r['id'] == 'hh'][0]['stops'][0] == 'k29'
def inter(a, b): return not (a['b'] <= b['t'] or b['b'] <= a['t'] or a['r'] <= b['l'] or b['r'] <= a['l'])
BOX = "e=>{const r=document.querySelector(e);if(!r||!r.offsetHeight)return null;const b=r.getBoundingClientRect();return{t:b.top,b:b.bottom,l:b.left,r:b.right}}"
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 400, 'height': 800}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.route('**/audio/**', lambda r: r.fulfill(body=b'', content_type='audio/mpeg'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    g.evaluate("hosKapat()")
    g.evaluate("document.querySelector('#bRota2').click()"); g.wait_for_timeout(400)
    g.evaluate("[...document.querySelectorAll('#rotKart .rr')].find(x=>/Harem/i.test(x.innerText)||1).click()"); g.wait_for_timeout(1200)
    g.evaluate("document.querySelector('#bMenu').click()"); g.wait_for_timeout(500)
    g.evaluate("document.getElementById('sesBar').innerHTML='<span class=ad>Test title</span>';document.getElementById('sesBar').hidden=false"); g.wait_for_timeout(600)
    boxes = {s: g.evaluate("(%s)('%s')" % (BOX, s)) for s in ('#top', '#rotBar', '#sesBar', '#gez')}
    print(boxes)
    for a, c in (('#top', '#rotBar'), ('#top', '#sesBar'), ('#rotBar', '#sesBar')):
        if boxes[a] and boxes[c]: assert not inter(boxes[a], boxes[c]), (a, c, boxes)
    vis = g.evaluate("getComputedStyle(document.querySelector('#gez')).visibility")
    assert vis == 'hidden', vis
    assert g.evaluate('document.documentElement.scrollWidth') <= 400
    print('binme ok', errs)
