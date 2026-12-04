// Link-protected mirror of the Topkapı guide. Visitors need a personal link (?k=TOKEN) made in the admin page.
// A link is valid for 3 days from creation. A valid link sets an HttpOnly cookie, then the page opens at /.
import {checkToken} from './link.js';

const COOKIE = 'tp';
const cookieOf = (req, n) => (req.headers.get('Cookie') || '').split(/;\s*/).map(x => x.split('=')).find(x => x[0] === n)?.[1] || '';
const NO = lang => `<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Topkapı</title>
<style>:root{--bg:#f6f1e7;--fg:#2b2620}@media(prefers-color-scheme:dark){:root{--bg:#1c1814;--fg:#efe7d8}}body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--bg);color:var(--fg);font:16px system-ui,sans-serif;text-align:center}div{max-width:320px;padding:16px}h1{font-size:20px}p{opacity:.75}</style></head>
<body><div><h1>Topkapı Palace Guide</h1><p>${lang === 'tr' ? 'Bu bağlantı geçersiz veya süresi dolmuş. Lütfen yeni bir bağlantı isteyin.' : 'This link is invalid or has expired. Please ask for a new link.'}</p></div></body></html>`;
const html = (b, s) => new Response(b, {status: s, headers: {'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex, nofollow'}});

export default {
  async fetch(req, env) {
    const url = new URL(req.url), lang = (req.headers.get('Accept-Language') || '').startsWith('tr') ? 'tr' : 'en';
    if (url.pathname === '/robots.txt') return new Response('User-agent: *\nDisallow: /\n');
    const k = url.searchParams.get('k');
    if (k) {
      const c = await checkToken(env.LINK_SECRET, k);
      if (!c) return html(NO(lang), 401);
      const age = Math.max(60, Math.floor(c.exp - Date.now() / 1000));
      return new Response(null, {status: 303, headers: {Location: url.pathname, 'Set-Cookie': `${COOKIE}=${k}; Max-Age=${age}; Path=/; HttpOnly; Secure; SameSite=Lax`, 'Cache-Control': 'no-store'}});
    }
    if (!(await checkToken(env.LINK_SECRET, cookieOf(req, COOKIE)))) return html(NO(lang), 401);
    const path = url.pathname === '/' ? '/model.html' : url.pathname === '/dizin' ? '/dizin.html' : null;
    if (!path) return new Response('Not found', {status: 404});
    const r = await env.ASSETS.fetch(new Request(new URL(path, url), {method: 'GET'}));
    const h = new Headers(r.headers); h.set('Cache-Control', 'private, no-store'); h.set('X-Robots-Tag', 'noindex, nofollow');
    return new Response(r.body, {status: r.status, headers: h});
  }
};
