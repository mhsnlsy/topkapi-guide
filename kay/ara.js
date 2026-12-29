// Full-text search shared by both pages. araKur(input, getLang, getItems): items = [{t:title,k:kind,x:[texts],n:number|null,go(input)}]
function araKur(inp,dil,ogeler){
const nz=s=>String(s).replace(/<[^>]*>/g,' ').replace(/[İI]/g,'i').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i').replace(/[’]/g,"'");
const st=document.createElement('style');st.textContent='#sonuc{position:fixed;z-index:70;box-sizing:border-box;overflow:auto;background:var(--p,var(--k));color:var(--ink);border:1px solid var(--line);border-radius:14px;box-shadow:0 8px 28px rgba(0,0,0,.28);padding:6px;font-size:13px;line-height:1.4;text-align:left}#sonuc[hidden]{display:none}#sonuc button{display:block;width:100%;text-align:left;background:none;border:0;border-bottom:1px solid var(--line);border-radius:0;padding:8px;color:inherit;cursor:pointer;font:inherit}#sonuc button:hover,#sonuc button:focus{background:rgba(128,128,128,.15)}#sonuc small{display:block;opacity:.7}#sonuc mark{background:rgba(214,160,40,.4);color:inherit}#sonuc .say{padding:4px 8px;opacity:.7}';document.head.appendChild(st);
const box=document.createElement('div');box.id='sonuc';box.hidden=true;document.body.appendChild(box);
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
// folded text with a map back to the original positions, so the snippet highlights the right letters
const parca=(s,w)=>{s=String(s).replace(/<[^>]*>/g,' ');let f='',m=[];for(let i=0;i<s.length;i++){const c=nz(s[i]);for(const h of c){f+=h;m.push(i)}}
 const i=f.indexOf(w);if(i<0)return null;const a=m[i],b=m[i+w.length-1]+1,x=Math.max(0,a-40),y=Math.min(s.length,b+60);return(x?'…':'')+esc(s.slice(x,a))+'<mark>'+esc(s.slice(a,b))+'</mark>'+esc(s.slice(b,y))+(y<s.length?'…':'')};
function bul(q){const Q=nz(q).trim();if(!Q)return[];const no=/^\d+$/.test(Q);if(!no&&Q.length<2)return[];const W=Q.split(/\s+/);
 // rank: the title itself, whole words in the title, words in other names or synonyms, parts of words, then the text
 const kok=W.map(w=>w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')),tam=kok.map(w=>new RegExp('(^|[^a-z0-9])'+w+'([^a-z0-9]|$)')),bas=kok.map(w=>new RegExp('(^|[^a-z0-9])'+w)),hep=(R,s)=>R.every(r=>r.test(s)),yal=s=>s.replace(/^\d+\. /,'').replace(/^(the|el|la|los|las) /,'').replace(/ \(.*$/,'').trim(),Y=yal(Q);
 return ogeler().map(o=>{if(no)return String(o.n)===Q?[0,o]:null;const t=nz(o.t),ad=t+' '+nz(o.alt||'')+' '+nz(o.ek||''),met=nz(o.x.join(' '));
 if(Q.length<3){return hep(tam,t)?[1,o]:hep(tam,ad)?[2,o]:hep(bas,t)?[3,o]:hep(tam,met)?[6,o]:null}
 const h=ad+' '+met;if(!W.every(w=>h.includes(w)))return null;return[yal(t)===Y?0:hep(tam,t)?1:hep(tam,ad)?2:hep(bas,t)?3:hep(bas,ad)?4:W.every(w=>ad.includes(w))?5:6,o]}).filter(Boolean).map((a,i)=>[a[0],i,a[1]]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(a=>a[2])}
function yer(){const r=inp.getBoundingClientRect(),w=Math.min(420,innerWidth-16);box.style.width=w+'px';box.style.left=Math.max(8,Math.min(r.left,innerWidth-w-8))+'px';box.style.top=(r.bottom+6)+'px';box.style.maxHeight=Math.max(160,innerHeight-r.bottom-18)+'px'}
const kapat=()=>{box.hidden=true};
function ciz(){const q=inp.value.trim(),L=dil(),R=bul(q),W=nz(q).split(/\s+/);if(!q||(q.length<2&&!/^\d+$/.test(q)))return kapat();
 box.innerHTML='<div class="say" role="status">'+(R.length?(L==='en'?R.length+' result'+(R.length>1?'s':''):R.length+' sonuç'):(L==='en'?'Not found':'Bulunamadı'))+'</div>';
 R.forEach(o=>{let p=null;if(!/^\d+$/.test(q))for(const x of o.x){for(const w of W){p=parca(x,w);if(p)break}if(p)break}
  const b=document.createElement('button');b.type='button';b.innerHTML='<b>'+esc(o.t)+'</b><small>'+(o.yer?'📍 ':'')+esc(o.k)+'</small>'+(p?'<span>'+p+'</span>':'');b.onclick=e=>{e.stopPropagation();kapat();inp.blur();o.go(inp)};box.appendChild(b)});
 const e=document.getElementById("entp");if(e)e.hidden=true;box.hidden=false;box.scrollTop=0;yer()}
inp.setAttribute('autocomplete','off');
inp.addEventListener('input',ciz);inp.addEventListener('focus',ciz);
inp.addEventListener('keydown',e=>{if(e.key==='Escape')kapat();if(e.key==='Enter'){ciz();const b=box.querySelector('button');if(b)b.click()}});
document.addEventListener('pointerdown',e=>{if(e.target!==inp&&!box.contains(e.target))kapat()},true);
addEventListener('resize',()=>{if(!box.hidden)yer()});
return{kapat,ciz}}
// shared entries: introductions and name cards
function araOrtak(L,intro,E,ac,kart){const en=L==='en',o=[];
 intro.forEach(([k,g])=>g.s.forEach(([h,t],ix)=>o.push({bol:k,ix,t:g.t+' · '+h,k:en?'Introduction':'Tanıtım',x:[t],n:null,go:()=>ac(k,h)})));
 Object.entries(E).forEach(([k,v])=>{const d=v[L];o.push({kart:k,t:d.t,alt:v.a[L].join(' '),k:en?'Information card':'Bilgi kartı',x:[d.r,d.s,d.e,d.p],n:null,go:i=>kart(k,i)})});
 return o}
