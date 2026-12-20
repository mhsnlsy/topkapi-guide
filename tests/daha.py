# Desktop "More" menu: secondary buttons live in a dropdown, one-row toolbar at 1280 px
from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
SEC=['#bAyar','#bKonum','#bYardim','#bTam','#bPlan','#bEbook','#ansAc']
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1280,'height':800});E=[]
    pg.on('pageerror',lambda e:E.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html; charset=utf-8'))
    pg.goto('http://x/');pg.wait_for_timeout(2500);pg.evaluate('hosKapat()')
    assert pg.evaluate("document.getElementById('top').getBoundingClientRect().height")<50,'toolbar must be one row'
    assert not any(pg.is_visible(i) for i in SEC),'secondary buttons hidden until More is opened'
    pg.click('#bDaha');assert all(pg.is_visible(i) for i in SEC)
    assert pg.get_attribute('#bDaha','aria-expanded')=='true'
    pg.click('#bPlan') if False else None
    pg.click('#bEbook');pg.wait_for_timeout(300)
    assert not pg.is_visible('#bPlan') and pg.is_visible('#ebPop'),'menu closes after a choice'
    pg.click('#bDaha');pg.keyboard.press('Escape');assert not pg.is_visible('#bPlan'),'Esc closes'
    pg.click('#bDaha');pg.mouse.click(300,500);assert not pg.is_visible('#bPlan'),'outside click closes'
    for lang,label in (('TR','Daha fazla'),('ES','Más'),('EN','More')):
        pg.click('#dilT button:has-text("%s")'%lang);pg.wait_for_timeout(200)
        assert label in pg.inner_text('#bDaha'),(lang,pg.inner_text('#bDaha'))
    pg.set_viewport_size({'width':390,'height':780});pg.wait_for_timeout(300)
    assert not pg.is_visible('#bDaha') and pg.is_visible('#bMenu'),'phones keep the ☰ Menu'
    assert pg.evaluate('document.documentElement.scrollWidth')==390
    assert not E,E
    print('daha ok')
