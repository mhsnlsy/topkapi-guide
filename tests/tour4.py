# Welcome card starts the Four-Hour Tour; block names in the route bar; resume; places menu and time strip on phones.
from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
bad=[]
def chk(n,c,x=''):
    print(('PASS ' if c else 'FAIL ')+n,x if not c else '')
    if not c: bad.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    ctx=b.new_context(viewport={'width':390,'height':800},has_touch=True);pg=ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.route('http://x/',lambda r:r.fulfill(body=html,content_type='text/html'))
    pg.goto('http://x/');pg.wait_for_timeout(2500)
    chk('welcome: primary button is the tour',pg.inner_text('#hosTur').startswith('Start the Four-Hour'))
    chk('welcome: location/timeline lines are gone',not pg.is_visible('#hos li[data-s=hos3]') and not pg.is_visible('#hosDil'))
    chk('phone: Info lives in the menu',not pg.is_visible('#bBilgi'))
    chk('phone: place chips collapsed',pg.is_visible('#gezT') and not pg.is_visible('#gez button[data-g=H]'))
    chk('phone: time strip collapsed',not pg.is_visible('#time') and pg.is_visible('#tzT'))
    pg.click('#hosTur');pg.wait_for_timeout(1200)
    st=pg.evaluate('tpRota.state()');chk('tour started',st['id']=='t4' and st['i']==0,st)
    chk('route bar shows block',pg.inner_text('#rbT').startswith('First Courtyard'),pg.inner_text('#rbT'))
    for _ in range(3): pg.click('#rbX');pg.wait_for_timeout(250)
    chk('block changes',pg.inner_text('#rbT').startswith('Second Courtyard'),pg.inner_text('#rbT'))
    pg.reload();pg.wait_for_timeout(2500)
    chk('welcome offers to continue',pg.inner_text('#hosTur').startswith('Continue the tour'),pg.inner_text('#hosTur'))
    pg.click('#hosTur');pg.wait_for_timeout(800)
    chk('continue keeps the stop',pg.evaluate('tpRota.state().i')==3)
    pg.click('#gezT');chk('places menu opens',pg.is_visible('#gez button[data-g=H]'))
    pg.click('#tzT');chk('time strip opens',pg.is_visible('#time'))
    pg.click('#time .tlk');chk('time strip closes',not pg.is_visible('#time'))
    chk('no page errors',not errs,errs)
    b.close()
raise SystemExit(1 if bad else 0)
