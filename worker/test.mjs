import worker from './src/index.js';
import {makeToken, checkToken, VALID, adminProof} from './src/link.js';
const secret = process.argv[2] || 'test-secret';
const assets = {fetch: async r => new Response('<h1>' + new URL(r.url).pathname + '</h1>')};
const env = {LINK_SECRET: secret, ASSETS: assets};
const get = (path, headers = {}) => worker.fetch(new Request('https://x' + path, {headers}), env);
const now = Date.now() / 1000;
const {token, exp} = await makeToken(secret, 'John Smith!');
if (Math.abs(exp - (now + VALID)) > 5) throw 'validity must be 3 days';
if (!token.includes('.john-smith.')) throw 'label';
let r = await get('/'); if (r.status !== 200 || r.headers.get('X-Tp-Landing') !== '1' || !(await r.text()).includes('Topkap')) throw 'no token shows the public front page';
r = await get('/dizin'); if (r.status !== 401) throw 'no token must be refused';
r = await get('/', {'Accept-Language': 'tr'}); if (!(await r.text()).includes('kişisel bağlantı')) throw 'turkish front page';
r = await get('/'); if (!(await r.text()).includes('mailto:info@muhsinulusoy.dev')) throw 'request-link mail button';
r = await get('/'); if (!(await r.text()).includes('buymeacoffee.com/muhsinulusoy')) throw 'coffee link';
r = await get('/?k=' + token); if (r.status !== 303) throw 'good link';
const ck = r.headers.get('Set-Cookie'); if (!/HttpOnly/.test(ck) || !/Secure/.test(ck)) throw 'cookie flags';
if (r.headers.get('Location') !== '/') throw 'token must be stripped from URL';
const c = ck.split(';')[0];
r = await get('/', {Cookie: c}); if (r.status !== 200 || !(await r.text()).includes('/model.html')) throw 'model';
r = await get('/dizin', {Cookie: c}); if (!(await r.text()).includes('/dizin.html')) throw 'dizin';
r = await get('/other', {Cookie: c}); if (r.status !== 404) throw '404';
r = await get('/?k=' + token.slice(0, -1) + (token.endsWith('0') ? '1' : '0')); if (r.status !== 401) throw 'tampered signature';
r = await get('/?k=' + token.replace(/^\d+/, String(exp + 86400))); if (r.status !== 401) throw 'extended expiry must fail';
const old = await makeToken(secret, 'a', now - VALID - 10); if (await checkToken(secret, old.token)) throw 'expired token'; 
r = await get('/?k=' + old.token); if (r.status !== 401) throw 'expired link refused';
r = await get('/', {Cookie: 'tp=' + (await makeToken('other', 'x')).token}); if (r.headers.get('X-Tp-Landing') !== '1') throw 'other secret';
const t2 = await makeToken(secret, 'a', now + 3600); if (t2.exp <= exp) throw 'renewed link has a later expiry';
r = await get('/sw.js'); if (r.status !== 200 || r.headers.get('Service-Worker-Allowed') !== '/' || !/javascript/.test(r.headers.get('Content-Type'))) throw 'sw.js must be served without a link';
env.ASSETS = {fetch: async () => new Response('img')};
r = await get('/landing-bg.webp'); if (r.status !== 200 || r.headers.get('Content-Type') !== 'image/webp') throw 'landing background without a link';
env.ASSETS = assets;
r = await get('/manifest.webmanifest'); if (r.status !== 200) throw 'manifest without a link';
r = await get('/three.min.js'); if (r.status !== 401) throw 'three.min.js needs a link';
r = await get('/three.min.js', {Cookie: c}); if (r.status !== 200 || !/javascript/.test(r.headers.get('Content-Type'))) throw 'three.min.js with a link';
r = await get('/', {Cookie: c}); if (Number(r.headers.get('X-Tp-Exp')) !== exp) throw 'pages must carry the link expiry for the offline copy';
r = await get('/dizin', {Cookie: c}); if (Number(r.headers.get('X-Tp-Exp')) !== exp) throw 'index page expiry';
const A = '/audio/0123456789abcdef.mp3';
env.ASSETS = {fetch: async () => new Response('0123456789')};
r = await get(A); if (r.status !== 401) throw 'audio needs a link';
r = await get(A, {Cookie: c}); if (r.status !== 200 || (await r.text()) !== '0123456789') throw 'audio';
r = await get(A, {Cookie: c, Range: 'bytes=0-1'}); if (r.status !== 206 || (await r.text()) !== '01' || r.headers.get('Content-Range') !== 'bytes 0-1/10') throw 'range';
r = await get(A, {Cookie: c, Range: 'bytes=-3'}); if ((await r.text()) !== '789') throw 'suffix range';
r = await get(A, {Cookie: c, Range: 'bytes=20-'}); if (r.status !== 416) throw 'bad range';
r = await get('/audio/manifest.json', {Cookie: c}); if (r.status !== 404) throw 'only mp3';
console.log('worker OK');
// ---- statistics (STATS KV is optional) ----
{
  const kv = new Map();
  const STATS = {get: async k => kv.get(k) ?? null, put: async (k, v) => { kv.set(k, v); }, list: async () => ({keys: [...kv.keys()].map(name => ({name})), list_complete: true})};
  const env2 = {...env, STATS}, pend = [], ctx = {waitUntil: p => pend.push(p)};
  const g2 = (path, headers = {}, init = {}) => worker.fetch(new Request('https://x' + path, {headers, ...init}), env2, ctx);
  const t = await makeToken(secret, 'Ayse');
  let r = await g2('/?k=' + t.token); await Promise.all(pend.splice(0)); if (r.status !== 303) throw 'stats: open';
  const c2 = r.headers.get('Set-Cookie').split(';')[0];
  r = await g2('/__st', {Cookie: c2}, {method: 'POST', body: 'S|b12|0,bad id!,S|b12|0'}); await Promise.all(pend.splice(0)); if (r.status !== 204) throw 'stats: post';
  r = await g2('/__st', {}, {method: 'POST', body: 'x'}); if (r.status !== 401) throw 'stats: post needs a link';
  r = await g2('/__stats'); if (r.status !== 404) throw 'stats: report hidden without proof';
  r = await g2('/__stats', {'X-Tp-Admin': await adminProof('other')}); if (r.status !== 404) throw 'stats: wrong secret';
  r = await g2('/__stats', {'X-Tp-Admin': await adminProof(secret)}); const j = await r.json();
  if (j.links.ayse.o !== 1 || j.cards['S|b12|0'] !== 1 || j.links.ayse.u !== 1 || Object.keys(j.cards).length !== 1) throw 'stats: counts ' + JSON.stringify(j);
  r = await g2('/__panel'); if (r.status !== 200 || !(await r.text()).includes('/__stats')) throw 'stats: panel page';
  r = await g2('/__stats', {}, {method: 'OPTIONS'}); if (r.status !== 204 || r.headers.get('Access-Control-Allow-Origin') !== '*') throw 'stats: preflight';
  const r3 = await worker.fetch(new Request('https://x/?k=' + t.token), env); if (r3.status !== 303) throw 'works without KV';
  const r4 = await worker.fetch(new Request('https://x/__st', {method: 'POST', body: 'a', headers: {Cookie: c2}}), env); if (r4.status !== 204) throw 'post without KV';
}
console.log('stats ok');
{
  // permanent link: a wrong key is refused; the real key (PERM_KEY=... when running the test by hand) must open, set a long cookie and pass /
  let r = await get('/?k=p.' + '0'.repeat(64)); if (r.status !== 401) throw 'perm: wrong key must be refused';
  r = await get('/?k=p.nothex'); if (r.status !== 401) throw 'perm: malformed key';
  if (process.env.PERM_KEY) {
    r = await get('/?k=p.' + process.env.PERM_KEY); if (r.status !== 303) throw 'perm: real key must open';
    const c = r.headers.get('Set-Cookie'); if (!/Max-Age=\d{9,}/.test(c)) throw 'perm: long cookie';
    r = await get('/', {Cookie: c.split(';')[0]}); if (r.status !== 200 || r.headers.get('X-Tp-Exp') !== '32503680000') throw 'perm: page opens with the cookie';
  }
  console.log('perm ok');
}
{
  // admin page: only the permanent owner link may open it
  const kv = new Map(), STATS = {get: async k => kv.get(k) ?? null, put: async (k, v) => { kv.set(k, v); }, list: async () => ({keys: [...kv.keys()].map(name => ({name})), list_complete: true})};
  const e2 = {...env, STATS};
  const g = (p, h = {}, o = {}) => worker.fetch(new Request('https://x' + p, {headers: h, ...o}), e2);
  const t = await makeToken(secret, 'Ayse');
  let r = await g('/admin', {Cookie: 'tp=' + t.token}); if (r.status !== 401) throw 'admin: an ordinary link must not open it';
  r = await g('/admin'); if (r.status !== 401) throw 'admin: no cookie';
  if (process.env.PERM_KEY) {
    const ck = {Cookie: 'tp=p.' + process.env.PERM_KEY};
    r = await g('/admin', ck); if (r.status !== 200 || !(await r.text()).includes('Ziyaretçi linki')) throw 'admin: owner opens the page';
    r = await g('/admin/api/stats', ck); if (r.status !== 404) throw 'admin: api needs the header';
    const H = {...ck, 'X-Tp-Admin-Req': '1'};
    r = await g('/admin/api/stats', H); if (r.status !== 200 || !(await r.json()).ok) throw 'admin: stats';
    r = await g('/admin/api/link', {...H, 'Content-Type': 'application/json'}, {method: 'POST', body: JSON.stringify({names: ['Ali', ''], days: 30})});
    const j = await r.json(); if (r.status !== 200 || j.links.length !== 2) throw 'admin: links ' + JSON.stringify(j);
    const c1 = await checkToken(secret, j.links[0].token); if (!c1 || c1.label !== 'ali' || Math.abs(c1.exp - (Date.now() / 1000 + 30 * 86400)) > 10) throw 'admin: 30-day link must verify';
    r = await g('/admin/api/link', {...H, 'Content-Type': 'application/json'}, {method: 'POST', body: JSON.stringify({names: ['Kalici Ziyaretci'], days: 0})});
    const p = await r.json(); const c2 = await checkToken(secret, p.links[0].token); if (!c2 || c2.exp < 4e10) throw 'admin: permanent visitor link';
    r = await g('/admin/api/link', {...H, 'Content-Type': 'application/json'}, {method: 'POST', body: JSON.stringify({names: ['x'], days: -5})}); if (r.status !== 400) throw 'admin: bad days refused';
    r = await g('/admin/api/link', {Cookie: 'tp=' + t.token, 'X-Tp-Admin-Req': '1'}, {method: 'POST', body: '{}'}); if (r.status !== 401) throw 'admin: ordinary link cannot make links';
  }
  console.log('admin ok');
}
