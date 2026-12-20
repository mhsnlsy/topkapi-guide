// Offline support for the Topkapı guide. Served by the Worker at /sw.js (not behind a link).
// Pages: network first, the last good copy is the fallback while offline. Narration: saved on first play or by "Download for offline use".
// Saved copies stop working when the visitor link they came from has expired (the Worker sends X-Tp-Exp on every page).
const SH = 'tp-shell', AU = 'tp-audio', EXP = '/__exp';
const pageKey = u => u.origin + (u.pathname === '/dizin' ? '/dizin' : '/');
const expKey = () => self.location.origin + EXP;

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

const OFF = `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Topkapı</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f6f1e7;color:#2b2620;font:16px system-ui,sans-serif;text-align:center}@media(prefers-color-scheme:dark){body{background:#1c1814;color:#efe7d8}}div{max-width:340px;padding:16px}</style></head>
<body><div><h1 style="font-size:20px">Topkapı Palace Guide</h1><p lang="en">You are offline and no saved copy is available (or your link has expired). Connect to the internet and open your link again.</p><p lang="tr">Çevrimdışısınız ve kayıtlı kopya yok (ya da bağlantınızın süresi dolmuş). İnternete bağlanıp bağlantınızı yeniden açın.</p></div></body></html>`;

async function expiry() {
  const r = await (await caches.open(SH)).match(expKey());
  return r ? Number(await r.text()) : 0;
}
async function stillValid() { const e = await expiry(); return !e || e > Date.now() / 1000; }
async function purge() { await Promise.all([caches.delete(SH), caches.delete(AU)]); }

async function page(req) {
  const u = new URL(req.url);
  try {
    const r = await fetch(req);
    if (r.status === 401 || r.headers.get('X-Tp-Landing')) { await purge(); return r; }          // expired or invalid link: drop the saved copy too
    if (r.ok) {
      const c = await caches.open(SH), e = r.headers.get('X-Tp-Exp');
      await c.put(pageKey(u), r.clone());
      if (e) await c.put(expKey(), new Response(e));
    }
    return r;
  } catch (err) {
    const c = await caches.open(SH), hit = await c.match(pageKey(u));
    if (hit && await stillValid()) return hit;
    return new Response(OFF, {status: 503, headers: {'Content-Type': 'text/html; charset=utf-8'}});
  }
}

async function asset(req) {
  const c = await caches.open(SH), hit = await c.match(req.url);
  if (hit) return hit;
  const r = await fetch(req);
  if (r.ok) c.put(req.url, r.clone());
  return r;
}

// the page asks for byte ranges (iPhone Safari needs them), so cached files are sliced here
async function ranged(r, req) {
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('Range') || '');
  if (!m || (!m[1] && !m[2])) return r;
  const b = await r.arrayBuffer(), n = b.byteLength;
  const from = m[1] ? Number(m[1]) : Math.max(0, n - Number(m[2])), to = m[1] && m[2] ? Math.min(Number(m[2]), n - 1) : n - 1;
  if (from > to || from >= n) return new Response(null, {status: 416, headers: {'Content-Range': `bytes */${n}`}});
  return new Response(b.slice(from, to + 1), {status: 206, headers: {'Content-Type': 'audio/mpeg', 'Accept-Ranges': 'bytes', 'Content-Range': `bytes ${from}-${to}/${n}`, 'Content-Length': String(to - from + 1)}});
}
async function audio(req) {
  const c = await caches.open(AU), url = req.url.split('?')[0];
  let r = await c.match(url);
  if (r) return (await stillValid()) ? ranged(r, req) : new Response('', {status: 403});
  r = await fetch(url, {credentials: 'same-origin'});
  if (r.status !== 200) return r;
  await c.put(url, r.clone());
  return ranged(r, req);
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.origin !== self.location.origin) return;
  if ((u.pathname === '/' || u.pathname === '/dizin') && !u.searchParams.has('k')) return e.respondWith(page(req));
  if (/^\/audio\/[0-9a-f]{16}\.mp3$/.test(u.pathname)) return e.respondWith(audio(req));
  if (u.pathname === '/three.min.js') return e.respondWith(asset(req));
});
