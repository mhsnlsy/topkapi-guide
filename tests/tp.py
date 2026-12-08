from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
HD='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('dizin.html').read()+'</body></html>'
HM='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for w,h in [(1280,800),(390,780)]:
        for name,H,call in [('dizin',HD,"sec(88,'liste')"),('3d',HM,"sec_(Y.find(o=>o.no===88))")]:
            pg=b.new_page(viewport={'width':w,'height':h});E=[]
            pg.on('pageerror',lambda e:E.append(str(e)))
            pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
            pg.route('http://x/',lambda r:r.fulfill(body=H,content_type='text/html; charset=utf-8'))
            pg.goto('http://x/');pg.wait_for_timeout(2000);pg.evaluate("typeof hosKapat==='function'&&hosKapat()")
            for L in ['en','tr']:
                if L=='tr':pg.locator('#dil' if name=='dizin' else '#bDil').evaluate('e=>e.click()');pg.wait_for_timeout(300)
                for n in [88,79,60,97]:
                    pg.evaluate(call.replace('88',str(n)));pg.wait_for_timeout(300)
                    if name=='3d' and w<900 and pg.locator('.genis').count():pg.click('.genis');pg.wait_for_timeout(250)
                    c=pg.locator('.ent').count()
                    if c:
                        pg.locator('.ent').first.click();pg.wait_for_timeout(200)
                        vis=pg.evaluate("!document.getElementById('entp').hidden");t=pg.inner_text('#entp')[:70].replace('\n',' | ')
                        box=pg.evaluate("(()=>{const r=document.getElementById('entp').getBoundingClientRect();return [r.left>=0,r.right<=innerWidth,r.top>=0,r.bottom<=innerHeight]})()")
                        pg.keyboard.press('Escape');cl=pg.evaluate("document.getElementById('entp').hidden")
                        print(w,name,L,n,'ents',c,vis,box,cl,t)
                    else:print(w,name,L,n,'ents 0')
            pg.evaluate(call);pg.wait_for_timeout(200)
            if name=='3d' and w<900 and pg.locator('.genis').count():pg.click('.genis');pg.wait_for_timeout(250)
            if pg.locator('.ent').count():pg.locator('.ent').first.click();pg.wait_for_timeout(200);pg.screenshot(path=f'p_{name}_{w}.png')
            print(' errs',E,'scrollW',pg.evaluate('document.documentElement.scrollWidth'));pg.close()
    b.close()
