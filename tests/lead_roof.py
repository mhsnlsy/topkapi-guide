from playwright.sync_api import sync_playwright

three = open("node_modules/three/build/three.min.js").read()
html = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + open("model.html").read() + '</body></html>'

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"])
    page = browser.new_page(viewport={"width": 390, "height": 780})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("**/three.min.js", lambda route: route.fulfill(body=three, content_type="application/javascript"))
    page.route("http://x/", lambda route: route.fulfill(body=html, content_type="text/html; charset=utf-8"))
    page.goto("http://x/")
    page.wait_for_timeout(1800)

    state = page.evaluate("""(() => {
      const o = Y.find(x => x.ad === "Aşçılar Hamamı hizasındaki yeni hizmet yapısı");
      if (!o) return {found:false};
      return {
        found:true,
        polygon:o.d.r[0],
        leadMaterial:o.g.children.some(x => x.isMesh && x.material === o.m.kursun),
        leadTexture:o.m.kursun.map === TX.lead,
        coordinates:[o.cx,o.cy],
        width:o.x2-o.x1,
        length:o.y2-o.y1
      };
    })()""")
    assert state.get("found"), "New service building is missing from the 3D model"
    assert state.get("leadMaterial"), "Hipped roof is not using the lead material"
    assert state.get("leadTexture"), "Roof is not using the lead texture"
    assert state.get("coordinates") == [1341, 1819], state
    assert state.get("width") == 54 and state.get("length") == 162, state
    assert state.get("polygon") == [[1314,1738],[1368,1738],[1368,1900],[1314,1900]], state
    assert state.get("length") > state.get("width"), "Building must run parallel to the chimney row"

    page.evaluate("""(() => {
      const o = Y.find(x => x.ad === "Aşçılar Hamamı hizasındaki yeni hizmet yapısı");
      sec_(o, false);
    })()""")
    if page.locator(".genis").count():
        page.locator(".genis").click()
    assert "lead-clad" in page.inner_text("#panel").lower(), page.inner_text("#panel")
    page.click("#bDil")
    page.wait_for_timeout(150)
    if page.locator(".genis").count():
        page.locator(".genis").click()
    assert "kurşun kaplamalıdır" in page.inner_text("#panel").lower(), page.inner_text("#panel")
    assert not errors, errors
    assert page.evaluate("document.documentElement.scrollWidth") == 390
    print("lead roof: OK", state)
    browser.close()
