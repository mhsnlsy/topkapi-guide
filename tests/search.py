from playwright.sync_api import sync_playwright
import os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three=open(root+'/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for name,inp,panel in (('model','#ara','#panel'),('dizin','#q','#detay')):
        for w in (400,1200):
            g=b.new_page(viewport={'width':w,'height':800});errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
            g.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
            g.goto('file://'+root+f'/worker/public/{name}.html');g.wait_for_timeout(2500)
            g.fill(inp,'diamond');g.wait_for_timeout(300)
            hits=g.locator('#sonuc button').all_inner_texts()
            assert any("Spoonmaker" in h for h in hits) and any('Dagger' in h for h in hits),hits
            if name=='model' and w==400: g.screenshot(path='/tmp/search.png')
            g.locator('#sonuc button',has_text="Spoonmaker").first.click();g.wait_for_timeout(400)
            assert g.is_visible('#sonuc')==False
            # every kind of result must open without errors
            for q in ('council','harem','97','tile'):
                g.fill(inp,q);g.wait_for_timeout(200);n=g.locator('#sonuc button').count();assert n,q
                for i in sorted({0,n//2,n-1}):
                    g.fill(inp,q);g.wait_for_timeout(100);g.locator('#sonuc button').nth(i).click();g.wait_for_timeout(250);g.evaluate('tpAns.kapat()')
            g.fill(inp,'zzzz');assert g.locator('#sonuc button').count()==0
            g.press(inp,'Escape')
            g.locator('#bDil' if name=='model' else '#dil').evaluate('e=>e.click()');g.wait_for_timeout(300)
            g.fill(inp,'elmas');g.wait_for_timeout(300);assert g.locator('#sonuc button').count()
            assert not errs,errs
            assert g.evaluate('document.documentElement.scrollWidth')<=w
            print(name,w,'search OK',len(hits),'hits');g.close()
