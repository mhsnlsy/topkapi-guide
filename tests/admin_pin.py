import subprocess, re
from playwright.sync_api import sync_playwright
sec = open(".admin_secret").read().strip()
node = subprocess.run(["node", "worker/test.mjs", sec], capture_output=True, text=True).stdout
want = re.search(r"pin (\d{4})", node).group(1)
three = open("node_modules/three/build/three.min.js").read()
html = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + open("model.admin.html").read() + '</body></html>'
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"])
    page = b.new_page(viewport={"width": 390, "height": 780}, is_mobile=True, has_touch=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.route("**/three.min.js", lambda r: r.fulfill(body=three, content_type="application/javascript"))
    page.route("https://x/", lambda r: r.fulfill(body=html, content_type="text/html; charset=utf-8"))
    page.goto("https://x/"); page.wait_for_timeout(1800)
    page.click("#bPin"); page.wait_for_timeout(300)
    txt = page.inner_text("body")
    assert want in txt, (want, txt[-300:])
    assert "Sonraki PIN" in txt
    assert not errors, errors
    print("admin PIN matches worker:", want)
