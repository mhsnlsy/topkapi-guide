import sys
from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
# usage: shot.py out.png "js to run" [w h]
out=sys.argv[1];js=sys.argv[2] if len(sys.argv)>2 else '';w=int(sys.argv[3]) if len(sys.argv)>3 else 1280;h=int(sys.argv[4]) if len(sys.argv)>4 else 800
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1);E=[]
    pg.on('pageerror',lambda e:E.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html; charset=utf-8'))
    pg.goto('http://x/');pg.wait_for_timeout(2500)
    if js:pg.evaluate(js);pg.wait_for_timeout(1500)
    pg.screenshot(path=out);print('errs',E)
    b.close()
