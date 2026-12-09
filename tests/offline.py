# Offline mode: service worker, download button, reload without network, byte ranges, expiry and purge on a refused link.
# A small local server stands in for the Cloudflare Worker (same paths, X-Tp-Exp header).
import http.server, threading, time, os, json
from playwright.sync_api import sync_playwright
pub = 'worker/public'
state = {'exp': int(time.time()) + 3600, 'status': 200}
TYPES = {'.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mp3': 'audio/mpeg', '.json': 'application/json', '.png': 'image/png', '.webmanifest': 'application/manifest+json'}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        path = self.path.split('?')[0]
        f = {'/': '/model.html', '/dizin': '/dizin.html'}.get(path, path)
        if path in ('/', '/dizin') and state['status'] != 200:
            self.send_response(state['status']); self.send_header('Content-Type', 'text/html'); self.end_headers(); self.wfile.write(b'no'); return
        fp = pub + f
        if not os.path.isfile(fp): self.send_response(404); self.end_headers(); return
        b = open(fp, 'rb').read()
        self.send_response(200); self.send_header('Content-Type', TYPES.get(os.path.splitext(fp)[1], 'application/octet-stream'))
        self.send_header('Content-Length', str(len(b)))
        if path in ('/', '/dizin'): self.send_header('X-Tp-Exp', str(state['exp'])); self.send_header('Cache-Control', 'no-store')
        if path == '/sw.js': self.send_header('Service-Worker-Allowed', '/')
        self.end_headers(); self.wfile.write(b)
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 8765), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = 'http://localhost:8765'
ok = True
def chk(name, cond, info=''):
    global ok
    if not cond: ok = False
    print(('PASS ' if cond else 'FAIL ') + name, info)
man = json.load(open(pub + '/audio/manifest.json')); first = sorted(man.values())[0]
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
    ctx = b.new_context(viewport={'width': 400, 'height': 800}); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(base + '/'); pg.wait_for_timeout(2500)
    chk('page loads from the local three.js copy', pg.evaluate("typeof THREE!=='undefined'"))
    chk('offline helper supported', pg.evaluate('tpOff.ok'))
    pg.wait_for_function("navigator.serviceWorker.controller!==null", timeout=15000) if pg.evaluate("navigator.serviceWorker.controller===null") is False else (pg.reload(), pg.wait_for_timeout(2500))
    chk('service worker controls the page', pg.evaluate("!!navigator.serviceWorker.controller"))
    pg.evaluate('hosKapat()')
    pg.evaluate("document.getElementById('bAyar').click()"); pg.wait_for_timeout(500)
    pg.wait_for_function("document.querySelector('#ayKart').innerText.includes('Saved: 0 of')", timeout=10000) if True else None
    chk('settings shows not saved yet', 'Saved: 0 of' in pg.inner_text('#ayKart'), pg.inner_text('#ayO')[:120])
    pg.click('#ayD'); pg.wait_for_function("document.getElementById('ayS')&&/Ready/.test(document.getElementById('ayS').textContent)", timeout=120000)
    chk('download finished and says ready', 'Ready' in pg.inner_text('#ayS'), pg.inner_text('#ayS'))
    st = pg.evaluate('tpOff.status().then(s=>s)')
    chk('every narration file is saved', st['have'] == st['total'] and st['total'] > 50 and st['pages'], st)
    # ---- offline
    ctx.set_offline(True); pg.wait_for_timeout(300)
    chk('offline notice shown', pg.is_visible('text=Offline — saved'))
    pg.reload(); pg.wait_for_timeout(2800)
    chk('page opens without network', pg.evaluate("typeof THREE!=='undefined'&&!!document.getElementById('panel')"))
    r = pg.evaluate("""fetch('/audio/%s').then(async r=>[r.status,(await r.arrayBuffer()).byteLength])""" % first)
    chk('saved narration plays offline', r[0] == 200 and r[1] > 2000, r)
    r2 = pg.evaluate("""fetch('/audio/%s',{headers:{Range:'bytes=0-99'}}).then(async r=>[r.status,r.headers.get('Content-Range'),(await r.arrayBuffer()).byteLength])""" % first)
    chk('byte ranges work from the saved copy', r2[0] == 206 and r2[2] == 100 and r2[1].startswith('bytes 0-99/'), r2)
    g = ctx.new_page(); g.goto(base + '/dizin'); g.wait_for_timeout(1500)
    chk('index page opens offline too', g.evaluate("!!document.getElementById('liste')"))
    g.close()
    # ---- link expiry while offline: the saved copy must stop working
    ctx.set_offline(False); state['exp'] = int(time.time()) - 5
    pg.reload(); pg.wait_for_timeout(2500)
    ctx.set_offline(True); pg.reload(); pg.wait_for_timeout(1500)
    chk('expired link: saved copy refused offline', 'expired' in pg.inner_text('body') or 'no saved copy' in pg.inner_text('body'), pg.inner_text('body')[:90])
    r = pg.evaluate("""fetch('/audio/%s').then(r=>r.status)""" % first)
    chk('expired link: narration refused offline', r == 403, r)
    # ---- a refused link online removes the saved copy
    ctx.set_offline(False); state['exp'] = int(time.time()) + 3600; pg.reload(); pg.wait_for_timeout(2500)
    state['status'] = 401; pg.reload(); pg.wait_for_timeout(1500)
    keys = pg.evaluate("caches.keys()")
    chk('refused link (401) clears the saved copy', 'tp-shell' not in keys and 'tp-audio' not in keys, keys)
    chk('no page errors', not [e for e in errs if 'THREE' not in e], errs[:2])
    b.close()
print('ALL PASS' if ok else 'FAILURES'); raise SystemExit(0 if ok else 1)
