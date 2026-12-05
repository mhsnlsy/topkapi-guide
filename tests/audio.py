import json, os, mimetypes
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
                q = next(k for k in man if k.startswith('B|'))[2:]
            g.fill(inp, q); g.wait_for_timeout(300)
            g.locator('#sonuc button', has=g.locator('small', has_text=pick)).first.click(); g.wait_for_timeout(700)
            box = '#entp' if kind == 'E' else ('#panel' if page == 'model.html' else '#detay')
            n = g.locator(box + ' .ses').count(); found[kind] = n
            more = g.locator('#panel .genis[aria-expanded=false]')
            if kind != 'E' and page == 'model.html' and more.count():
                more.first.click(); g.wait_for_timeout(300)
            if n:
                g.locator(box + ' .ses select').first.select_option('1.5')
                g.locator(box + ' .ses button').first.click(); g.wait_for_timeout(600)
                assert 'Pause' in g.locator(box + ' .ses button').first.inner_text(), (page, kind)
                g.locator(box + ' .ses button').first.click()
            if kind == 'E':
                g.keyboard.press('Escape'); g.wait_for_timeout(200)
        print(page, found, len(req), 'audio requests')
        assert all(found.values()), found
        assert g.evaluate('document.documentElement.scrollWidth') <= 400
        g.screenshot(path=f'/tmp/audio-{page}.png')
        g.click(dil); g.wait_for_timeout(500); assert g.locator('.ses:visible').count() == 0, 'English only'
        assert not errs, errs; g.close()
    print('audio OK')
