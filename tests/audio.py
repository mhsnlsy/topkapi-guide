import json, os, mimetypes
import json as _j
_v = _j.load(open('veri.json'))
MODEL_ONLY = {x['aE'] for x in _v.get('EKY', [])} | {_v['KISLA']['aE']}
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pub = root + '/worker/public'
man = json.load(open(pub + '/audio/manifest.json'))
three = open(root + '/node_modules/three/build/three.min.js').read()
assert all(os.path.getsize(f'{pub}/audio/{f}') > 2000 for f in man.values())
def serve(route):
    p = route.request.url.split('https://x/')[1]
    route.fulfill(body=open(f'{pub}/{p}', 'rb').read(), content_type=mimetypes.guess_type(p)[0] + ('; charset=utf-8' if p.endswith('.html') else ''))
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'])
    for page, inp, dil in (('model.html', '#ara', '#bDil'), ('dizin.html', '#q', '#dil')):
        g = b.new_page(viewport={'width': 400, 'height': 800}); errs = []; req = []
        g.on('pageerror', lambda e: errs.append(str(e)))
        g.on('request', lambda r: req.append(r.url) if r.url.endswith('.mp3') else None)
        g.route('https://x/**', serve)
        g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
        g.goto('https://x/' + page); g.wait_for_timeout(2500)
        found = {}
        # one card of each kind: name card, building, introduction
        for kind, q, pick in (('E', 'Spoonmaker', 'Information card'), ('B', 'B', 'Building'), ('I', 'Harem', 'Introduction')):
            if kind == 'B':
                q = next(k for k in man if k.startswith('B|') and k[2:] not in MODEL_ONLY)[2:]  # model-only objects are not in the search
            g.fill(inp, q); g.wait_for_timeout(300)
            g.locator('#sonuc button', has=g.locator('small', has_text=pick)).first.click(); g.wait_for_timeout(700)
            box = '#entp' if kind == 'E' else ('#panel' if page == 'model.html' else '#detay')
            n = g.locator(box + ' .ses').count(); found[kind] = n
            more = g.locator('#panel .genis[aria-expanded=false]')
            if kind == 'B' and page == 'model.html':
                assert g.locator('#panel .ses.bas button').is_visible(), 'listen visible on collapsed card'
            if kind != 'E' and page == 'model.html' and more.count():
                more.first.click(); g.wait_for_timeout(300)
            if n:
                pass
                g.locator(box + ' .ses button').first.click(); g.wait_for_timeout(600)
                assert 'Pause' in g.locator(box + ' .ses button').first.inner_text(), (page, kind)
                if kind != 'E':  # same text is in the open card: player stays small
                    assert g.is_visible('#sesBar.kucuk') and not g.is_visible('#sesBar .mt'), (page, kind, 'duplicate text')
                    g.click('#sesBar .katla'); assert g.is_visible('#sesBar .mt'); g.click('#sesBar .katla'); assert not g.is_visible('#sesBar .mt')
                    if page == 'model.html':
                        g.click('#bBilgi'); g.wait_for_timeout(500); assert g.is_visible('#sesBar .mt'), 'card closed: text back'
                        g.click('#bBilgi'); g.wait_for_timeout(500)
                g.locator(box + ' .ses button').first.click()
            if kind == 'E':
                g.keyboard.press('Escape'); g.wait_for_timeout(200)
        # audio keeps playing while the card is closed; list and player bar work
        g.evaluate("document.querySelector('#sesBar [data-a=x]')?.click()"); g.wait_for_timeout(300)
        g.click('#sesAna'); assert g.locator('#sesListe button[data-f]').count() == len(set(man))
        g.screenshot(path=f'/tmp/list-{page}.png')
        g.locator('#sesListe button[data-f]').first.click(); g.wait_for_timeout(700)
        assert g.is_visible('#sesBar') and g.inner_text('#sesBar .oy') == '❚❚'
        g.select_option('#sesBar select', '1.5')
        first = g.inner_text('#sesBar .ad'); g.click('#sesBar [data-a=so]'); g.wait_for_timeout(500); assert g.inner_text('#sesBar .ad') != first
        if page == 'model.html': g.click('#bBilgi'); g.wait_for_timeout(400); assert not g.is_visible('#panel')
        else: g.evaluate('tpGit(49)'); g.wait_for_timeout(400)
        assert g.inner_text('#sesBar .oy') == '❚❚', 'keeps playing'
        g.screenshot(path=f'/tmp/bar-{page}.png')
        assert g.is_visible('#sesBar .mt'), 'text open by default'; g.click('#sesBar .ad'); assert not g.is_visible('#sesBar .mt'); g.click('#sesBar .ad'); assert len(g.inner_text('#sesBar .mt')) > 40, 'narrated text shown'
        # every section: highlight follows the track and the text matches it
        if page == 'dizin.html':
            g.evaluate("document.querySelector('#sesBar [data-a=x]').click()"); g.click('#sesAna')
            g.locator('#sesListe button', has_text='The Baghdad Pavilion').click(); g.wait_for_timeout(500)
            assert g.evaluate("document.querySelectorAll('.bg.oku').length") == 1
            g.click('#sesBar [data-a=so]'); g.wait_for_timeout(500)
            assert g.evaluate("document.querySelectorAll('.bg.oku').length") == 1 and 'Circumcision' in g.inner_text('#sesBar .ad')
        else:
            g.evaluate("document.querySelector('#sesBar [data-a=x]').click()"); g.click('#sesAna')
            g.locator('#sesListe button', has_text='The Baghdad Pavilion').click()
            g.wait_for_function("document.querySelector('#pins').innerText.includes('Baghdad Pavilion')", timeout=15000)  # the camera flight is slow on CI
        assert g.evaluate('document.documentElement.scrollWidth') <= 400
        g.screenshot(path=f'/tmp/text-{page}.png')
        g.click('#sesBar .oy'); g.wait_for_timeout(200); assert g.inner_text('#sesBar .oy') == '▶'
        g.click('#sesBar [data-a=x]'); assert g.is_visible('#sesAna') and not g.is_visible('#sesBar')
        assert g.evaluate("document.querySelectorAll('.bg.oku').length") == 0
        print(page, found, len(req), 'audio requests')
        assert all(found.values()), found
        assert g.evaluate('document.documentElement.scrollWidth') <= 400
        g.screenshot(path=f'/tmp/audio-{page}.png')
        g.locator(dil).evaluate('e=>e.click()'); g.wait_for_timeout(500); assert g.locator('.ses:visible').count() == 0, 'English only'
        assert not errs, errs; g.close()
    print('audio OK')
