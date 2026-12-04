// PIN derivation shared by the Worker and the admin page (same algorithm, same secret).
// Rotation: every 3 days, at 00:00 Istanbul time. Anchor = 2026-12-05 00:00 Europe/Istanbul (UTC+3).
export const ANCHOR = 1796418000, PERIOD = 3 * 86400;
const te = new TextEncoder();
export const periodNow = (now = Date.now() / 1000) => Math.floor((now - ANCHOR) / PERIOD);
export const periodEnd = p => ANCHOR + (p + 1) * PERIOD;
async function mac(secret, msg) {
  const k = await crypto.subtle.importKey('raw', te.encode(secret), {name: 'HMAC', hash: 'SHA-256'}, false, ['sign']);
  return new Uint8Array(await crypto.subtle.sign('HMAC', k, te.encode(msg)));
}
export async function pinFor(secret, p) {
  const b = await mac(secret, 'pin:' + p);
  return String(((b[0] << 24 | b[1] << 16 | b[2] << 8 | b[3]) >>> 0) % 10000).padStart(4, '0');
}
export async function sessFor(secret, p) {
  return [...(await mac(secret, 'sess:' + p))].map(x => x.toString(16).padStart(2, '0')).join('');
}
