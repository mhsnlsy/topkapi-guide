# Suggested routes, settings (text size, contrast, reduced motion, accessible markers), pre-visit note. Phone and desktop.
from playwright.sync_api import sync_playwright
import json
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
rot=json.load(open('kay/rota.json'))
def page(b,w,h):
    ctx=b.new_context(viewport={'width':w,'height':h},geolocation={'latitude':41.0115,'longitude':28.9833},permissions=['geolocation'])
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.route('http://localhost/**',lambda r:r.fulfill(body=html,content_type='text/html'))
    pg.goto('http://localhost/');pg.wait_for_timeout(2000);return ctx,pg,errs
ok=True
def chk(name,cond,info=''):
    global ok
    if not cond:ok=False
    print(('PASS ' if cond else 'FAIL ')+name,info)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for w,h,name in ((1280,800,'desktop'),(400,800,'phone')):
        ctx,pg,errs=page(b,w,h)
        chk(name+': pre-visit note in the welcome card','official museum information' in pg.inner_text('#hos'))
        pg.evaluate('hosKapat()')
        btn='#bRota'
        if w<=900: pg.click('#bMenu')
        chk(name+': routes button visible',pg.is_visible(btn))
        (pg.click('#bMenu') if w<=900 and not pg.is_visible(btn) else None);pg.click(btn);pg.wait_for_timeout(300)
        chk(name+': routes card lists the routes',len(pg.query_selector_all('#rotKart .rr'))==len(rot['routes']),pg.inner_text('#rotKart')[:80])
        chk(name+': note about checking opening info in the card','check the official museum information' in pg.inner_text('#rotKart'))
        pg.screenshot(path=f'/tmp/rota-{name}-1.png')
        # every stop of every route exists on the model
        miss=pg.evaluate("RT.routes.flatMap(r=>r.stops.filter(s=>!rtObj(s)).map(s=>r.id+':'+s))")
        chk(name+': all route stops exist',miss==[],miss)
        # 1-hour route
        pg.click('#rotKart .rr >> nth=1');pg.wait_for_timeout(900)
        st=pg.evaluate('tpRota.state()');chk(name+': route started at stop 1',st['id']=='h1' and st['i']==0,st)
        chk(name+': bar visible',pg.is_visible('#rotBar') and not pg.is_visible('#rotKart'))
        chk(name+': card of the first stop is the Gate of Salutation','Salutation' in pg.evaluate("document.querySelector('#panel h1')?document.querySelector('#panel h1').textContent:''"),pg.evaluate("document.querySelector('#panel h1')&&document.querySelector('#panel h1').textContent"))
        pg.screenshot(path=f'/tmp/rota-{name}-2.png')
        n=len(rot['routes'][1]['stops'])
        for i in range(n-1):
            pg.click('#rbX');pg.wait_for_timeout(250)
        st=pg.evaluate('tpRota.state()');chk(name+': next walks to the last stop',st['i']==n-1 and len(st['seen'])==n,st)
        chk(name+': last button says Finish','Finish' in pg.inner_text('#rbX'),pg.inner_text('#rbX'))
        pg.click('#rbX');pg.wait_for_timeout(200)
        chk(name+': finishing hides the bar',not pg.is_visible('#rotBar'))
        # back button and Turkish
        (pg.click('#bMenu') if w<=900 and not pg.is_visible(btn) else None);pg.click(btn);pg.click('#rotKart .rr >> nth=2');pg.wait_for_timeout(600);pg.click('#rbX');pg.wait_for_timeout(300);pg.click('#rbP');pg.wait_for_timeout(300)
        chk(name+': back goes to the previous stop',pg.evaluate('tpRota.state().i')==0)
        pg.evaluate("document.getElementById('bDil').click()");pg.wait_for_timeout(400)
        chk(name+': Turkish route bar','durak' in pg.inner_text('#rotBar'),pg.inner_text('#rotBar')[:60])
        pg.evaluate("document.getElementById('bDil').click()");pg.wait_for_timeout(200)
        # route resumes after a reload
        pg.reload();pg.wait_for_timeout(2000)
        chk(name+': a running route comes back after reload',pg.is_visible('#rotBar'))
        pg.click('#rbE');chk(name+': end route',not pg.is_visible('#rotBar'))
        # with location on, the route starts at the nearest stop and the bar shows a distance
        ll=pg.evaluate("tpKon.toLatLon(%d,%d)"%(870,1660)) if False else None
        pg.evaluate("hosKapat()")
        # Harem route near the Golden Way
        pt=pg.evaluate("(()=>{const o=rtObj(110);return[Math.round(o.mer.x+690),Math.round(o.mer.z+1200)]})()")
        ll=pg.evaluate("tpKon.toLatLon(%d,%d)"%tuple(pt));pg.evaluate("tpKon.fix(%f,%f,4)"%tuple(ll));pg.wait_for_timeout(300)
        (pg.click('#bMenu') if w<=900 and not pg.is_visible(btn) else None);pg.click(btn);pg.click('#rotKart .rr >> nth=3');pg.wait_for_timeout(700)
        chk(name+': location-aware start (Harem route starts at the closest stop)',pg.evaluate('tpRota.state().i')==10,pg.evaluate('tpRota.state()'))
        pg.click('#rbE')
        chk(name+': no horizontal scroll',pg.evaluate('document.documentElement.scrollWidth')<=w,pg.evaluate('document.documentElement.scrollWidth'))
        chk(name+': no page errors',not errs,errs[:2])
        ctx.close()
    # --- settings and accessibility
    for w,h,name in ((400,800,'phone'),(1280,800,'desktop')):
        ctx,pg,errs=page(b,w,h);pg.evaluate('hosKapat()')
        sb='#bAyar'
        pg.click('#bMenu' if w<=900 else '#bDaha')
        pg.click(sb);pg.wait_for_timeout(300)
        chk(name+': settings card opens',pg.is_visible('#ayKart'))
        chk(name+': note and offline section','official museum information' in pg.inner_text('#ayKart') and 'offline' in pg.inner_text('#ayKart').lower())
        f0=pg.evaluate("parseFloat(getComputedStyle(document.querySelector('#panel .k')||document.querySelector('#hos li')).fontSize)")
        pg.click('#ayKart [data-k=t2]');pg.wait_for_timeout(300)
        f2=pg.evaluate("parseFloat(getComputedStyle(document.querySelector('#hos li')).fontSize)")
        chk(name+': extra large text grows the text',f2>=19.5,(f0,f2))
        chk(name+': no horizontal scroll at extra large',pg.evaluate('document.documentElement.scrollWidth')<=w)
        pg.screenshot(path=f'/tmp/ay-{name}-t2.png')
        pg.click('#ayKart [data-k=c]');pg.wait_for_timeout(200)
        chk(name+': high contrast sets strong colours',pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--ink').trim()") in('#000','#fff'),pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--ink')"))
        pg.click('#ayKart [data-k=m]');chk(name+': reduced motion flag',pg.evaluate('window.tpRM===true'))
        pg.screenshot(path=f'/tmp/ay-{name}-hc.png')
        pg.reload();pg.wait_for_timeout(1800)
        chk(name+': settings are remembered',pg.evaluate("document.documentElement.classList.contains('t2')&&document.documentElement.classList.contains('hc')"))
        chk(name+': text size on a card does not overflow',pg.evaluate('document.documentElement.scrollWidth')<=w)
        pg.evaluate('hosKapat();tpGit(11)');pg.wait_for_timeout(600)
        chk(name+': building card readable at extra large',pg.evaluate("document.querySelector('#panel h1').getBoundingClientRect().right<=innerWidth"))
        pg.screenshot(path=f'/tmp/ay-{name}-card.png')
        # accessible markers appear only once data exists
        chk(name+': no accessibility markers section without data',not pg.evaluate('tpRota.hasAcc()'))
        pg.evaluate("tpRota.acc[11]='ok';tpRota.acc[78]='steps';tpRota.accOn(true)");pg.wait_for_timeout(300)
        chk(name+': marker on the card','♿' in pg.inner_text('#panel'),pg.inner_text('#panel')[:60])
        chk(name+': no page errors',not errs,errs[:2])
        ctx.close()
    b.close()
print('ALL PASS' if ok else 'FAILURES');raise SystemExit(0 if ok else 1)
