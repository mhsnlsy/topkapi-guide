from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for w,h,touch in [(1280,800,False),(800,930,False),(390,740,True),(740,390,True)]:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch);pg=c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
        pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html'))
        pg.goto('http://x/');pg.wait_for_timeout(2000);pg.evaluate('hosKapat()')
        st=lambda:pg.evaluate("(()=>{const p=document.getElementById('panel'),r=p.getBoundingClientRect();return [p.hidden,!!sec,p.hidden?0:Math.round(r.height),p.hidden?0:Math.round(r.top),document.documentElement.scrollWidth]})()")
        sel=lambda:pg.evaluate("sec_(Y.find(o=>o.no===47),true)")
        print(w,h,'start',st())
        sel();pg.wait_for_timeout(5000);print('sel',st());pg.screenshot(path=f'k{w}a.png')
        if w<=900:
            pg.click('.genis');print('open',st());pg.screenshot(path=f'k{w}b.png');pg.click('.genis');print('mini',st())
        pg.click('.kapat');print('x',st())
        sel();pg.wait_for_timeout(9000)
        # find an empty point on the canvas
        pt=pg.evaluate("""(()=>{const rc=new THREE.Raycaster();for(let y=innerHeight*.2;y<innerHeight*.7;y+=15)for(let x=innerWidth-5;x>0;x-=15){if(document.elementFromPoint(x,y)!==ren.domElement)continue;rc.setFromCamera({x:x/innerWidth*2-1,y:-y/innerHeight*2+1},cam);if(!rc.intersectObjects(Y.map(o=>o.g),true).length)return[x,y]}})()""")
        (pg.touchscreen.tap if touch else pg.mouse.click)(*pt);pg.wait_for_timeout(300);print('empty',pt,st())
        pg.is_visible('#bBilgi') or pg.click('#bMenu');pg.click('#bBilgi');print('reopen',st(),errs)
        c.close()
    b.close()
