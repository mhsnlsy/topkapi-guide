# Imperial Mint museums card (DM): opens from the k31 building card in EN/TR/ES, jump buttons hit the five museums, no horizontal scroll at 400 px.
import os, json, sys
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
V = json.load(open(root + '/veri.json'))
assert V['ES'] == 1 and V['BA']['31'][0] == 18
WANT = ['Cartography', 'Calligraphy', 'Porcelain', 'Mint', 'Armoury']
n = len(V['DM']['en']['s'])
assert n == len(V['DM']['tr']['s']) == len(V['DM']['es']['s'])
shots = sys.argv[1] if len(sys.argv) > 1 else None
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 400, 'height': 800}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    g.evaluate("hosKapat()")
    ix = g.evaluate('DMG')
    assert g.evaluate("ROTA.filter(a=>a.dm).map(a=>a.dm)") == ix
    s, n_ = g.evaluate("ROTA.filter(a=>a.dm===0&&a.renk).map(a=>[a.x,a.y])"); assert s[0] > n_[0] + 300 and s[1] > n_[1]  # south entrance: on the First Courtyard side
    for i, w in zip(ix, WANT): assert ('Museum' in V['DM']['en']['s'][i][0] or 'Gallery' in V['DM']['en']['s'][i][0]) and w in V['DM']['en']['s'][i][0], (i, w)
    for lang in ('en', 'tr', 'es'):
        for _ in range(3):
            if g.evaluate('L') == lang: break
            g.evaluate("document.querySelector('#bDil').click()"); g.wait_for_timeout(300)
        g.evaluate("sec_(Y.find(o=>+o.k===31))"); g.wait_for_timeout(500)
        assert g.evaluate("!!document.getElementById('dmbtn')"), lang
        if shots: g.evaluate("document.querySelector('#panel .genis').click()"); g.wait_for_timeout(500); g.screenshot(path=f'{shots}/k31_{lang}.png')
        g.evaluate("document.getElementById('dmbtn').click()"); g.wait_for_timeout(500)
        g.evaluate("document.querySelector('#panel .genis').click()"); g.wait_for_timeout(300)
        t = g.evaluate("document.getElementById('panel').textContent")
        for h, _ in V['DM'][lang]['s']: assert h in t, (lang, h)
        if shots: g.screenshot(path=f'{shots}/dm_{lang}.png')
        g.evaluate("document.querySelector('[data-dm=\"%d\"]').click()" % ix[2]); g.wait_for_timeout(500)
        top = g.evaluate("document.getElementById('dm%d').getBoundingClientRect().top" % ix[2])
        assert 0 <= top < 500, (lang, top)
        if shots: g.screenshot(path=f'{shots}/dmj_{lang}.png')
        assert g.evaluate('document.documentElement.scrollWidth') <= 400
        g.evaluate("sec_(null)"); g.wait_for_timeout(200)
        # labels on the model: hidden from afar, shown near; museum labels open their section; south entrance lies south of the north one
        g.evaluate("$('panel').hidden=true;H1=null;Haz=Hel=null;az=0;el=1.3;uz=1250;hed=new THREE.Vector3(X(285),0,Z(2890))"); g.wait_for_timeout(900)
        lab = g.evaluate("[...document.querySelectorAll('#pins .pin')].filter(b=>b.style.display!=='none').map(b=>b.textContent)")
        assert sum(l[1:4] == ' · ' for l in lab) >= 4, (lang, lab)
        if shots: g.screenshot(path=f'{shots}/yakin_{lang}.png')
        g.evaluate("[...document.querySelectorAll('#pins .pin')].find(b=>b.textContent.startsWith('5 · ')).click()"); g.wait_for_timeout(500)
        top = g.evaluate("document.getElementById('dm%d').getBoundingClientRect().top" % ix[4])
        assert 0 <= top < 600, (lang, top)
        if shots: g.wait_for_timeout(1500); g.screenshot(path=f'{shots}/pin5_{lang}.png')
        g.evaluate("sec_(null)"); g.wait_for_timeout(200)
    assert not errs, errs
    print('darphane ok')
    b.close()
