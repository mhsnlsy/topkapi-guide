// Linked encyclopedia + mind map, shared by the plan index and the 3D model.
(function(D){
const N=D.N,AL=D.A;
const dil=()=>{const l=document.documentElement.lang;return l==='tr'||l==='es'?l:'en'};
const S={en:{ac:'Encyclopedia',ara:'Search the encyclopedia',kap:'Close',geri:'← Back',hep:'All entries',har:'Mind map',bag:'Connections',git3:'Show in the 3D model',git2:'Show on the plan',madde:'Read the entry',yok:'Not found',ip:'Tap a circle to move through the map. Tap the centre (i) to read its entry.',fazla:n=>`+${n} more in the list`,bagla:'Connections in the encyclopedia →',say:n=>`${n} linked entries`,
 K:{place:'Places',building:'Buildings',person:'People and ranks',institution:'Institutions',concept:'Ideas and building types',event:'Events',object:'Objects'}},
es:{ac:'Enciclopedia',ara:'Buscar en la enciclopedia',kap:'Cerrar',geri:'← Atrás',hep:'Todas las entradas',har:'Mapa mental',bag:'Conexiones',git3:'Mostrar en el modelo 3D',git2:'Mostrar en el plano',madde:'Leer la entrada',yok:'No encontrado',ip:'Toca un círculo para moverte por el mapa. Toca el centro (i) para leer su entrada.',fazla:n=>`+${n} más en la lista`,bagla:'Conexiones en la enciclopedia →',say:n=>`${n} entradas enlazadas`,
 K:{place:'Lugares',building:'Edificios',person:'Personas y cargos',institution:'Instituciones',concept:'Ideas y tipos de edificio',event:'Acontecimientos',object:'Objetos'}},
tr:{ac:'Ansiklopedi',ara:'Ansiklopedide ara',kap:'Kapat',geri:'← Geri',hep:'Tüm maddeler',har:'Zihin haritası',bag:'Bağlantılar',git3:'3D modelde göster',git2:'Planda göster',madde:'Maddeyi oku',yok:'Bulunamadı',ip:'Haritada ilerlemek için bir daireye dokun. Ortadaki (i) daireye dokunursan maddesi açılır.',fazla:n=>`+${n} madde daha listede`,bagla:'Ansiklopedideki bağlantıları →',say:n=>`${n} bağlantılı madde`,
 K:{place:'Mekânlar',building:'Yapılar',person:'Kişiler ve makamlar',institution:'Kurumlar',concept:'Kavramlar ve yapı türleri',event:'Olaylar',object:'Eserler'}}};
const SIRA=['place','institution','person','concept','event','object','building'];
const RENK={place:'#2f7d6d',building:'#9c3d22',person:'#6a4c93',institution:'#2d6a9f',concept:'#8a6d1d',event:'#a33b5b',object:'#4d7c2f'};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const ad=(i,L)=>(N[i].n?N[i].tn+'. ':'')+N[i].t[L];
const kisa=(i,L)=>N[i].t[L].split(' (')[0].split(' “')[0];
const nz=s=>String(s).replace(/[İI]/g,'i').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i').replace(/’/g,"'");
const st=document.createElement('style');
st.textContent=`#ans{position:fixed;inset:0;z-index:80;background:var(--bg,var(--p,#f6f3ec));color:var(--ink,#1d232b);display:flex;flex-direction:column;font:15px/1.55 system-ui,sans-serif;text-align:left}
#ans[hidden]{display:none}#ans .bar{display:flex;gap:6px;flex-wrap:wrap;align-items:center;padding:calc(env(safe-area-inset-top,0px) + 8px) 12px 8px;border-bottom:1px solid var(--line,#ddd)}
#ans button,#ans input{font:inherit;color:inherit;background:transparent;border:1px solid var(--line,#ccc);border-radius:999px;padding:6px 12px}#ans button{cursor:pointer}#ans button:disabled{opacity:.4}
#ans .x{margin-left:auto}
@media(max-width:480px){#ans .bar button{padding:6px 9px;font-size:14px}}#ans .ic{flex:1;overflow:auto;padding:12px max(14px,calc(50% - 360px)) 40px}#ans input{width:100%;box-sizing:border-box}
#ans h3{font:700 22px/1.25 Georgia,serif;margin:4px 0}#ans h4{font-size:12px;letter-spacing:.08em;text-transform:uppercase;opacity:.65;margin:18px 0 6px}
#ans .tur{font-size:12.5px;opacity:.7}#ans .d{font-weight:600;color:var(--acc,#9c3d22)}#ans p{margin:8px 0}
#ans .cip{display:flex;flex-wrap:wrap;gap:6px}#ans .cip button{font-size:13px;padding:4px 10px;border-left:4px solid;text-align:left;max-width:100%}
#ans a.l{color:inherit;border-bottom:1px dotted var(--acc,#9c3d22);cursor:pointer;text-decoration:none}
#ans svg{display:block;width:100%;height:auto;max-height:72vh;touch-action:manipulation}#ans svg g{cursor:pointer}#ans svg text{font:11.5px system-ui;fill:currentColor;text-anchor:middle}
.ans-bag{display:block;margin:10px 0 2px;font:inherit;font-size:13px;color:inherit;background:transparent;border:1px solid var(--line,#ccc);border-radius:999px;padding:6px 12px;cursor:pointer}
#ansAc{white-space:nowrap}`;
document.head.appendChild(st);
const kutu=document.createElement('div');kutu.id='ans';kutu.hidden=true;kutu.setAttribute('role','dialog');kutu.setAttribute('aria-modal','true');document.body.appendChild(kutu);
['pointerdown','pointerup','click','wheel','keydown','touchstart','touchmove'].forEach(t=>kutu.addEventListener(t,e=>{if(t==='keydown'&&e.key==='Escape')kapat();e.stopPropagation()}));
let gecmis=[],simdi={v:'liste',i:null},sorgu='';
function ac(v,i){if(kutu.hidden){gecmis=[]}else gecmis.push(simdi);simdi={v:v||'liste',i:i||null};kutu.hidden=false;ciz()}
const kapat=()=>{kutu.hidden=true};
// turn known names inside a text into links (first mention only)
const RX={};
function bagli(s,L,kendi,gorulen){if(!RX[L]){const a=Object.keys(AL[L]).sort((x,y)=>y.length-x.length);RX[L]=new RegExp('(?<![\\p{L}\\p{N}])('+a.map(x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?![\\p{L}\\p{N}])','giu')}
 let o='',son=0,m;const re=RX[L];re.lastIndex=0;while((m=re.exec(s))){const j=AL[L][m[1].toLowerCase()];if(!j||j===kendi||gorulen.has(j))continue;gorulen.add(j);o+=esc(s.slice(son,m.index))+`<a class="l" tabindex="0" data-m="${j}">${esc(m[1])}</a>`;son=m.index+m[1].length}return o+esc(s.slice(son))}
const cip=(i,L)=>`<button data-m="${i}" style="border-left-color:${RENK[N[i].k]}">${esc(ad(i,L))}</button>`;
function harita(i,L){const g=N[i].g,kom=g.slice(0,12),W=360,H=360,cx=180,cy=180;
 const etiket=(t,x,y)=>{const w=t.split(' '),st=[''];w.forEach(k=>{const l=st[st.length-1];if(l&&(l+' '+k).length>14)st.push(k);else st[st.length-1]=l?l+' '+k:k});if(st.length>2){st.length=2;st[1]+='…'}return `<text x="${x}" y="${y}">${st.map((s,n)=>`<tspan x="${x}" dy="${n?12:0}">${esc(s)}</tspan>`).join('')}</text>`};
 let cizgi='',dugum='';const P=kom.map((j,k)=>{const a=-Math.PI/2+k*2*Math.PI/kom.length,r=kom.length>7?(k%2?92:138):118;return[j,cx+r*Math.cos(a),cy+r*Math.sin(a)]});
 P.forEach(([j,x,y])=>{cizgi+=`<line x1="${cx}" y1="${cy}" x2="${x}" y2="${y}" stroke="currentColor" stroke-opacity=".25"/>`});
 // links among the neighbours themselves
 P.forEach(([a,x,y],k)=>P.slice(k+1).forEach(([b,u,v])=>{if(N[a].g.includes(b))cizgi+=`<line x1="${x}" y1="${y}" x2="${u}" y2="${v}" stroke="currentColor" stroke-opacity=".1"/>`}));
 P.forEach(([j,x,y])=>{dugum+=`<g data-h="${j}" tabindex="0" role="button" aria-label="${esc(ad(j,L))}"><circle cx="${x}" cy="${y}" r="11" fill="${RENK[N[j].k]}"/>${etiket(kisa(j,L),x,y+23)}</g>`});
 dugum+=`<g data-m="${i}" tabindex="0" role="button" style="cursor:pointer"><circle cx="${cx}" cy="${cy}" r="26" fill="none" stroke="currentColor" stroke-width="1.5" stroke-dasharray="3 3" opacity=".6"><animate attributeName="r" values="23;28;23" dur="2.4s" repeatCount="indefinite"/></circle><circle cx="${cx}" cy="${cy}" r="19" fill="${RENK[N[i].k]}" stroke="currentColor" stroke-width="2"/><text x="${cx}" y="${cy+6}" text-anchor="middle" font-size="17" font-weight="700" fill="#fff" stroke="#000" stroke-width=".6" paint-order="stroke" pointer-events="none">i</text>${etiket(kisa(i,L),cx,cy+33)}</g>`;
 return `<svg viewBox="-12 6 ${W+24} ${H}">${cizgi}${dugum}</svg>`+(g.length>kom.length?`<p class="tur">${S[L].fazla(g.length-kom.length)}</p>`:'')}
const gruplu=(ids,L)=>SIRA.map(k=>{const a=ids.filter(i=>N[i].k===k);if(!a.length)return'';if(k==='building')a.sort((x,y)=>N[x].tn-N[y].tn);else a.sort((x,y)=>ad(x,L).localeCompare(ad(y,L),L));return `<h4>${S[L].K[k]}</h4><div class="cip">${a.map(i=>cip(i,L)).join('')}</div>`}).join('');
function liste(L){const q=nz(sorgu).trim().split(/\s+/).filter(Boolean);
 const ids=Object.keys(N).filter(i=>{if(!q.length)return true;const m=nz(ad(i,L)+' '+N[i].t.en+' '+N[i].t.tr+' '+(N[i].t.es||'')+' '+N[i].x[L].join(' '));return q.every(w=>m.includes(w))});
 return ids.length?gruplu(ids,L):`<p>${S[L].yok}</p>`}
function ciz(){const L=dil(),T=S[L],{v,i}=simdi;
 let h=`<div class="bar"><button data-b="geri" ${gecmis.length?'':'disabled'}>${T.geri}</button><button data-b="liste">${T.hep}</button><button data-b="harita">${T.har}</button><button class="x" data-b="kapat">✕ ${T.kap}</button></div><div class="ic">`;
 if(v==='liste')h+=`<h3>${T.ac}</h3><input type="search" placeholder="${T.ara}" aria-label="${T.ara}" value="${esc(sorgu)}"><div id="ansL">${liste(L)}</div>`;
 else if(v==='harita')h+=`<h3>${esc(ad(i,L))}</h3><div class="tur">${T.say(N[i].g.length)} · ${T.ip}</div>${harita(i,L)}<p><button data-m="${i}">${T.madde}</button></p>${gruplu(N[i].g,L)}`;
 else{const n=N[i],gor=new Set();h+=`<div class="tur">${T.K[n.k]}</div><h3>${esc(ad(i,L))}</h3>`+(n.d[L]?`<p class="d">${bagli(n.d[L],L,i,gor)}</p>`:'')+n.x[L].map(p=>`<p>${bagli(p,L,i,gor)}</p>`).join('');
  if(n.n&&window.tpGit)h+=`<p><button data-git="${n.n}">${window.tpGit3?T.git3:T.git2}</button></p>`;
  h+=`<h4>${T.har}</h4>${harita(i,L)}<h3>${T.bag}</h3>${gruplu(n.g,L)}`}
 kutu.setAttribute('aria-label',T.ac);kutu.innerHTML=h+'</div>';
 const inp=kutu.querySelector('input');if(inp)inp.oninput=()=>{sorgu=inp.value;kutu.querySelector('#ansL').innerHTML=liste(L)}}
const merkez=()=>simdi.i||'saray';
kutu.addEventListener('click',e=>{const b=e.target.closest('[data-b],[data-m],[data-h],[data-git]');if(!b)return;const d=b.dataset;
 if(d.b==='kapat')return kapat();if(d.b==='geri'){simdi=gecmis.pop()||simdi;return ciz()}if(d.b==='liste')return ac('liste');if(d.b==='harita')return ac('harita',merkez());
 if(d.git){kapat();window.tpGit(+d.git);return}if(d.h)return ac('harita',d.h);if(d.m)ac('madde',d.m)});
kutu.addEventListener('keydown',e=>{if(e.key==='Enter'){const b=e.target.closest('a.l,svg g');if(b)b.dispatchEvent(new MouseEvent('click',{bubbles:true}))}});
// open button
const btn=document.createElement('button');btn.id='ansAc';btn.type='button';btn.onclick=e=>{e.stopPropagation();ac('liste')};
const yer=document.getElementById('dil');
const yaz=()=>{btn.textContent=S[dil()].ac;if(!kutu.hidden)ciz()};
// "connections" button at the end of the open card
const BUL={};['en','tr','es'].forEach(L=>Object.keys(N).forEach(i=>{const t=N[i].t[L];if(!N[i].n)BUL[t]=BUL[t]||i}));
const bul=t=>{const m=t.match(/^(\d+)\.\s*/);if(m&&N['b'+m[1]])return'b'+m[1];const s=t.replace(/^\d+\.\s*/,'');return BUL[s]||AL[dil()][s.toLowerCase()]||AL[dil()][s.split(' (')[0].toLowerCase()]};
function tara(){for(const id of['panel','detay','entp']){const k=document.getElementById(id);if(!k||k.hidden)continue;
 const bas=k.querySelector('h1,h3,h4');const no=id!=='entp'&&window.tpSecili&&window.tpSecili();const i=bas&&(no&&N['b'+no]?'b'+no:bul(bas.textContent.trim()));let b=k.querySelector(':scope .ans-bag');
 if(!i){if(b)b.remove();continue}if(b&&b.dataset.i===i&&b.dataset.l===dil())continue;if(b)b.remove();
 b=document.createElement('button');b.type='button';b.className='ans-bag';b.dataset.i=i;b.dataset.l=dil();b.textContent=S[dil()].bagla.replace(' →','')+' ('+N[i].g.length+') →';b.onclick=e=>{e.stopPropagation();const p=document.getElementById('entp');if(p)p.hidden=true;ac('madde',i)};
 k.appendChild(b)}}
// #entp closes itself on outside clicks: keep it from reacting to clicks inside the overlay
let bekle=0;new MutationObserver(()=>{if(!bekle)bekle=setTimeout(()=>{bekle=0;tara()},80)}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden']});
new MutationObserver(()=>{yaz();tara()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
window.tpAns={ac,kapat,N,dugme:btn};
window.tpAnsAra=L=>Object.keys(N).filter(i=>!N[i].n&&!N[i].kart).map(i=>({i,t:N[i].t[L],alt:N[i].t.en+' '+N[i].t.tr+' '+(N[i].t.es||''),k:S[L].ac,x:N[i].x[L],n:null,go:()=>ac('madde',i)}));
if(window.tpAnsYer)window.tpAnsYer(btn);else if(yer)yer.before(btn);
yaz();tara();
})
