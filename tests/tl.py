from playwright.sync_api import sync_playwright
import re
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':390,'height':780},has_touch=True,is_mobile=True);pg=c.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html'))
    pg.goto('http://x/');pg.wait_for_timeout(2500);pg.evaluate('hosKapat()')
    out=pg.evaluate("""(()=>{const bad=[];const chk=(w,t)=>{const s=t.replace(/\\([^)]*\\)/g,'').replace(/Topkapı|Hünkâr|İftar|Gülhane|Bâb|Çinili|Mecidiye|Iznik|İznik/g,'');if(/[çğıöşüÇĞİÖŞÜâîû]/.test(s))bad.push([w,s.match(/\\S*[çğıöşüÇĞİÖŞÜâîû]\\S*/g).slice(0,3)])};
for(const y of [0,15,16,17,18,19]){donemSec(y);sec_(null,false);chk('gen'+y,document.getElementById('panel').textContent);for(const o of Y){sec_(o,false);chk(y+' '+o.no+' '+o.ad,document.getElementById('panel').textContent)}}
for(const n of ['top','time','bib']){chk(n,document.getElementById(n).textContent)}return bad.slice(0,15)})()""")
    print(out,errs)
    pg.evaluate("donemSec(0);sec_(Y.find(o=>o.dis&&o.k===30),true)");pg.wait_for_timeout(4000);pg.screenshot(path='l1.png')
    pg.click('.genis');pg.wait_for_timeout(300);pg.screenshot(path='l2.png')
    b.close()
