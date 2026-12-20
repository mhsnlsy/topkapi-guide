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
    page.goto("http://x/"); page.wait_for_timeout(1800)
    r = page.evaluate("""()=>{const c=el_;const ev=(t,id,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:id,pointerType:'touch',clientX:x,clientY:y,bubbles:true,buttons:1}));
      c.setPointerCapture=()=>{};
      const out={};
      // one finger drags the map (pan)
      let h0=hed.clone();
      ev('pointerdown',1,150,400);
      for(let i=1;i<=10;i++)ev('pointermove',1,150+i*8,400+i*4);
      ev('pointerup',1,230,440);
      out.moved=hed.distanceTo(h0);
      // two fingers moving together must not rotate or zoom (they tilt/rotate/pinch only)
      const u0=uz,a0=az;
      ev('pointerdown',1,150,400);ev('pointerdown',2,250,400);
      for(let i=1;i<=10;i++){ev('pointermove',1,150+i*2,400);ev('pointermove',2,250+i*2,400)}
      ev('pointerup',1,170,400);ev('pointerup',2,270,400);
      out.zoom=Math.abs(uz-u0);out.azd=Math.abs(az-a0);
      return out}""")
    print(r)
    assert r["moved"] > 20 and r["azd"] == 0 and r["zoom"] < 5, r
    assert not errors, errors
    print("touch pan and two-finger drag: OK")
