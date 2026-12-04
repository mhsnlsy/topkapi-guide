from playwright.sync_api import sync_playwright
H='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0}</style></head><body>'+open('dizin.html').read()+'</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,hh,tag in [(1280,860,'d'),(400,820,'m')]:
        pg=b.new_page(viewport={'width':w,'height':hh});E=[]
        pg.on('pageerror',lambda e:E.append(str(e)))
        pg.route('http://x/',lambda r:r.fulfill(body=H,content_type='text/html; charset=utf-8'))
        pg.goto('http://x/');pg.wait_for_timeout(300)
        pt=pg.evaluate("""(()=>{const k=document.getElementById('kay');for(let y=40;y<k.clientHeight-40;y+=10)for(let x=20;x<k.clientWidth-20;x+=10){const r=k.getBoundingClientRect(),X=r.left+x,Y=r.top+y,e=document.elementFromPoint(X,Y);if(!e||e.closest('.bg,.m')||e.closest('svg')!==svg)continue;const q=svg.createSVGPoint();q.x=X;q.y=Y;const p=q.matrixTransform(svg.getScreenCTM().inverse());if(inP([p.x,p.y],HGD.HP))return[X,Y]}})()""")
        print(tag,pt)
        if pt is None:
            pg.evaluate("planaGit(97)");pg.wait_for_timeout(600)
            pt=pg.evaluate("""(()=>{const k=document.getElementById('kay');for(let y=40;y<k.clientHeight-40;y+=10)for(let x=20;x<k.clientWidth-20;x+=10){const r=k.getBoundingClientRect(),X=r.left+x,Y=r.top+y,e=document.elementFromPoint(X,Y);if(!e||e.closest('.bg,.m')||e.closest('svg')!==svg)continue;const q=svg.createSVGPoint();q.x=X;q.y=Y;const p=q.matrixTransform(svg.getScreenCTM().inverse());if(inP([p.x,p.y],HGD.HP))return[X,Y]}})()""");print(' after zoom',pt)
        pg.mouse.click(*pt);pg.wait_for_timeout(400)
        print(' secili',pg.evaluate('secili'),pg.inner_text('#detay')[:90].replace('\n',' | '))
        pg.screenshot(path=tag+'h.png')
        if pg.locator('text=← Overview').count():
            pg.click('text=← Overview')
        print(' back',pg.inner_text('#detay')[:40])
        hbtn=pg.locator('[data-h]')
        if hbtn.count() and hbtn.is_visible():
            hbtn.click()
        else:
            pg.evaluate("harem()")
        print(' btn',pg.evaluate('secili'))
        pg.click('#dil');print(' tr',pg.inner_text('#detay')[:80].replace('\n',' | '),E,pg.evaluate('document.documentElement.scrollWidth'))
        pg.evaluate("sec(97,'liste')");print(' bldg btn',pg.locator('[data-h]').count())
    b.close()
