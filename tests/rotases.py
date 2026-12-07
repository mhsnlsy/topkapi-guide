# Route "Next stop" while narration plays: the player must move on to the next building's narration.
import os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 1200, 'height': 800}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.add_init_script("HTMLMediaElement.prototype.play=function(){this._p=1;window.__s=this.src;this.dispatchEvent(new Event('play'));return Promise.resolve()};Object.defineProperty(HTMLMediaElement.prototype,'paused',{get(){return !this._p}});HTMLMediaElement.prototype.pause=function(){this._p=0;this.dispatchEvent(new Event('pause'))}")
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    g.evaluate("typeof hosKapat==='function'&&hosKapat()")
    g.evaluate("rtStart(rtDef()[0].id)"); g.wait_for_timeout(1500)
    g.click('#panel .ses button'); g.wait_for_timeout(500)
    a = g.evaluate('window.__s')
    g.click('#rbX'); g.wait_for_timeout(2500)
    c = g.evaluate('window.__s')
    print(a, c, errs)
    assert a and c and a != c, 'narration did not advance'
    assert g.evaluate("window.tpSesCalan()"), 'not playing'
    print('rota ses ok')
