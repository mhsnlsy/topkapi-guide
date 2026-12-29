# Navigation as a visitor uses it, phone and computer: a tapped building never shrinks, one tap = one action, double tap goes closer,
# the ground follows the finger, Back closes cards, the Imperial Mint label is on the first screen, a sideways phone can start.
import os, time
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
AT = "([x,y,z,u,e])=>{kartKapat();H1=null;Haz=Hel=null;az=0;el=e;uz=u;hed=new THREE.Vector3(X(x),0,Z(y));kam()}"
UNDER = """([x,y])=>{const rc=new THREE.Raycaster();rc.setFromCamera({x:x/innerWidth*2-1,y:-y/innerHeight*2+1},cam);
const h=rc.intersectObjects(Y.map(o=>o.g),true).find(h=>durum(h.object.userData.o)!==0);window.T_=h&&h.object.userData.o;return T_?depth(T_):null}"""
DEPTH = "window.depth=o=>o.mer.clone().sub(cam.position).dot(cam.getWorldDirection(new THREE.Vector3()));0"
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    def page(w, h, touch):
        c = b.new_context(viewport={'width': w, 'height': h}, has_touch=touch, is_mobile=touch); g = c.new_page(); g.errs = []
        g.on('pageerror', lambda e: g.errs.append(str(e)))
        g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
        g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500); g.evaluate(DEPTH); return g
    pin = "t=>{const b=[...document.querySelectorAll('#pins .pin')].find(b=>b.style.display!=='none'&&b.textContent.includes(t));if(!b)return null;const r=b.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}"
    for w, h, touch in ((390, 844, True), (1366, 768, False)):
        g = page(w, h, touch); tap = g.touchscreen.tap if touch else g.mouse.click
        g.evaluate("hosKapat();window.tpRM=1;0"); g.evaluate("touch=>{if(touch)kartKapat()}", touch); g.wait_for_timeout(1500)
        assert g.evaluate(pin, 'Imperial Mint Museums'), (w, 'mint label on the first screen')
        n = 0
        for x, y in ((300, 1100), (880, 900), (780, 1700), (300, 2900), (420, 1650), (1180, 1600)):
            for u, e in ((300, .5), (700, .9), (2500, .6)):
                for fx, fy in ((.5, .45), (.55, .64)):
                    g.evaluate(AT, [x, y, 0, u, e]); g.wait_for_timeout(250); g.evaluate(AT, [x, y, 0, u, e])
                    pt = (w * fx, h * fy)
                    d0 = g.evaluate(UNDER, pt)
                    if not d0 or g.evaluate("([x,y])=>document.elementFromPoint(x,y).tagName", pt) != 'CANVAS': continue
                    tap(*pt); g.wait_for_timeout(700)
                    r = g.evaluate("({same:sec===T_,d:depth(T_),uz,big:T_._kut?0:1})")
                    assert r['uz'] <= u + 1, ('zoomed out', w, x, y, u, e, r)
                    if r['same']:
                        n += 1
                        # one tap must not trigger a second action (a label under the finger flew to 400)
                        assert r['uz'] >= min(u, d0) * .6, ('tap acted twice', w, x, y, u, e, r, d0)
        assert n >= 10, n
        # narration must not pull the camera back from the open building
        g.evaluate("sec_(Y.find(o=>o.no===33));0"); g.wait_for_timeout(500); u0 = g.evaluate('uz'); g.evaluate("tpVurgu([33]);0"); g.wait_for_timeout(500)
        assert g.evaluate('uz') <= u0 + 1; g.evaluate("tpVurgu([]);0")
        g.evaluate("avluAc('BC');0"); g.wait_for_timeout(200)
        assert 'About the Second' not in g.evaluate("document.getElementById('panel').textContent")
        assert not g.errs, g.errs
        if touch:
            cdp = g.context.new_cdp_session(g)
            T = lambda t, pts: cdp.send('Input.dispatchTouchEvent', {'type': t, 'touchPoints': [{'x': x, 'y': y, 'id': i} for i, (x, y) in enumerate(pts)]})
            GR = "([x,y])=>{const r=new THREE.Raycaster(),q=new THREE.Vector3();r.setFromCamera({x:x/innerWidth*2-1,y:-y/innerHeight*2+1},cam);r.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0,1,0),0),q);return[q.x,q.z]}"
            g.evaluate(AT, [650, 1500, 0, 1500, .9]); g.wait_for_timeout(1500); a = g.evaluate(GR, [200, 420])
            T('touchStart', [(200, 420)]); [T('touchMove', [(200 + i * 8, 420 + i * 8)]) for i in range(1, 11)]; g.wait_for_timeout(300)
            c = g.evaluate(GR, [280, 500]); T('touchEnd', [])
            assert ((a[0] - c[0]) ** 2 + (a[1] - c[1]) ** 2) ** .5 < 25 * 1500 * .65 / 844, ('ground slips under the finger', a, c)
            g.evaluate(AT, [660, 1450, 0, 1500, .9]); g.wait_for_timeout(600)
            t0 = time.time()  # both taps within 0.2 s, also when the machine renders slowly
            for i in range(2):
                for j, (k, pts) in enumerate((('touchStart', [{'x': 195, 'y': 420, 'id': 0}]), ('touchEnd', []))):
                    cdp.send('Input.dispatchTouchEvent', {'type': k, 'touchPoints': pts, 'timestamp': t0 + i * .15 + j * .04})
            g.wait_for_timeout(1200); assert g.evaluate('uz') < 1000, ('double tap', g.evaluate('uz'))
            g.evaluate("sec_(Y.find(o=>o.no===33));mini=false;panel();0"); g.wait_for_timeout(700)
            g.go_back(); g.wait_for_timeout(500); assert g.evaluate("mini&&!$('panel').hidden")
            g.wait_for_timeout(500); g.go_back(); g.wait_for_timeout(500); assert g.evaluate("$('panel').hidden&&uz>0")
    g = page(844, 390, True)
    r = g.evaluate("(()=>{const r=document.getElementById('hosGo').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()")
    assert 0 < r[1] < 390, r
    g.touchscreen.tap(*r); g.wait_for_timeout(500); assert g.evaluate("$('hos').hidden")
    print('gezinme ok')
    b.close()
