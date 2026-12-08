from playwright.sync_api import sync_playwright
three = open("node_modules/three/build/three.min.js").read()
html = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + open("model.html").read() + '</body></html>'
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"])
    page = b.new_page(viewport={"width": 390, "height": 780}, is_mobile=True, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/three.min.js", lambda r: r.fulfill(body=three, content_type="application/javascript"))
    page.route("http://x/", lambda r: r.fulfill(body=html, content_type="text/html; charset=utf-8"))
    page.goto("http://x/"); page.wait_for_timeout(1800); page.evaluate("hosKapat()")
    page.evaluate("kartKapat();sec_(null);$('panel').hidden=false;panel()")
    page.click("#gbtn"); page.wait_for_timeout(300)
    assert "Topkapı Palace: A General Introduction" in page.inner_text("#panel")
    page.click(".genis"); page.wait_for_timeout(150)
    assert page.evaluate("document.querySelectorAll('#panel h2').length") >= 13
    assert "Cannon Gate" in page.inner_text("#panel")
    page.evaluate("document.getElementById('bDil').click()"); page.wait_for_timeout(150)
    assert "Topkapı Sarayı: Genel Tanıtım" in page.inner_text("#panel")
    assert page.evaluate("document.documentElement.scrollWidth") == 390
    page.click("#geri"); page.wait_for_timeout(200)
    assert page.query_selector("#gbtn")
    assert not errors, errors
    print("general: OK")
