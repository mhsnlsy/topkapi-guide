from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
FIND="""(kind=>{const rc=new THREE.Raycaster(),pl=new THREE.Plane(new THREE.Vector3(0,1,0),0);for(let y=innerHeight*.15;y<innerHeight*.75;y+=12)for(let x=innerWidth*.45;x<innerWidth-40;x+=12){if(document.elementFromPoint(x,y)!==ren.domElement)continue;rc.setFromCamera({x:x/innerWidth*2-1,y:-y/innerHeight*2+1},cam);if(rc.intersectObjects(Y.map(o=>o.g),true).length)continue;const q=new THREE.Vector3();if(!rc.ray.intersectPlane(pl,q))continue;const ins=inP([q.x+690,q.z+1200],V.HP);if(ins===kind)return[x,y]}return null})"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for w,h,touch in [(1280,800,False),(390,780,True)]:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch);pg=c.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
        pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html'))
        pg.goto('http://x/');pg.wait_for_timeout(2500)
        # frame the harem
        pg.evaluate("hosKapat();(e=>e&&(e.style.display='none'))(document.getElementById('sesAna'));hed.set(X(300),0,Z(1100));uz=1500;H1=null");pg.wait_for_timeout(3500)
        tap=(pg.touchscreen.tap if touch else pg.mouse.click)
        st=lambda:pg.evaluate("[hg,!!sec,document.getElementById('panel').hidden,document.getElementById('panel').querySelector('h1')?.textContent]")
        ins=pg.evaluate(FIND+"(true)");outs=pg.evaluate(FIND+"(false)");print(w,'points',ins,outs)
        tap(*ins);pg.wait_for_timeout(500);print(' tap inside ->',st());pg.screenshot(path=f'h{w}a.png')
        if touch:
            pg.click('.genis');pg.wait_for_timeout(300);pg.screenshot(path=f'h{w}b.png')
        else:
            pg.evaluate("document.getElementById('panel').scrollTop=900");pg.screenshot(path=f'h{w}b.png')
        tap(*ins);pg.wait_for_timeout(300);print(' tap inside again ->',st())
        if outs: tap(*outs);pg.wait_for_timeout(500);print(' tap outside ->',st())
        # building card has button
        pg.evaluate("sec_(Y.find(o=>o.no===97),false)");pg.wait_for_timeout(200);(pg.click('.genis') if touch else None);pg.click('#hbtn');pg.wait_for_timeout(300);print(' via building button ->',st())
        pg.evaluate("document.getElementById('bDil').click()");pg.wait_for_timeout(300);print(' TR ->',st());pg.evaluate("sec_(null,false)");pg.wait_for_timeout(200);(pg.click('.genis') if touch and pg.locator('.genis').count() else None);print(' overview btn:',pg.inner_text('#hbtn'))
        pg.click('#hbtn');print(' TR intro words', len(pg.inner_text('#panel').split()),errs)
        c.close()
    b.close()
