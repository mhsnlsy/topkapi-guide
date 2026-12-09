# While the Four-Hour Tour runs, the narration player (next / previous / Chapters / auto-advance) follows the tour stops and the route bar follows the player.
import struct
from playwright.sync_api import sync_playwright
three=open('node_modules/three/build/three.min.js').read()
html='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+open('model.html').read()+'</body></html>'
def wav(sec=60,sr=8000):
    n=sec*sr;d=b'\x80'*n
    return b'RIFF'+struct.pack('<I',36+n)+b'WAVEfmt '+struct.pack('<IHHIIHH',16,1,1,sr,sr,1,8)+b'data'+struct.pack('<I',n)+d
W=wav()
bad=[]
def chk(n,c,x=''):
    print(('PASS ' if c else 'FAIL ')+n,x if not c else '')
    if not c: bad.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
    ctx=b.new_context(viewport={'width':1400,'height':900});pg=ctx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
    pg.route('**/audio/*.mp3',lambda r:r.fulfill(body=W,content_type='audio/wav'))
    pg.route('http://localhost/',lambda r:r.fulfill(body=html,content_type='text/html'))
    pg.goto('http://localhost/');pg.wait_for_timeout(2500)
    pg.click('#hosTur');pg.wait_for_timeout(800)
    for _ in range(3): pg.click('#rbX');pg.wait_for_timeout(300)
    st=lambda:pg.evaluate('tpRota.state().i')
    chk('at Gate of Salutation (stop 4)',st()==3,st())
    pg.click('#rbL');pg.wait_for_timeout(900)
    chk('player is on',pg.is_visible('#sesBar'))
    pg.click('#sesBar [data-a=so]');pg.wait_for_timeout(900)
    chk('player next -> route stop 5 (Imperial Council)',st()==4,st())
    chk('route bar follows',pg.inner_text('#rbT').endswith('Stop 5 of 42'),pg.inner_text('#rbT'))
    pg.click('#sesBar [data-a=so]');pg.wait_for_timeout(900)
    pg.click('#sesBar [data-a=so]');pg.wait_for_timeout(900)
    chk('silent stops are skipped by the player (-> stop 9, Gate of Felicity)',st()==8,st())
    pg.click('#sesBar [data-a=on]');pg.wait_for_timeout(900)
    chk('player previous goes back along the tour',st()==5,st())
    pg.click('#sesBar [data-a=li]');pg.wait_for_timeout(400)
    items=pg.eval_on_selector_all('#sesListe button[data-f]','e=>e.map(x=>x.textContent)')
    chk('Chapters lists tour stops in tour order',len(items)>10 and 'Gate of Salutation' in items[3] and 'Imperial Council' in items[4],items[:6])
    pg.click('#sesListe button[data-f]:nth-of-type(1)') if False else None
    pg.evaluate("document.querySelectorAll('#sesListe button[data-f]')[0].click()");pg.wait_for_timeout(900)
    chk('picking a chapter moves the route',st()==0,st())
    pg.evaluate("tpRota.goto(3,true)");pg.wait_for_timeout(500)
    chk('route Next stop while playing switches narration',pg.evaluate("tpSesCalan()") ,'')
    pg.evaluate("(()=>{const a=[...document.querySelectorAll('audio')];}) ()");pg.evaluate("tpSesEnd()");pg.wait_for_timeout(3000)
    chk('auto-advance at the end moves the route',st()==4,st())
    chk('no page errors',not errs,errs)
    b.close()
raise SystemExit(1 if bad else 0)
