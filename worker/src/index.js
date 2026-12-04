// PIN-protected mirror of the Topkapı guide.
// The 4-digit PIN is derived from a secret and rotates every 3 days (see pin.js). Checked on the server,
// rate-limited per IP and globally. A correct PIN sets a signed cookie that stops working when the PIN rotates.
import {periodNow, pinFor, sessFor, periodEnd} from './pin.js';

const COOKIE = 'tp';
const te = new TextEncoder();
const eq = (a, b) => { if (a.length !== b.length) return false; let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i); return r === 0; };
const cookieOf = (req, n) => (req.headers.get('Cookie') || '').split(/;\s*/).map(x => x.split('=')).find(x => x[0] === n)?.[1] || '';

const FORM = (msg, lang) => `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Topkapı</title>
<style>:root{--bg:#f6f1e7;--fg:#2b2620;--ac:#9c4a2f;--bd:#d9cdb8}@media(prefers-color-scheme:dark){:root{--bg:#1c1814;--fg:#efe7d8;--ac:#e0a07f;--bd:#4a3f33}}
body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--fg);font:16px system-ui,sans-serif}
form{width:min(320px,calc(100vw - 32px));text-align:center}h1{font-size:20px;margin:0 0 6px}p{margin:0 0 18px;opacity:.75}
input{width:100%;box-sizing:border-box;font-size:32px;letter-spacing:.5em;text-align:center;padding:10px;border:1px solid var(--bd);border-radius:10px;background:transparent;color:var(--fg)}
button{margin-top:14px;width:100%;padding:12px;font-size:16px;border:0;border-radius:10px;background:var(--ac);color:#fff}.e{color:#b3261e;margin-top:12px;min-height:1.2em}</style></head>
<body><form method="post" action="/giris"><h1>Topkapı Palace Guide</h1><p>${lang === 'tr' ? '4 haneli PIN' : 'Enter the 4-digit PIN'}</p>
<input name="pin" inputmode="numeric" pattern="[0-9]{4}" maxlength="4" autocomplete="one-time-code" autofocus required aria-label="PIN"><button>${lang === 'tr' ? 'Giriş' : 'Enter'}</button><div class="e" role="alert">${msg}</div></form></body></html>`;

const html = (b, s = 200) => new Response(b, {status: s, headers: {'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex, nofollow'}});

export default {
  async fetch(req, env) {
    const url = new URL(req.url), lang = (req.headers.get('Accept-Language') || '').startsWith('tr') ? 'tr' : 'en';
    const p = periodNow();
    if (url.pathname === '/robots.txt') return new Response('User-agent: *\nDisallow: /\n');
    if (url.pathname === '/giris' && req.method === 'POST') {
      const ip = req.headers.get('CF-Connecting-IP') || 'x';
      const [a, g] = await Promise.all([env.LIMIT_IP.limit({key: ip}), env.LIMIT_ALL.limit({key: 'all'})]);
      if (!a.success || !g.success) return html(FORM(lang === 'tr' ? 'Çok fazla deneme. Biraz bekleyin.' : 'Too many attempts. Please wait a minute.', lang), 429);
      const pin = String((await req.formData()).get('pin') || '');
      if (!/^\d{4}$/.test(pin) || !eq(pin, await pinFor(env.PIN_SECRET, p))) return html(FORM(lang === 'tr' ? 'Yanlış PIN.' : 'Wrong PIN.', lang), 401);
      const age = Math.max(60, Math.floor(periodEnd(p) - Date.now() / 1000));
      return new Response(null, {status: 303, headers: {Location: '/', 'Set-Cookie': `${COOKIE}=${await sessFor(env.PIN_SECRET, p)}; Max-Age=${age}; Path=/; HttpOnly; Secure; SameSite=Lax`, 'Cache-Control': 'no-store'}});
    }
    if (!eq(cookieOf(req, COOKIE), await sessFor(env.PIN_SECRET, p))) return html(FORM('', lang), 401);
    const path = url.pathname === '/' ? '/model.html' : url.pathname === '/dizin' ? '/dizin.html' : null;
    if (!path) return new Response('Not found', {status: 404});
    const r = await env.ASSETS.fetch(new Request(new URL(path, url), {method: 'GET'}));
    const h = new Headers(r.headers); h.set('Cache-Control', 'private, no-store'); h.set('X-Robots-Tag', 'noindex, nofollow');
    return new Response(r.body, {status: r.status, headers: h});
  }
};
