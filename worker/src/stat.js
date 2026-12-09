// Anonymous counters in the STATS KV namespace. Without the binding every function does nothing.
// Keys: o:<label> = times a link was opened, t:<label> = last open (unix s), r:<id> = cards read (all visitors), u:<label> = cards read via that label.
const ID = /^[A-Za-z0-9|_.:-]{1,60}$/;
const add = async (env, key) => { const n = Number(await env.STATS.get(key)) || 0; await env.STATS.put(key, String(n + 1)); };
export async function bump(env, label) {
  if (!env.STATS) return;
  try { await add(env, 'o:' + (label || '-')); await env.STATS.put('t:' + (label || '-'), String(Math.floor(Date.now() / 1000))); } catch (e) {}
}
export async function record(env, label, body) {
  if (!env.STATS) return;
  try {
    const ids = [...new Set(String(body).slice(0, 600).split(',').map(s => s.trim()).filter(s => ID.test(s)))].slice(0, 8);
    for (const id of ids) { await add(env, 'r:' + id); await add(env, 'u:' + (label || '-')); }
  } catch (e) {}
}
export async function report(env) {
  const out = {ok: !!env.STATS, links: {}, cards: {}};
  if (!env.STATS) return out;
  let cursor;
  do {
    const l = await env.STATS.list({cursor, limit: 1000});
    for (const k of l.keys) {
      const v = Number(await env.STATS.get(k.name)) || 0, [t, ...r] = k.name.split(':'), n = r.join(':');
      if (t === 'r') out.cards[n] = v;
      else (out.links[n] ||= {})[t] = v;
    }
    cursor = l.list_complete ? null : l.cursor;
  } while (cursor);
  return out;
}
