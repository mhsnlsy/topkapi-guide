// Owner admin page at /admin. Only the permanent owner link (cookie label 'kalici') can open it.
// It makes visitor links (the Worker holds LINK_SECRET) and shows the anonymous statistics. Nothing is stored here.
import {ADLAR} from './adlar.js';
const PAGE = `<!doctype html><html lang=tr><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content=noindex><title>Topkapı — yönetici</title>
<style>:root{--bg:#f6f1e7;--fg:#2b2620;--p:#fff;--line:#ddd3c0;--ac:#8a5a2b}@media(prefers-color-scheme:dark){:root{--bg:#1c1814;--fg:#efe7d8;--p:#2a2420;--line:#4a4036;--ac:#d9a066}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px system-ui,sans-serif}main{max-width:680px;margin:0 auto;padding:16px}h1{font-size:20px}h2{font-size:16px;margin:22px 0 8px}
section{background:var(--p);border:1px solid var(--line);border-radius:14px;padding:14px;margin-bottom:14px}textarea,select,input{width:100%;box-sizing:border-box;font:inherit;padding:8px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--fg)}
textarea{min-height:90px}button{font:inherit;padding:8px 14px;border:1px solid var(--line);border-radius:999px;background:var(--p);color:var(--fg);cursor:pointer}button.pri{background:var(--ac);color:#fff;border-color:var(--ac)}
.r{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px;align-items:center}label{display:block;margin-top:8px;font-size:13px;opacity:.8}.link{word-break:break-all;font-size:13px;padding:6px 0;border-bottom:1px solid var(--line)}
table{width:100%;border-collapse:collapse}td,th{padding:4px 6px;border-bottom:1px solid var(--line);text-align:left}td+td,th+th{text-align:center}.note{font-size:13px;opacity:.75;margin-top:8px}</style>
<main><h1>Topkapı — yönetici</h1>
<section><h2 style="margin-top:0">Ziyaretçi linki oluştur</h2>
<label for=n>İsimler (her satıra bir kişi; boş bırakırsan isimsiz tek link)</label><textarea id=n placeholder="Ayşe&#10;Mehmet"></textarea>
<label for=d>Geçerlilik</label><select id=d><option value=3>3 gün</option><option value=7>7 gün</option><option value=30>30 gün</option><option value=365>1 yıl</option><option value=0>Kalıcı (süresiz)</option></select>
<div class=r><button class=pri id=mk>Linkleri oluştur</button><button id=cp hidden>Hepsini kopyala</button></div><div id=out></div>
<p class=note>Süreli linkler sunucuda saklanmaz; oluşturduğun andan itibaren sayılır. Bir linki süresi dolmadan iptal edemezsin; herkesi birden çıkarmak için LINK_SECRET değiştirilir. Kalıcı linkler de bu şekilde iptal edilir, dikkatli paylaş.</p></section>
<section><h2 style="margin-top:0">İstatistik</h2><div id=st>Getiriliyor…</div><div class=r><button id=rf>Yenile</button></div></section>
<section><h2 style="margin-top:0">Kısayollar</h2><div class=r><a href="/"><button>3B model</button></a><a href="/dizin"><button>2B plan</button></a></div></section></main>
<script>const AD=__ADLAR__,H={'X-Tp-Admin-Req':'1','Content-Type':'application/json'},$=i=>document.getElementById(i);let ALL='';
$('mk').onclick=async()=>{const names=$('n').value.split('\\n').map(s=>s.trim()).filter(Boolean),days=Number($('d').value);$('mk').disabled=true;
try{const r=await fetch('/admin/api/link',{method:'POST',headers:H,body:JSON.stringify({names:names.length?names:[''],days})});if(!r.ok)throw 0;const j=await r.json(),o=$('out');o.textContent='';ALL='';
for(const x of j.links){const d=document.createElement('div');d.className='link';const u=location.origin+'/?k='+x.token,e=x.exp>4e10?'süresiz':new Date(x.exp*1000).toLocaleString('tr-TR',{dateStyle:'medium',timeStyle:'short'});
const b=document.createElement('b');b.textContent=(x.name||'(isimsiz)')+' — '+e;d.append(b,document.createElement('br'),document.createTextNode(u));const c=document.createElement('button');c.textContent='Kopyala';c.style.marginLeft='8px';c.onclick=()=>navigator.clipboard.writeText(u).then(()=>{c.textContent='Kopyalandı'});d.append(' ',c);o.append(d);ALL+=(x.name?x.name+'\\n':'')+u+'\\n\\n'}
$('cp').hidden=false}catch(e){$('out').textContent='Oluşturulamadı. Sayfayı yenile; oturum bitmiş olabilir.'}$('mk').disabled=false};
$('cp').onclick=()=>navigator.clipboard.writeText(ALL.trim()).then(()=>{$('cp').textContent='Kopyalandı';setTimeout(()=>$('cp').textContent='Hepsini kopyala',1500)});
const f=t=>t?new Date(t*1000).toLocaleString('tr-TR',{dateStyle:'short',timeStyle:'short'}):'-';
const T=(head,rows)=>{const t=document.createElement('table'),hr=t.insertRow();head.forEach(x=>{const c=document.createElement('th');c.textContent=x;hr.appendChild(c)});rows.forEach(r=>{const tr=t.insertRow();r.forEach(x=>{tr.insertCell().textContent=x})});return t};
const Hd=x=>{const e=document.createElement('h3');e.style.fontSize='14px';e.textContent=x;return e};
async function stats(){const o=$('st');try{const r=await fetch('/admin/api/stats',{headers:H});if(!r.ok)throw 0;const j=await r.json();if(!j.ok){o.textContent='Sayaç bağlı değil (KV).';return}
const L=Object.entries(j.links).sort((a,b)=>(b[1].t||0)-(a[1].t||0));o.textContent='';o.append(Hd('Linkler'),T(['İsim','Açılış','Okunan kart','Son'],L.length?L.map(([n,v])=>[n==='-'?'(isimsiz)':n,v.o||0,v.u||0,f(v.t)]):[['(henüz yok)','','','']]));
const cnt=j.cards,lst=(names,keep)=>Object.keys(names).filter(keep).map(k=>[names[k],cnt[k]||0]).sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0],'tr'));
const blk=(title,rows)=>{const top=rows.filter(x=>x[1]>0).slice(0,15);o.append(Hd(title+' — en çok okunan'),T(['Ad','Okunma'],top.length?top:[['(henüz okunan yok)','']]))};
blk('Yapı kartları',lst(AD.k,k=>/^B/.test(k)));blk('Avlu ve Harem anlatımları',lst(AD.k,k=>!/^B/.test(k)));blk('Anlatım bölümleri',lst(AD.s,()=>true))}catch(e){o.textContent='Alınamadı.'}}
$('rf').onclick=stats;stats();</script></html>`;
export const ADMIN = PAGE.replace('__ADLAR__', JSON.stringify(ADLAR));
