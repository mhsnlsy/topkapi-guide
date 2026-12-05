import subprocess, json
from playwright.sync_api import sync_playwright
sec = open(".admin_secret").read().strip()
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
    page.click("#bMenu"); page.click("#bLink"); page.click("#lG"); page.wait_for_timeout(200)
    assert "https://" in page.inner_text("#lO"), "must require site address"
    page.fill("#lU", "https://guide.example.workers.dev/"); page.fill("#lL", "Ahmet K")
    page.click("#lG"); page.wait_for_timeout(300)
    link = page.inner_text("#lO > div").strip()
    assert link.startswith("https://guide.example.workers.dev/?k="), link
    t1 = link.split("?k=")[1]
    page.wait_for_timeout(1100); page.click("#lG"); page.wait_for_timeout(300)
    t2 = page.inner_text("#lO > div").strip().split("?k=")[1]
    assert t1 != t2, "renew must give a fresh link"
    assert not errors, errors
    open("/tmp/tokens.json", "w").write(json.dumps([t1, t2]))
js = """import {checkToken} from './worker/src/link.js';import fs from 'fs';
const [a,b]=JSON.parse(fs.readFileSync('/tmp/tokens.json'));const x=await checkToken(process.argv[2],a),y=await checkToken(process.argv[2],b);
if(!x||x.label!=='ahmet-k'||!y||y.exp<=x.exp)throw 'bad';console.log('admin links verify in worker:',x.label,new Date(y.exp*1000).toISOString())"""
open("/tmp/v.mjs", "w").write(js.replace("./worker", "/home/claude/topkapi-guide/worker"))
print(subprocess.run(["node", "/tmp/v.mjs", sec], capture_output=True, text=True, cwd="/home/claude/topkapi-guide"))
