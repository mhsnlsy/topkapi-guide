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

// Read-only statistics page. It holds no data itself: it reads the admin proof from the #fragment (never sent to the server) and calls /__stats on the same origin.
export const PANEL = `<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content=noindex><title>İstatistik</title>
<style>body{font:15px system-ui;margin:16px;max-width:560px}table{width:100%;border-collapse:collapse;margin:6px 0 16px}td,th{padding:4px 6px;border-bottom:1px solid #ddd}th{text-align:left}td+td,th+th{text-align:center}</style>
<h3>Topkapı — istatistik</h3><div id=o>Getiriliyor…</div>
<script>(async()=>{const o=document.getElementById('o'),h=location.hash.slice(1);history.replaceState(null,'',location.pathname);
try{const r=await fetch('/__stats',{headers:{'X-Tp-Admin':h}});if(!r.ok)throw 0;const j=await r.json();if(!j.ok){o.textContent='Sayaç bağlı değil (KV).';return}
const f=t=>t?new Date(t*1000).toLocaleString('tr-TR',{dateStyle:'short',timeStyle:'short'}):'-',L=Object.entries(j.links).sort((a,b)=>(b[1].t||0)-(a[1].t||0)),C=Object.entries(j.cards).sort((a,b)=>b[1]-a[1]).slice(0,20);
const T=(head,rows)=>{const t=document.createElement('table'),hr=t.insertRow();head.forEach(x=>{const c=document.createElement('th');c.textContent=x;hr.appendChild(c)});rows.forEach(r=>{const tr=t.insertRow();r.forEach(x=>{tr.insertCell().textContent=x})});return t};
o.textContent='';const a=document.createElement('b');a.textContent='Linkler';o.append(a,T(['İsim','Açılış','Okunan kart','Son'],L.map(([n,v])=>[n,v.o||0,v.u||0,f(v.t)])));
const b=document.createElement('b');b.textContent='En çok okunan bölümler';o.append(b,T(['Bölüm','Okunma'],C.map(([n,v])=>[n,v])))}catch(e){o.textContent='Alınamadı. Süre dolmuş olabilir; admin sayfasından yeniden açın.'}})()</script>`;
