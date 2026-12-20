# Wheel / pinch zoom keeps the ground point under the cursor in place
from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
JS="""(pt)=>{const rc=new THREE.Raycaster(),pl=new THREE.Plane(new THREE.Vector3(0,1,0),-hed.y),p=new THREE.Vector3();
 rc.setFromCamera({x:pt[0]/innerWidth*2-1,y:-pt[1]/innerHeight*2+1},cam);rc.ray.intersectPlane(pl,p);return [p.x,p.z]}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for w,h in((1280,800),(400,800)):
        pg=b.new_page(viewport={'width':w,'height':h});E=[]
        pg.on('pageerror',lambda e:E.append(str(e)))
        pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
        pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html; charset=utf-8'))
        pg.goto('http://x/');pg.wait_for_timeout(2500);pg.evaluate('window.tpRM=1;hosKapat()');pg.wait_for_timeout(1500)
        pg.evaluate('H1=null;uz=2000');pg.wait_for_timeout(400)
        pt=[w*0.72,h*0.62]
        before=pg.evaluate(JS,pt);u0=pg.evaluate('uz');h0=pg.evaluate('[hed.x,hed.z]')
        pg.mouse.move(*pt)
        for _ in range(8): pg.mouse.wheel(0,-120);pg.wait_for_timeout(60)
        pg.wait_for_timeout(300)
        after=pg.evaluate(JS,pt);u1=pg.evaluate('uz');h1=pg.evaluate('[hed.x,hed.z]')
        d=((before[0]-after[0])**2+(before[1]-after[1])**2)**.5
        print(w,'uz',round(u0),'->',round(u1),'target moved',[round(h1[0]-h0[0]),round(h1[1]-h0[1])],'point drift',round(d,2))
        assert u1<u0-100 and d<3 and abs(h1[0]-h0[0])+abs(h1[1]-h0[1])>20,(before,after)
        assert not E,E
        pg.close()
    print('zoom point ok')
