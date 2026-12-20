# Wheel zoom keeps the surface point under the cursor in place: ground, a roof, and with a building selected; perspective and isometric
from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
# world point under a screen position (building surface first, else ground), then its screen position after zooming
HIT="""(pt)=>{const rc=new THREE.Raycaster();rc.setFromCamera({x:pt[0]/innerWidth*2-1,y:-pt[1]/innerHeight*2+1},cam);
 const h=rc.intersectObjects(Y.map(o=>o.g),true)[0];if(h){window._P=h.point.clone();return [h.point.x,h.point.y,h.point.z,1]}
 const p=new THREE.Vector3();rc.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0,1,0),-hed.y),p);window._P=p;return [p.x,p.y,p.z,0]}"""
SCR="""()=>{const q=window._P.clone().project(cam);return [(q.x+1)/2*innerWidth,(1-q.y)/2*innerHeight]}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    cases=[(1280,800,False,False,(0.72,0.62)),(1280,800,True,False,(0.72,0.62)),(1280,800,False,True,(0.7,0.55)),(400,800,False,False,(0.6,0.6)),(1280,800,False,False,'roof'),(1280,800,True,False,'roof')]
    for w,h,iso,selected,fr in cases:
        pg=b.new_page(viewport={'width':w,'height':h});E=[]
        pg.on('pageerror',lambda e:E.append(str(e)))
        pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
        pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html; charset=utf-8'))
        pg.goto('http://x/');pg.wait_for_timeout(2500);pg.evaluate('window.tpRM=1;hosKapat()');pg.wait_for_timeout(1000)
        if iso: pg.evaluate("document.getElementById('bIso').click()");pg.wait_for_function('Haz===null&&Hel===null',timeout=60000)
        if selected: pg.evaluate('tpGit(47)');pg.wait_for_timeout(2500)
        pg.evaluate('H1=null;uz=2200');pg.wait_for_timeout(500)
        pt=pg.evaluate("()=>{const o=Y.find(o=>o.no===47);const q=new THREE.Vector3(o.mer.x,o.top,o.mer.z).project(cam);return [(q.x+1)/2*innerWidth,(1-q.y)/2*innerHeight]}") if fr=='roof' else [w*fr[0],h*fr[1]]
        hit=pg.evaluate(HIT,pt);scr0=pg.evaluate(SCR);u0=pg.evaluate('uz')
        pg.mouse.move(*pt)
        for _ in range(8): pg.mouse.wheel(0,-120);pg.wait_for_timeout(60)
        pg.wait_for_timeout(400);u1=pg.evaluate('uz');scr1=pg.evaluate(SCR)
        d=((scr0[0]-scr1[0])**2+(scr0[1]-scr1[1])**2)**.5
        print(w,'iso' if iso else 'persp','selected' if selected else '','roofcase' if fr=='roof' else '','surface' if hit[3] else 'ground','uz',round(u0),'->',round(u1),'screen drift px',round(d,1))
        assert u1<u0-100 and d<4 and (fr!='roof' or hit[3]),(scr0,scr1,hit)
        assert not E,E
        pg.close()
    print('zoom point ok')
