// Link-protected mirror of the Topkapı guide. Visitors need a personal link (?k=TOKEN) made in the admin page.
// A link is valid for 3 days from creation. A valid link sets an HttpOnly cookie, then the page opens at /.
import {checkToken, checkAdmin, makeToken} from './link.js';
import {ADMIN} from './admin.js';
import {bump, record, report, PANEL} from './stat.js';

const COOKIE = 'tp';
const cookieOf = (req, n) => (req.headers.get('Cookie') || '').split(/;\s*/).map(x => x.split('=')).find(x => x[0] === n)?.[1] || '';
const NO = lang => `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Topkapı</title>
<style>:root{--bg:#f6f1e7;--fg:#2b2620}@media(prefers-color-scheme:dark){:root{--bg:#1c1814;--fg:#efe7d8}}body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--fg);font:16px system-ui,sans-serif;text-align:center}div{max-width:320px;padding:16px}h1{font-size:20px}p{opacity:.75}</style></head>
<body><div><h1>Topkapı Palace Guide</h1><p>${lang === 'tr' ? 'Bu bağlantı geçersiz veya süresi dolmuş. Lütfen yeni bir bağlantı isteyin.' : 'This link is invalid or has expired. Please ask for a new link.'}</p></div></body></html>`;
// public front door at "/": says what the guide is; the guide itself still needs a personal link
const HOME = lang => {
  const T = lang === 'tr'
    ? {h: 'Topkapı Sarayı Rehberi', p: 'Sarayın avlularını, mekânlarını ve tarihî ayrıntılarını bir araya getiren etkileşimli 3B rehber. Sesli anlatım, ansiklopedi ve önerilen gezi rotaları içerir.', a: 'Rehber kişisel bağlantıyla açılır. Bağlantınız yoksa rehberinizden ya da e-posta ile yeni bir bağlantı isteyin.', m: 'Bağlantı iste', ms: 'Topkapı Rehberi bağlantı isteği', b: 'Portföye dön'}
    : {h: 'Topkapı Palace Guide', p: 'An interactive 3D guide to the palace: its courtyards, buildings and historical details, with audio narration, an encyclopedia and suggested visit routes.', a: 'The guide opens with a personal link. If you do not have one yet, ask your guide or request a new link by email.', m: 'Request a link', ms: 'Topkapı Guide link request', b: 'Back to portfolio'};
  return `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>${T.h}</title>
<style>:root{--bg:#f6f1e7;--fg:#2b2620;--ac:#a66f55}@media(prefers-color-scheme:dark){:root{--bg:#1c1814;--fg:#efe7d8;--ac:#d9a07f}}body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg) url(/landing-bg.webp) center/cover no-repeat fixed;color:var(--fg);font:16px/1.6 system-ui,sans-serif;text-align:center}main{max-width:420px;margin:24px;padding:28px 24px;border-radius:18px;background:color-mix(in srgb,var(--bg) 86%,transparent);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:0 18px 50px rgba(0,0,0,.28)}h1{font-size:26px;line-height:1.2;margin:0 0 14px}p{margin:0 0 14px;opacity:.8}.n{padding:12px 14px;border:1px solid color-mix(in srgb,var(--fg) 20%,transparent);border-radius:10px;font-size:14px}a{color:var(--ac);font-size:14px}a.c{display:inline-block;padding:9px 14px;border:1px solid color-mix(in srgb,var(--fg) 25%,transparent);border-radius:10px;color:var(--fg);text-decoration:none}a.m{display:inline-block;padding:10px 16px;border-radius:10px;background:var(--ac);color:var(--bg);font-weight:600;text-decoration:none}</style></head>
<body><main><h1>${T.h}</h1><p>${T.p}</p><p class="n">${T.a}</p><p><a class="m" href="mailto:info@muhsinulusoy.dev?subject=${encodeURIComponent(T.ms)}">${T.m} · info@muhsinulusoy.dev</a></p><p><a class="c" href="https://buymeacoffee.com/muhsinulusoy" target="_blank" rel="noopener">☕ Buy me a coffee</a></p><a href="https://muhsinulusoy.dev/">${T.b} ↗</a></main></body></html>`;
};
const PUBLIC = {'/sw.js': 'text/javascript; charset=utf-8', '/manifest.webmanifest': 'application/manifest+json', '/icon-192.png': 'image/png', '/icon-512.png': 'image/png', '/landing-bg.webp': 'image/webp'};
const html = (b, s) => new Response(b, {status: s, headers: {'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex, nofollow'}});

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url), lang = (req.headers.get('Accept-Language') || '').startsWith('tr') ? 'tr' : 'en';
    if (url.pathname === '/robots.txt') return new Response('User-agent: *\nDisallow: /\n');
    // not behind a link: they hold no guide content (offline helper, install files)
    if (PUBLIC[url.pathname]) {
      const a = await env.ASSETS.fetch(new Request(url, {method: 'GET'}));
      if (a.status !== 200) return new Response('Not found', {status: 404});
      const h = new Headers({'Content-Type': PUBLIC[url.pathname], 'Cache-Control': url.pathname === '/sw.js' ? 'no-cache' : 'public, max-age=86400', 'X-Robots-Tag': 'noindex, nofollow'});
      if (url.pathname === '/sw.js') h.set('Service-Worker-Allowed', '/');
      return new Response(a.body, {headers: h});
    }
    if (url.pathname === '/__panel') return new Response(PANEL, {headers: {'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex', 'Referrer-Policy': 'no-referrer'}});
    if (url.pathname === '/__stats') {
      if (req.method === 'OPTIONS') return new Response(null, {status: 204, headers: {'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'X-Tp-Admin', 'Access-Control-Max-Age': '600'}});
      if (!await checkAdmin(env.LINK_SECRET, req.headers.get('X-Tp-Admin'))) return new Response('Not found', {status: 404});
      return new Response(JSON.stringify(await report(env)), {headers: {'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'X-Tp-Admin'}});
    }
    const k = url.searchParams.get('k');
    if (k) {
      const c = await checkToken(env.LINK_SECRET, k);
      if (!c) return html(NO(lang), 401);
      const age = Math.max(60, Math.floor(c.exp - Date.now() / 1000));
      ctx && ctx.waitUntil(bump(env, c.label));
      return new Response(null, {status: 303, headers: {Location: url.pathname, 'Set-Cookie': `${COOKIE}=${k}; Max-Age=${age}; Path=/; HttpOnly; Secure; SameSite=Lax`, 'Cache-Control': 'no-store'}});
    }
    const ck = await checkToken(env.LINK_SECRET, cookieOf(req, COOKIE));
    if (!ck && url.pathname === '/' && req.method === 'GET') {
      const r = html(HOME(lang), 200);
      r.headers.set('X-Tp-Landing', '1');   // lets sw.js drop saved copies instead of caching this page
      return r;
    }
    if (!ck) return html(NO(lang), 401);
    // owner admin page: only the permanent owner link opens it
    if (url.pathname === '/admin' || url.pathname.startsWith('/admin/')) {
      if (ck.label !== 'kalici') return html(NO(lang), 401);
      const J = (o, st = 200) => new Response(JSON.stringify(o), {status: st, headers: {'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex'}});
      if (url.pathname === '/admin' && req.method === 'GET') return new Response(ADMIN, {headers: {'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex, nofollow', 'Referrer-Policy': 'no-referrer'}});
      // API calls carry a custom header, which a page on another site cannot add (CSRF guard)
      if (req.headers.get('X-Tp-Admin-Req') !== '1') return new Response('Not found', {status: 404});
      if (url.pathname === '/admin/api/stats' && req.method === 'GET') return J(await report(env));
      if (url.pathname === '/admin/api/link' && req.method === 'POST') {
        let b; try { b = await req.json(); } catch (e) { return J({error: 'bad json'}, 400); }
        const names = (Array.isArray(b.names) ? b.names : ['']).map(x => String(x).slice(0, 40)).slice(0, 100), days = Number(b.days);
        if (!names.length || !(days === 0 || (days >= 1 && days <= 3650))) return J({error: 'bad input'}, 400);
        const now = Date.now() / 1000, valid = days === 0 ? 99999999999 - now : days * 86400;
        const links = [];
        for (const n of names) { const t = await makeToken(env.LINK_SECRET, n, now, valid); links.push({name: n, token: t.token, exp: t.exp}); }
        return J({links});
      }
      return new Response('Not found', {status: 404});
    }
    // anonymous counters (opens per link label, cards read); never stores IPs, names or locations
    if (url.pathname === '/__st' && req.method === 'POST') { ctx && ctx.waitUntil(record(env, ck.label, await req.text())); return new Response(null, {status: 204}); }
    // narration files; byte ranges are needed by iPhone Safari
    if (/^\/audio\/[0-9a-f]{16}\.mp3$/.test(url.pathname)) {
      const a = await env.ASSETS.fetch(new Request(url, {method: 'GET'}));
      if (a.status !== 200) return new Response('Not found', {status: 404});
      const buf = await a.arrayBuffer(), n = buf.byteLength;
      const h = {'Content-Type': 'audio/mpeg', 'Accept-Ranges': 'bytes', 'Cache-Control': 'private, max-age=86400', 'X-Robots-Tag': 'noindex, nofollow'};
      const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('Range') || '');
      if (!m || (!m[1] && !m[2])) return new Response(buf, {headers: {...h, 'Content-Length': String(n)}});
      const from = m[1] ? Number(m[1]) : Math.max(0, n - Number(m[2])), to = m[1] && m[2] ? Math.min(Number(m[2]), n - 1) : n - 1;
      if (from > to || from >= n) return new Response(null, {status: 416, headers: {'Content-Range': `bytes */${n}`}});
      return new Response(buf.slice(from, to + 1), {status: 206, headers: {...h, 'Content-Range': `bytes ${from}-${to}/${n}`, 'Content-Length': String(to - from + 1)}});
    }
    // the 3D library is served from here so the pages also work offline
    if (url.pathname === '/three.min.js') {
      const a = await env.ASSETS.fetch(new Request(url, {method: 'GET'}));
      if (a.status !== 200) return new Response('Not found', {status: 404});
      return new Response(a.body, {headers: {'Content-Type': 'text/javascript; charset=utf-8', 'Cache-Control': 'private, max-age=86400', 'X-Robots-Tag': 'noindex, nofollow'}});
    }
    // e-books (EPUB / PDF): only with a valid link, like the pages
    const eb = /^\/ebook\/(topkapi-guide-(?:en|tr|es)\.(epub|pdf)|topkapi-four-(?:centuries-hours-en\.epub|hours-(?:en|tr|es)\.(?:epub|pdf)))$/.exec(url.pathname);
    if (eb) {
      const a = await env.ASSETS.fetch(new Request(url, {method: 'GET'}));
      if (a.status !== 200) return new Response('Not found', {status: 404});
      return new Response(a.body, {headers: {'Content-Type': eb[2] === 'pdf' ? 'application/pdf' : 'application/epub+zip', 'Content-Disposition': `attachment; filename="${eb[1]}"`, 'Cache-Control': 'private, no-store', 'X-Robots-Tag': 'noindex, nofollow'}});
    }
    const path = url.pathname === '/' ? '/model.html' : url.pathname === '/dizin' ? '/dizin.html' : null;
    if (!path) return new Response('Not found', {status: 404});
    const r = await env.ASSETS.fetch(new Request(new URL(path, url), {method: 'GET'}));
    const h = new Headers(r.headers); h.set('Cache-Control', 'private, no-store'); h.set('X-Robots-Tag', 'noindex, nofollow'); h.set('X-Tp-Exp', String(ck.exp));
    return new Response(r.body, {status: r.status, headers: h});
  }
};
