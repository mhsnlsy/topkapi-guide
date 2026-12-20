// Personal visitor links, shared by the Worker (verify) and the admin page (create).
// A link is a signed token: <expiry-unix-seconds>.<label>.<signature>. Valid for 3 days from the moment it is created.
// Stateless: nothing is stored. Creating a new link always gives a fresh 3-day window.
export const VALID = 3 * 86400;
const te = new TextEncoder();
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
async function sig(secret, msg) {
  const k = await crypto.subtle.importKey('raw', te.encode(secret), {name: 'HMAC', hash: 'SHA-256'}, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', k, te.encode('link:' + msg))).slice(0, 40);
}
export const cleanLabel = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 20);
export async function makeToken(secret, label = '', now = Date.now() / 1000, valid = VALID) {
  const exp = Math.floor(now + valid), l = cleanLabel(label), m = exp + '.' + l;
  return {token: m + '.' + await sig(secret, m), exp};
}
// One permanent link, for the owner: ?k=p.<64 hex>. Only the SHA-256 of the key is kept here, so the key cannot be read from the code.
// To revoke it, replace PERM_HASH (or set it to '') and deploy. It never expires; its stats label is 'kalici'.
const PERM_HASH = 'ae57a772e803a91ac8e9633f221e25fe6fdc423c1566375e632aeea05a0891ef';
export const PERM_EXP = 32503680000; // year 3000
async function permOk(token) {
  const m = /^p\.([0-9a-f]{64})$/.exec(String(token || ''));
  if (!m || !PERM_HASH) return false;
  const want = hex(await crypto.subtle.digest('SHA-256', te.encode(m[1])));
  let r = 0; for (let i = 0; i < 64; i++) r |= want.charCodeAt(i) ^ PERM_HASH.charCodeAt(i);
  return r === 0;
}
// returns {exp,label} or null
export async function checkToken(secret, token, now = Date.now() / 1000) {
  if (await permOk(token)) return {exp: PERM_EXP, label: 'kalici'};
  const m = /^(\d{9,11})\.([a-z0-9-]{0,20})\.([0-9a-f]{40})$/.exec(String(token || ''));
  if (!m || Number(m[1]) <= now) return null;
  const want = await sig(secret, m[1] + '.' + m[2]);
  let r = 0; for (let i = 0; i < 40; i++) r |= want.charCodeAt(i) ^ m[3].charCodeAt(i);
  return r === 0 ? {exp: Number(m[1]), label: m[2]} : null;
}
// Admin proof for reading the statistics: <unix-seconds>.<signature>, valid for 5 minutes; made in the admin page from the same secret.
export async function adminProof(secret, now = Date.now() / 1000) { const m = String(Math.floor(now)); return m + '.' + await sig(secret, 'adm:' + m); }
export async function checkAdmin(secret, proof, now = Date.now() / 1000) {
  const m = /^(\d{9,11})\.([0-9a-f]{40})$/.exec(String(proof || ''));
  if (!m || Math.abs(now - Number(m[1])) > 300) return false;
  const want = await sig(secret, 'adm:' + m[1]);
  let r = 0; for (let i = 0; i < 40; i++) r |= want.charCodeAt(i) ^ m[2].charCodeAt(i);
  return r === 0;
}
