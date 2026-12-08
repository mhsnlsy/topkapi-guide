from playwright.sync_api import sync_playwright
three = open("node_modules/three/build/three.min.js").read()
html = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + open("model.html").read() + '</body></html>'
CASES = [("TC", "Third Courtyard (Enderun Courtyard)", "Üçüncü Avlu (Enderun Avlusu)", "tc", "Library of Ahmed III", "III. Ahmed Kütüphanesi"),
         ("FC", "The Fourth Courtyard (Tulip Garden and Terraces)", "Dördüncü Avlu (Lale Bahçesi ve Teraslar)", "fc", "Baghdad Pavilion", "Bağdat Köşkü")]
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"])
    page = b.new_page(viewport={"width": 390, "height": 780}, is_mobile=True, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/three.min.js", lambda r: r.fulfill(body=three, content_type="application/javascript"))
    page.route("http://x/", lambda r: r.fulfill(body=html, content_type="text/html; charset=utf-8"))
    page.goto("http://x/"); page.wait_for_timeout(1800); page.evaluate("hosKapat()")
    for k, en, tr, g, enw, trw in CASES:
        # find a ground point in the polygon that no building covers, and click it for real
        pt = page.evaluate("""(g)=>{const poly=V.G[g];const xs=poly.map(p=>p[0]),ys=poly.map(p=>p[1]);
          const cx=(Math.min(...xs)+Math.max(...xs))/2,cy=(Math.min(...ys)+Math.max(...ys))/2;
          hed.set(X(cx),0,Z(cy));uz=1500;az=-.35;el=1.1;H1=null;kam();
          const pl=new THREE.Plane(new THREE.Vector3(0,1,0),0);
          for(let sx=-.8;sx<=.8;sx+=.1)for(let sy=-.8;sy<=.8;sy+=.1){const rc=new THREE.Raycaster();rc.setFromCamera({x:sx,y:sy},cam);
            const h=new THREE.Vector3();if(!rc.ray.intersectPlane(pl,h))continue;
            if(!inP([h.x+690,h.z+1200],poly))continue;
            if(inP([h.x+690,h.z+1200],V.HP))continue;
            if(rc.intersectObjects(Y.map(o=>o.g),true).filter(q=>durum(q.object.userData.o)!==0).length)continue;
            return {x:(sx+1)*innerWidth/2,y:(1-sy)*innerHeight/2}}return null}""", g)
        assert pt, (k, "no clear ground point")
        page.mouse.click(pt["x"], pt["y"]); page.wait_for_timeout(350)
        txt = page.inner_text("#panel")
        assert en in txt, (k, txt)
        page.click(".genis"); page.wait_for_timeout(150)
        txt = page.inner_text("#panel")
        assert enw in txt, (k, "missing", enw)
        assert page.evaluate("document.querySelectorAll('#panel h2').length") >= 13, k
        page.evaluate("document.getElementById('bDil').click()"); page.wait_for_timeout(150)
        txt = page.inner_text("#panel")
        assert tr in txt and trw in txt, (k, txt[:200])
        page.evaluate("document.getElementById('bDil').click()"); page.wait_for_timeout(150)  # Spanish
        page.evaluate("document.getElementById('bDil').click()"); page.wait_for_timeout(150)  # back to English
        assert page.evaluate("document.documentElement.lang") == "en"
        assert page.evaluate("document.documentElement.scrollWidth") == 390
        page.evaluate("kartKapat()")
    assert not errors, errors
    print("courtyards 3/4: OK")
