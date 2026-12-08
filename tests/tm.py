from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
page_html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for w,h,tag in [(1280,800,'d'),(400,800,'m')]:
        pg=b.new_page(viewport={'width':w,'height':h});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
        pg.route('http://x/',lambda r:r.fulfill(body=page_html,content_type='text/html'))
        pg.goto('http://x/');pg.wait_for_timeout(2500);pg.screenshot(path=tag+'1.png')
        print(errs)
        print(tag,errs,pg.evaluate('[Y.length,document.documentElement.scrollWidth]'))
        if tag=='d':
            bad=pg.evaluate("(()=>{let bad=[];for(const y of [0,15,16,17,18,19]){donemSec(y);for(const o of Y){sec_(o,false);if(/undefined|NaN/.test(document.getElementById('panel').textContent))bad.push([y,o.ad])}}sec_(null,false);donemSec(0);return bad.slice(0,5)})()")
            print('panel',bad,errs)
            (pg.click('#bMenu') if pg.is_visible('#bMenu') and not pg.is_visible('#bUst') else None);pg.click('#bUst');pg.wait_for_timeout(800);pg.screenshot(path='d2.png');pg.click('#bUst')
            (pg.click('#bMenu') if pg.is_visible('#bMenu') and not pg.is_visible('#bUst') else None);pg.click('#bIso');pg.wait_for_timeout(2500);pg.screenshot(path='d5.png');pg.click('#bSag');pg.wait_for_timeout(2500);pg.screenshot(path='d6.png');pg.click('#bIso');pg.wait_for_timeout(1500);print('iso',errs)
            pg.fill('#ara','imperial hall');pg.press('#ara','Enter');pg.wait_for_timeout(9000);pg.screenshot(path='d3.png')
            print(pg.inner_text('#panel')[:140]);pg.evaluate("document.getElementById('bDil').click()");pg.wait_for_timeout(300);print('TR',pg.inner_text('#panel')[:140]);print(pg.inner_text('#top')[:160]);pg.fill('#ara','hünkar sofasi');pg.press('#ara','Enter');pg.wait_for_timeout(500);print(pg.inner_text('#panel')[:100]);[(pg.evaluate("document.getElementById('bDil').click()"),pg.wait_for_timeout(300)) for _ in range(3) if pg.evaluate('L')!='en'];print('EN again',pg.inner_text('#panel')[:80],errs)
            pg.click('text=← Overview');(pg.click('#bMenu') if pg.is_visible('#bMenu') and not pg.is_visible('#bUst') else None);pg.click('#bCini');pg.click('[data-y="17"]');pg.wait_for_timeout(9000);pg.screenshot(path='d4.png');print(errs)
    b.close()
