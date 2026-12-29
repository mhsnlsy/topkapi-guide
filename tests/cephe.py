# Façades: textured walls, real windows that stay inside their wall, tiled copings, and the scene stays light enough for phones.
import os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 900, 'height': 600}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    r = g.evaluate("""(()=>{let pen=0,yok=[],disi=[];Y.forEach(o=>{let n=0;const k=new THREE.Box3();o.g.updateMatrixWorld(true);o.g.traverse(c=>{if(c.isMesh&&c.material===o.m.pen){n+=c.geometry.attributes.position.count}else if(c.isMesh&&c.material===o.m.duvar)k.expandByObject(c)});pen+=n;
      if(o.no&&!n&&![1,8,12,48,51,60,61,78,114].includes(o.no))yok.push(o.no);
      if(n&&!k.isEmpty()&&o.no)o.g.traverse(c=>{if(c.isMesh&&c.material===o.m.pen){const q=new THREE.Box3().setFromObject(c);if(q.max.y>k.max.y+.5||q.min.x<k.min.x-3||q.max.x>k.max.x+3||q.min.z<k.min.z-3||q.max.z>k.max.z+3)disi.push(o.no)}})});
      return{pen:pen/18,yok,disi,tur:new Set(Y.map(o=>o.m.duvar.map.uuid)).size}})()""")
    assert r['pen'] > 900 and r['tur'] == 4 and not r['disi'], r
    assert len(r['yok']) < 12, r['yok']
    g.evaluate("kartKapat();H1=null;uz=1500;hed.set(X(760),0,Z(1700));kam();kirli=true"); g.wait_for_timeout(1500)
    assert g.evaluate("ren.info.render.triangles") < 850000, g.evaluate("ren.info.render.triangles")
    # centuries: a building that did not stand yet has no solid windows
    g.evaluate("donemSec(15)"); assert g.evaluate("Y.filter(o=>durum(o)===0).every(o=>o.m.pen.opacity<.2)")
    assert not errs, errs
    print('cephe ok', r); b.close()
