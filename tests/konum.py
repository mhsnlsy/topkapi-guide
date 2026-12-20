# Live location: marker placement, outside-palace case, region, nearby list, suggestion toast, follow, calibration, denied permission, mobile layout.
from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
def page(b,w,h,url='http://localhost/',geo=None,perm=True):
    ctx=b.new_context(viewport={'width':w,'height':h},geolocation=geo,permissions=['geolocation'] if perm else [])
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.route('http://localhost/**',lambda r:r.fulfill(body=html,content_type='text/html'))
    pg.goto(url);pg.wait_for_timeout(2200);return ctx,pg,errs
ok=True
def chk(name,cond,info=''):
    global ok
    if not cond:ok=False
    print(('PASS ' if cond else 'FAIL ')+name,info)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    # --- desktop, real geolocation API
    ctx,pg,errs=page(b,1280,800)
    ll=pg.evaluate("tpKon.toLatLon(544,274)")  # Baghdad Pavilion on the plan
    ctx.set_geolocation({'latitude':ll[0],'longitude':ll[1],'accuracy':8})
    pg.evaluate('hosKapat()')
    pg.click('#bDaha');pg.click('#bKonum');pg.wait_for_timeout(1500)
    s=pg.evaluate('tpKon.state()')
    chk('geolocation fix lands on plan point',s['on'] and s['pos'] and abs(s['pos'][0]-544)<6 and abs(s['pos'][1]-274)<6,s['pos'])
    chk('marker visible',s['vis'] and pg.evaluate("getComputedStyle(document.getElementById('ben')).display")=='block')
    chk('default calibration reports its error',s['rms']>0,'rms %.1f m, %.2f px/m'%(s['rms'],s['ppm']))
    chk('region at 4th court',s['reg']=='FC',s['reg'])
    pg.screenshot(path='/tmp/k1.png')
    # moves to Harem entrance
    ll2=pg.evaluate("tpKon.toLatLon(505,1581)");ctx.set_geolocation({'latitude':ll2[0],'longitude':ll2[1],'accuracy':6});pg.wait_for_timeout(2500)
    s=pg.evaluate('tpKon.state()');print(' pos after move',s['pos'],s['reg'])
    chk('smoothed position moved toward new fix',s['pos'][1]>274)
    # outside the palace
    ctx.set_geolocation({'latitude':41.0370,'longitude':28.9850,'accuracy':10});pg.wait_for_timeout(2500)
    s=pg.evaluate('tpKon.state()');tx=pg.inner_text('#konTx')
    chk('outside palace hides marker and says how far',s['dis'] and not s['vis'] and 'from the palace' in tx,tx)
    pg.evaluate("document.getElementById('bDil').click()");pg.wait_for_timeout(300);tx=pg.inner_text('#konTx');chk('Turkish status',('uzakta' in tx),tx);pg.evaluate("document.getElementById('bDil').click()")
    # precise calibration -> nearby list, toast, follow
    pg.evaluate("""(()=>{const pts=[[448,2975],[505,1581],[544,274],[727,2278],[1237,152]].map((q,i)=>{const l=tpKon.toLatLon(q[0],q[1]);return{n:'t'+i,x:q[0],y:q[1],lat:l[0],lon:l[1],acc:3,w:1}});tpKon.calibrate(pts)})()""")
    ll=pg.evaluate("tpKon.toLatLon(544,274)");ctx.set_geolocation({'latitude':ll[0],'longitude':ll[1],'accuracy':5});pg.wait_for_timeout(1500)
    for _ in range(3):
        pg.evaluate("tpKon.fix(%f,%f,5)"%(ll[0],ll[1]));pg.wait_for_timeout(300)
    chk('precise after on-site calibration',pg.evaluate('tpKon.state().rms')<2,pg.evaluate('tpKon.state().rms'))
    pg.wait_for_timeout(500);print(' toast dbg',pg.evaluate("[document.getElementById('konIpucu').hidden,document.getElementById('konIpucu').innerText,KON.aday&&KON.aday.n,JSON.stringify(KON.son),KON.dis,konPrecise(),kartAcik(),String(sec),hg,ag,JSON.stringify(KON.pos),JSON.stringify(konYakinlar(1).map(r=>[r.o.no,Math.round(r.m)])),document.getElementById('panel').hidden]"));vis=pg.is_visible('#konIpucu');chk('suggestion toast near a building',vis,pg.inner_text('#konIpucu') if vis else '')
    pg.screenshot(path='/tmp/k2.png')
    if vis:
        pg.click('#konIpucu .p');pg.wait_for_timeout(600);chk('Open shows the card',pg.evaluate('!document.getElementById("panel").hidden && !!tpSecili()'),pg.inner_text('#panel')[:60])
    pg.click('#konYk');pg.wait_for_timeout(300);n=pg.locator('#konYakin .r').count();chk('nearby list has entries',n>0,n)
    pg.screenshot(path='/tmp/k3.png');pg.click('#konYk')
    pg.click('#konTak');pg.wait_for_timeout(300);chk('follow on',pg.evaluate('tpKon.state().tak'))
    pg.mouse.click(700,600);pg.mouse.down();pg.mouse.up();pg.wait_for_timeout(200);chk('touching the map ends follow',not pg.evaluate('tpKon.state().tak'))
    # heading from movement
    pg.evaluate("tpKon.fix(%f,%f,5,90,2)"%(ll[0],ll[1]));chk('heading from movement',pg.evaluate('tpKon.state().hd')==90)
    pg.click('#konKp');chk('stop hides everything',not pg.evaluate('tpKon.state().vis') and not pg.is_visible('#konDur'))
    chk('desktop no page errors',not errs,errs)
    ctx.close()
    # --- calibration panel
    ctx,pg,errs=page(b,1280,800,url='http://localhost/?kal=1')
    chk('calibration panel opens with ?kal=1',pg.is_visible('#kal'))
    pg.evaluate("tpGit(52)");pg.wait_for_timeout(600)
    ll=pg.evaluate("tpKon.toLatLon(544,274)")
    pg.evaluate("tpKon.fix(%f,%f,6)"%(ll[0],ll[1]));pg.wait_for_timeout(300)
    pg.click('#kal button:has-text("Record")');
    for _ in range(8):
        pg.evaluate("tpKon.fix(%f,%f,6)"%(ll[0]+0.00001,ll[1]));pg.wait_for_timeout(1000)
    pg.wait_for_timeout(1200);saved=pg.evaluate("JSON.parse(localStorage.getItem('tpKal')||'[]')")
    chk('calibration point stored',len(saved)==1 and saved[0]['x'] in range(480,620),saved[:1])
    chk('calibration panel no page errors',not errs,errs);ctx.close()
    # --- permission denied
    ctx,pg,errs=page(b,1280,800,perm=False)
    pg.click('#bDaha');pg.click('#bKonum');pg.wait_for_timeout(400);chk('privacy card appears first',pg.is_visible('#konSor'))
    pg.screenshot(path='/tmp/k4.png');pg.click('#konEv');pg.wait_for_timeout(1500)
    chk('denied permission shows help and stops',pg.is_visible('#konIpucu') and not pg.is_visible('#konDur'),pg.inner_text('#konIpucu') if pg.is_visible('#konIpucu') else '')
    chk('denied no page errors',not errs,errs);ctx.close()
    # --- mobile
    ctx,pg,errs=page(b,400,800)
    ll=pg.evaluate("tpKon.toLatLon(544,274)");ctx.set_geolocation({'latitude':ll[0],'longitude':ll[1],'accuracy':8})
    pg.evaluate('hosKapat()');pg.click('#bMenu');pg.click('#bKonum');pg.wait_for_timeout(1500)
    chk('location button is inside the phone menu, not a chip',not pg.is_visible('#bKonum2'))
    box=pg.evaluate("(()=>{const r=document.getElementById('konDur').getBoundingClientRect();return [r.left,r.right,innerWidth,document.documentElement.scrollWidth]})()")
    chk('status pill fits 400 px',box[0]>=0 and box[1]<=box[2]+0.5 and box[3]==box[2],box)
    pg.screenshot(path='/tmp/k5.png');pg.click('#konYk');pg.wait_for_timeout(300);pg.screenshot(path='/tmp/k6.png')
    ov=pg.evaluate("(()=>{const R=i=>{const e=document.getElementById(i);return e&&e.offsetHeight?e.getBoundingClientRect():null};const a=R('konDur');return ['top','gez','sesAna'].map(i=>{const b=R(i);return b&&a&&!(a.bottom<=b.top||a.top>=b.bottom||a.right<=b.left||a.left>=b.right)?i:null}).filter(Boolean)})()")
    chk('status pill does not cover toolbar, chips or audio button',ov==[],ov)
    chk('mobile no page errors',not errs,errs);ctx.close()
    b.close()
print('ALL OK' if ok else 'SOME FAILED')
