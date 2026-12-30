# First visit: the overview names the courtyards, closer in every building in view gets its name, labels never overlap,
# the places row works on computers and phones, a century chosen by hand explains itself, "Tile panels" shows tiles wherever you are.
import os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
VIS = "[...document.querySelectorAll('#pins .pin')].filter(e=>e.style.display!=='none').map(e=>{const r=e.getBoundingClientRect();return[e.textContent,r.left,r.top,r.right,r.bottom]})"
JUMP = "(()=>{if(H1){hed.copy(H1.v);uz=H1.u;H1=null}kirli=true})()"
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for w, h in ((390, 844), (1366, 768)):
        g = b.new_page(viewport={'width': w, 'height': h}); errs = []
        g.on('pageerror', lambda e: errs.append(str(e)))
        g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
        g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
        g.click('#hosGo'); g.evaluate('window.tpRM=1'); g.wait_for_timeout(1500)
        t = [x[0] for x in g.evaluate(VIS)]
        assert {'2nd Courtyard', '3rd Courtyard', 'Harem'} <= set(t), (w, t)
        for k, want in (('H', 'Imperial Hall'), ('TC', 'Library of Ahmed III'), ('FC', 'Revan Pavilion'), ('AV', None), ('BC', None)):
            if w < 900: g.click('#gezT')
            g.click(f'#gez [data-g={k}]'); g.wait_for_timeout(200); g.evaluate(JUMP); g.wait_for_timeout(900)
            assert g.get_attribute(f'#gez [data-g={k}]', 'aria-pressed') == 'true'
            v = g.evaluate(VIS); t = [x[0] for x in v]
            assert not want or want in t, (w, k, t)
            if k in 'HTCFC' and k != 'BC': assert len(t) >= (4 if w < 900 else 9), (w, k, t)
            for i, a in enumerate(v):
                for c in v[i + 1:]:
                    assert min(a[3], c[3]) - max(a[1], c[1]) < 3 or min(a[4], c[4]) - max(a[2], c[2]) < 3, ('labels overlap', w, k, a, c)
        if w < 900: g.click('#tzT')
        g.click('#time button[data-y="16"]'); g.wait_for_timeout(500)
        assert '16th' in g.inner_text('#panel h1') and g.is_visible('#panel .donem'), g.inner_text('#panel')
        g.click('#time button[data-y="0"]'); g.evaluate("kartKapat();hed.set(X(700),0,Z(3000));uz=700;kam();document.getElementById('bCini').click()"); g.wait_for_timeout(300)
        g.evaluate(JUMP); assert g.evaluate("hed.z+1200") < 1500, 'tiles in view'
        g.evaluate("document.getElementById('bCini').click();L='tr';dil()"); assert g.evaluate("kisa(isim(Y.find(o=>o.no===46)))") == 'III. Ahmed Kütüphanesi'
        g.evaluate("document.getElementById('bRota').click()"); g.wait_for_timeout(300)
        r = g.evaluate("(()=>{const r=document.getElementById('rotC').getBoundingClientRect(),k=document.getElementById('rotKart').getBoundingClientRect();return[r.top,r.bottom,k.bottom,document.elementFromPoint(r.x+r.width/2,r.y+r.height/2).id]})()")
        assert r[1] <= r[2] and r[3] == 'rotC', ('close button in sight', r)
        assert not errs, errs
        print('ilkgezi ok', w); g.close()
    # small laptop with an open card: every place button is inside the window (the last one was cut off)
    for w, h in ((1024, 700), (910, 700), (1200, 760)):
        g = b.new_page(viewport={'width': w, 'height': h})
        g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
        g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2000); g.evaluate("hosKapat();window.tpRM=1;avluAc('GN')")
        for lang in ('en', 'tr', 'es'):
            g.evaluate("l=>{while(L!==l)document.getElementById('bDil').click()}", lang)
            r = g.evaluate("(()=>{const q=[...document.querySelectorAll('#gez button')].filter(b=>b.offsetWidth).map(b=>b.getBoundingClientRect());return[Math.min(...q.map(a=>a.left)),Math.max(...q.map(a=>a.right)),document.getElementById('panel').getBoundingClientRect().right,document.getElementById('gez').scrollWidth-document.getElementById('gez').clientWidth]})()")
            if w > 1000: assert r[0] >= r[2] and r[1] <= w and r[3] <= 0, ('places row cut off', w, lang, r)
        if w == 1024:
            # rebuilt labels are in place at once, not stacked in the corner for a frame
            n = g.evaluate("(()=>{H1=null;uz=1100;hed.set(X(400),0,Z(1100));kam();no=true;pinKur();const s=new Set(pins.filter(([e])=>e.style.display!=='none').map(([e])=>e.style.transform));no=false;pinKur();return s.size})()")
            assert n > 5, ('labels stacked', n)
            # haze: nothing bluer than the haze itself on a horizon without water
            q = g.evaluate("(()=>{kartKapat();H1=null;az=0;el=.3;Haz=Hel=null;uz=330;hed.set(X(420),0,Z(900));kam();ren.render(sc,cam);const gl=ren.getContext(),W=gl.drawingBufferWidth,H=gl.drawingBufferHeight,h=Math.floor(H*.25),d=new Uint8Array(W*h*4);gl.readPixels(0,H-h,W,h,gl.RGBA,gl.UNSIGNED_BYTE,d);let n=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>250&&d[i+2]-d[i]>44)n++;return n/(W*h)})()")
            assert q < .001, ('blue patches on the horizon', q)
        g.close()
    print('ilkgezi small windows, labels, horizon ok')
    b.close()
