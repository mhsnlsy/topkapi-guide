from playwright.sync_api import sync_playwright

three = open("node_modules/three/build/three.min.js").read()
html = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + open("model.html").read() + '</body></html>'

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"])
    page = browser.new_page(viewport={"width": 390, "height": 780}, is_mobile=True, has_touch=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("**/three.min.js", lambda route: route.fulfill(body=three, content_type="application/javascript"))
    page.route("http://x/", lambda route: route.fulfill(body=html, content_type="text/html; charset=utf-8"))
    page.goto("http://x/")
    page.wait_for_timeout(1800)
    page.evaluate("hosKapat()")  # the welcome card covers the lower half of a phone screen

    # Aim at a clear point inside the Second Courtyard and trigger the real canvas pointer handler.
    point = page.evaluate("""(() => {
      const target = new THREE.Vector3(X(785), 0, Z(1740));
      hed.copy(target); uz = 1750; az = -.35; el = .82; H1 = null; kam();
      const projected = target.clone().project(cam);
      const rc = new THREE.Raycaster();
      rc.setFromCamera({x:projected.x,y:projected.y},cam);
      const plane = new THREE.Plane(new THREE.Vector3(0,1,0),0);
      const hit = new THREE.Vector3();
      const ok = rc.ray.intersectPlane(plane,hit);
      const buildings = rc.intersectObjects(Y.map(o=>o.g),true).filter(h=>durum(h.object.userData.o)!==0);
      return {x:(projected.x+1)*innerWidth/2,y:(1-projected.y)*innerHeight/2,
        inside:ok&&inP([hit.x+690,hit.z+1200],V.G.av),
        clear:ok&&buildings.length===0,
        mapPoint:[Math.round(hit.x+690),Math.round(hit.z+1200)]};
    })()""")
    assert point["inside"], point
    assert point["clear"], point
    page.mouse.click(point["x"], point["y"])
    page.wait_for_timeout(350)
    assert "The Second Courtyard (Divan Meydanı)" in page.inner_text("#panel"), page.inner_text("#panel")
    assert "The Second Courtyard (Divan Meydanı)" in page.inner_text("#panel"), page.inner_text("#panel")
    assert "The palace's public working court" in page.inner_text("#panel"), page.inner_text("#panel")
    assert not errors, errors

    page.evaluate("document.querySelector('#bDil').click()")
    page.wait_for_timeout(150)
    assert "İkinci Avlu (Divan Meydanı)" in page.inner_text("#panel"), page.inner_text("#panel")
    page.click(".genis"); page.wait_for_timeout(150)
    assert "Kubbealtı" in page.inner_text("#panel")
    assert "saray mutfak" in page.inner_text("#panel").lower()
    assert not errors, errors
    assert page.evaluate("document.documentElement.scrollWidth") == 390

    # The existing Harem introduction must remain available.
    page.evaluate("haremAc()")
    assert "Harem (Harem-i Hümâyûn)" in page.inner_text("#panel")
    print("Second Courtyard intro: OK", point)
    browser.close()
