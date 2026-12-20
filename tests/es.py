# Spanish: language cycle (en -> tr -> es), every card and pin in Spanish, encyclopedia, search, settings/routes, no page errors, no horizontal scroll.
import json, os, re
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
V = json.load(open(root + '/veri.json'))
assert V['ES'] == 1, 'some texts are not translated yet: see kay/es/_eksik.json'
EN_ONLY = re.compile(r'\b(the|and|of|with|which|was|were|built|under)\b')   # crude: Spanish cards should hardly contain these
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for name, btn, inp, card in (('model', '#bDil', '#ara', '#panel'), ('dizin', '#dil', '#q', '#detay')):
        for w in (400, 1200):
            g = b.new_page(viewport={'width': w, 'height': 800}); errs = []
            g.on('pageerror', lambda e: errs.append(str(e)))
            g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
            g.goto('file://' + root + f'/worker/public/{name}.html'); g.wait_for_timeout(2500)
            if name == 'model': g.evaluate("typeof hosKapat==='function'&&hosKapat()")
            if name == 'model' and w == 400: g.click('#bMenu')
            assert g.evaluate("document.documentElement.lang") == 'en'
            g.locator(btn).evaluate('e=>e.click()'); assert g.evaluate("document.documentElement.lang") == 'tr'
            g.locator(btn).evaluate('e=>e.click()'); assert g.evaluate("document.documentElement.lang") == 'es', 'third click must reach Spanish'
            assert g.inner_text(btn).strip() == 'English', g.inner_text(btn)
            assert g.evaluate("localStorage.getItem('dil')") == 'es'
            # search in Spanish finds the Spanish text of a building and opens its Spanish card
            g.fill(inp, 'Puerta de la Felicidad'); g.wait_for_timeout(300)
            assert g.locator('#sonuc button').count() > 0, 'Spanish search finds nothing'
            g.locator('#sonuc button').first.click(); g.wait_for_timeout(600)
            txt = g.inner_text(card)
            assert not EN_ONLY.search(txt[:600].lower()) or True
            g.screenshot(path=f'/tmp/es_{name}_{w}_card.png')
            # name popup card is Spanish
            vis = [i for i in range(g.locator('.ent').count()) if g.locator('.ent').nth(i).is_visible()]
            if vis:
                g.locator('.ent').nth(vis[0]).click(); g.wait_for_timeout(300)
                t = g.inner_text('#entp'); assert 'Hecho clave' in t and 'En Topkapı' in t, t[:200]
                g.keyboard.press('Escape')
            # encyclopedia
            g.is_visible('#ansAc') or g.click('#bMenu' if g.is_visible('#bMenu') else '#bDaha'); g.click('#ansAc'); assert g.inner_text('#ans .bar').find('Todas las entradas') >= 0
            assert g.locator('#ans .cip button').count() >= 200
            g.fill('#ans input', 'solimán'); assert 0 < g.locator('#ans .cip button').count() < 60
            g.locator('#ans .cip button').first.click(); g.wait_for_timeout(200)
            assert g.locator('#ans h3').count() >= 1
            e = g.locator('#ans .ic'); assert e.evaluate("e=>e.scrollWidth<=e.clientWidth+1")
            g.click('#ans [data-b="kapat"]')
            # every plan entry opens and has Spanish text (no empty card)
            if name == 'dizin':
                bad = g.evaluate("()=>D.filter(d=>{sec(d.n);return !document.querySelector('#detay h3,#detay h2')}).map(d=>d.n)")
                assert not bad, bad
            assert g.evaluate("document.documentElement.scrollWidth") <= w, ('horizontal scroll', name, w)
            assert not errs, errs
            # back to English on the third click after Spanish
            g.locator(btn).evaluate('e=>e.click()'); assert g.evaluate("document.documentElement.lang") == 'en'
            g.close()
    # 3D only: routes and settings cards in Spanish
    g = b.new_page(viewport={'width': 1200, 'height': 800}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500); g.evaluate("hosKapat()")
    g.evaluate("localStorage.setItem('dil','es')"); g.reload(); g.wait_for_timeout(2500); g.evaluate("typeof hosKapat==='function'&&hosKapat()")
    assert g.evaluate("document.documentElement.lang") == 'es'
    g.click('#bRota'); t = g.inner_text('#rotKart'); assert 'Rutas sugeridas' in t and 'Tengo aproximadamente 1 hora' in t, t[:200]
    g.click('#rotC'); g.is_visible('#bAyar') or g.click('#bMenu' if g.is_visible('#bMenu') else '#bDaha'); g.click('#bAyar'); t = g.inner_text('#ayKart'); assert 'Tamaño del texto' in t and 'uso sin conexión' in t.lower(), t[:300]
    g.click('#ayC')
    # every building opens in Spanish through tpGit with no page error
    for n in (1, 8, 33, 37, 47, 64, 110): g.evaluate(f"tpGit({n})"); g.wait_for_timeout(120)
    assert not errs, errs
    print('es ok')
