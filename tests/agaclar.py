# Second Courtyard trees: traced cypresses and crowns for Today, the schematic ones for the centuries; none inside a building.
import os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(viewport={'width': 390, 'height': 844}); errs = []
    g.on('pageerror', lambda e: errs.append(str(e)))
    g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
    g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500)
    r = g.evaluate("""(()=>{const out=[];let n=0;AG2.bugun.children.forEach(im=>{if(!im.isInstancedMesh)return;const m=new THREE.Matrix4(),v=new THREE.Vector3();
      for(let i=0;i<im.count;i++){im.getMatrixAt(i,m);v.setFromMatrixPosition(m);const p=[v.x+690,v.z+1200];n++;
        V.D.forEach(d=>(d.r||[]).forEach(q=>{let c=false;for(let i=0,j=q.length-1;i<q.length;j=i++)if((q[i][1]>p[1])!==(q[j][1]>p[1])&&p[0]<(q[j][0]-q[i][0])*(p[1]-q[i][1])/(q[j][1]-q[i][1])+q[i][0])c=!c;if(c)out.push([d.n,p.map(Math.round)])}))}});
      return{n,out,s:AG2.sayi}})()""")
    assert not r['out'], r['out']
    assert r['s'][2] >= 40, r
    # the old plane tree in front of the kitchens stands free
    near = g.evaluate("""(()=>{let n=0;const m=new THREE.Matrix4(),v=new THREE.Vector3();AG2.bugun.children.forEach(im=>{for(let i=0;i<im.count;i++){im.getMatrixAt(i,m);v.setFromMatrixPosition(m);if(Math.hypot(v.x+690-1072,v.z+1200-1420)<130)n++}});return n})()""")
    assert near == 0, near
    # phones: the detailed trees stay within a triangle budget
    tri = g.evaluate("AG2.bugun.children.reduce((a,im)=>a+im.count*(im.geometry.index?im.geometry.index.count:im.geometry.attributes.position.count)/3,0)")
    assert tri < 140000, tri
    vis = "[AG2.bugun.visible,AG2.eski.visible]"
    assert g.evaluate(vis) == [True, False]
    g.evaluate("donemSec(16)"); assert g.evaluate(vis) == [False, True]
    g.evaluate("donemSec(0)"); assert g.evaluate(vis) == [True, False]
    assert not errs, errs
    print('agaclar ok', r['s'], round(tri), g.evaluate('[ren.info.render.triangles,ren.info.render.calls]')); b.close()
