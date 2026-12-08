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
    for lang in ("en", "tr"):
        page.evaluate("avluAc('TC')"); page.wait_for_timeout(200)
        page.click(".genis"); page.wait_for_timeout(150)
        assert page.evaluate("document.querySelectorAll('#panel .ent').length") >= 2
        for k, need in (("kasikci", "86"), ("hancer", "1964")):
            page.evaluate(f"document.querySelector('#panel .ent[data-e={k}]').scrollIntoView()")
            page.click(f"#panel .ent[data-e={k}]"); page.wait_for_timeout(150)
            t = page.inner_text("#entp"); assert need in t, (lang, k, t)
            page.click("#entp .x")
        txt = page.inner_text("#panel")
        assert ("Harem" in txt) and ("Aviary Gate" in txt or "Kuşhane" in txt)
        page.evaluate("document.getElementById('bDil').click()"); page.wait_for_timeout(200)
    assert not errors, errors
    print("treasury popups: OK")
