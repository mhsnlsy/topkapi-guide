// Narration player (prerecorded English and Spanish audio; the file list for each language is its own manifest). A "Listen" button on every card that has a file,
// a floating button with the whole list, and a player bar that keeps playing while you look around.
(function(M0,SIRA,YER,MES){
if(!M0||!Object.keys(M0).length)return;
MES=MES||{};let M=M0;
const HIZ=[0.9,1,1.2,1.3,1.5,2],au=new Audio();au.preload='none';let hiz=1,aktif=null,kuyruk=[],hata=false,rk=false,metin=true,isaretli=null,sonMetin=null,zorla=null,sonKart=false,acik=true;
let P={};try{P=JSON.parse(localStorage.getItem('tpDinle')||'{}')}catch(e){}
try{const v=+localStorage.getItem('tpHiz');if(HIZ.includes(v))hiz=v;metin=localStorage.getItem('tpMetin')!=='0'}catch(e){}
const lg=()=>{const l=document.documentElement.lang;return l==='tr'?'tr':l==='es'?'es':'en'};
const tr=()=>lg()==='tr',t3=(t,e,s)=>{const l=lg();return l==='tr'?t:l==='es'?s:e};
// the Spanish text/title of a card (keys stay the English headings in every language)
const gos=(k,l)=>{const y=YER[k];return l==='es'&&y&&y.es?y.es:null};
const dkey=k=>{const e=gos(k,lg());if(!e)return k;const p=k.split('|');return p[0]==='I'?'I|'+e.g+'|'+e.t:p[0]+'|'+e.t};
let ANAHTAR=[],KF={},LK={},cur='';
function setLang(){const l=lg();if(l===cur)return;cur=l;if(typeof aktif!=='undefined'&&aktif){au.pause();aktif=null}
 M=l==='es'?MES:M0;ANAHTAR=SIRA.filter(k=>M[k]).concat(Object.keys(M).filter(k=>!SIRA.includes(k)));KF={};ANAHTAR.forEach(k=>{KF[M[k]]=KF[M[k]]||k});LK={};ANAHTAR.forEach(k=>{LK[dkey(k)]=k});kuyruk=[]}
const baslik=k=>{const e=gos(k,lg());if(e)return e.t;const p=k.split('|');return p[0]==='I'?p[2]:p[1]};
const grupD=k=>{const e=gos(k,lg());return e&&k[0]==='I'?e.g:grup(k)};
const grup=k=>{const p=k.split('|');return p[0]==='I'?p[1]:p[0]};
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
const st=document.createElement('style');
st.textContent=`.ses{display:flex;gap:6px;align-items:center;margin:6px 0 10px;flex-wrap:wrap}
.ses button,.ses select,#sesBar button,#sesBar select{font:inherit;font-size:13px;padding:6px 11px;border-radius:999px;border:1px solid var(--line);background:transparent;color:inherit;cursor:pointer}
.ses button.bitti{background:transparent;color:inherit;border-color:#3f9a63}
.ses button,#sesAna,#sesBar .oy{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:600}.ses button{font-size:14px;padding:9px 18px}
#sesBar option,.ses option{color:#000}
#panel.mini>.ses.bas{display:flex!important;margin:8px 0 0}
#sesAna{position:fixed;z-index:55;right:max(12px,env(safe-area-inset-right,0px));font:600 14px system-ui,sans-serif;padding:11px 17px;border-radius:999px;border:1px solid;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.3)}
#sesBar,#sesListe{position:fixed;z-index:56;box-sizing:border-box;right:max(8px,env(safe-area-inset-right,0px));width:min(380px,calc(100vw - 16px));background:var(--k,var(--p));color:var(--ink);border:1px solid var(--line);border-radius:16px;box-shadow:0 8px 28px rgba(0,0,0,.3);font:13.5px/1.4 system-ui,sans-serif;text-align:left}
#sesBar{padding:9px 10px}#sesBar .ad{display:block;width:100%;text-align:left;border:0;border-radius:8px;margin:0 0 7px;padding:0 2px}#sesBar .ad span{display:block;font-weight:600;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}#sesBar .ad[aria-expanded=true] span{white-space:normal}#sesBar.kucuk .ad{flex:1;min-width:0;margin:0}#sesBar.kucuk .x{margin-left:0}#sesBar .al button{flex:none}#sesBar.kucuk .al .ad{flex:1}#sesBar .alt{margin-top:6px;justify-content:space-between}
#sesBar .mt{max-height:38vh;overflow:auto;margin-top:8px;border-top:1px solid var(--line);padding:0 4px;overscroll-behavior:contain}@media (max-width:699px){#sesBar .mt{max-height:28vh}}#sesBar .mt p{margin:8px 0;font-size:14px;line-height:1.55}
#sesBar{-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}#sesBar .al{display:flex;gap:6px;align-items:center}#sesBar .x{margin-left:auto}#sesBar button:disabled{opacity:.4}
#sesListe{z-index:57;-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);overflow:auto;padding:0 8px 8px}#sesListe .ust{position:sticky;top:0;background:inherit;display:flex;justify-content:space-between;align-items:center;gap:8px;padding:10px 4px 6px;background:var(--k,var(--p))}
#sesListe h4{margin:12px 4px 2px;font-size:11.5px;text-transform:uppercase;letter-spacing:.07em;opacity:.65}
#sesListe button{font:inherit;color:inherit;background:transparent;border:0;cursor:pointer;display:block;width:100%;text-align:left;padding:8px 6px;border-bottom:1px solid var(--line)}
#sesListe .ust button{width:auto;border:1px solid var(--line);border-radius:999px;padding:5px 11px}#sesListe button[aria-current=true]{color:var(--acc);font-weight:700}
#sesBar[hidden],#sesListe[hidden],#sesAna[hidden]{display:none}`;
document.head.appendChild(st);
const yap=(t,i)=>{const e=document.createElement(t);e.id=i;document.body.appendChild(e);return e};
const ana=yap('button','sesAna'),bar=yap('div','sesBar'),liste=yap('div','sesListe');ana.type='button';bar.hidden=liste.hidden=true;
liste.setAttribute('role','dialog');
['pointerdown','click','wheel','touchstart','touchmove'].forEach(t=>[bar,liste,ana].forEach(e=>e.addEventListener(t,x=>x.stopPropagation())));
// 3D page: under the toolbar; plan index: bottom corner
const ust=document.getElementById('top');
const alt=()=>{const g=document.getElementById('gez');return Math.max(ust.getBoundingClientRect().bottom,g&&innerWidth<=900&&g.getClientRects().length?g.getBoundingClientRect().bottom:0)};
function yerlestir(){for(const e of[ana,bar,liste]){if(ust){e.style.top=Math.round(alt()+8)+'px';e.style.bottom='auto'}else{e.style.bottom='calc(12px + env(safe-area-inset-bottom,0px))';e.style.top='auto'}}
 liste.style.maxHeight=Math.max(220,innerHeight-(ust?alt()+20:24))+'px';kacin()}
// the floating "Audio guide" badge must never sit on top of the e-book panel: move it beside the panel, or hide it when there is no room
function kacin(){const bib=document.getElementById('ebPop');ana.style.right='';ana.style.visibility='';
 if(!ust||!bib||bib.hidden||!bib.getClientRects().length)return;
 const w=bib.getBoundingClientRect(),r=Math.round(innerWidth-w.left+10),p=document.getElementById('panel'),
  pr=p&&p.getClientRects().length&&getComputedStyle(p).visibility!=='hidden'?p.getBoundingClientRect().right:0;
 ana.style.right=r+'px';ana.style.visibility=innerWidth-r-ana.offsetWidth<pr+8?'hidden':''}
{const b=document.getElementById('ebPop');if(b&&window.MutationObserver)new MutationObserver(()=>{kacin()}).observe(b,{attributes:true,attributeFilter:['hidden','style','class']})}
if(ust&&window.ResizeObserver)new ResizeObserver(yerlestir).observe(ust);else document.body.style.paddingBottom='72px';
addEventListener('resize',yerlestir);
function hizSec(){const s=document.createElement('select');s.setAttribute('aria-label',t3('Oynatma hızı','Playback speed','Velocidad de reproducción'));HIZ.forEach(v=>s.add(new Option(v+'×',v,false,v===hiz)));
 s.onchange=()=>{hiz=+s.value;au.defaultPlaybackRate=au.playbackRate=hiz;try{localStorage.setItem('tpHiz',hiz)}catch(e){}document.querySelectorAll('.ses select,#sesBar select').forEach(x=>x.value=hiz)};return s}
// listening progress: >=10 s heard -> "Resume m:ss"; >=90 % heard -> "Listened"
const kay=()=>{try{localStorage.setItem('tpDinle',JSON.stringify(P))}catch(e){}};
const dk=s=>{s=Math.floor(s);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
const devam=f=>{const e=P[f];return e&&!e.k&&e.p>=10?e.p:0};
let sonKay=0;
function ilerle(zorla_){if(!aktif||au.readyState<1)return;const p=au.currentTime,d=au.duration;if(!(p>0))return;const e=P[aktif]||(P[aktif]={p:0,d:0,k:0});
 if(isFinite(d)&&d>0){e.d=d;if(p>=.9*d&&!e.k){e.k=1;kay()}}
 if(zorla_||au.paused||Math.abs(p-sonKay)>=2){e.p=p;sonKay=p;kay()}}
function cal(f){if(aktif===f&&!au.paused)return au.pause();
 if(aktif!==f||hata){ilerle(true);aktif=f;hata=false;au.src='audio/'+f;sonKay=0;const b0=devam(f);if(b0)au.addEventListener('loadedmetadata',()=>{au.currentTime=b0},{once:true});const RL=rotaListe(),x=RL&&RL.find(x=>x.f===f);
  if(x){rk=true;kuyruk=RL.map(x=>x.f);const R=window.tpRota;if(R.at()!==x.i)setTimeout(()=>R.goto(x.i,false),0)}
  else{rk=false;const qe=document.querySelector('#panel [data-sesq]'),qq=qe?qe.dataset.sesq.split('~').map(k=>M[k]).filter(Boolean):[];if(qq.includes(f))kuyruk=qq;else{const g=grup(KF[f]);kuyruk=ANAHTAR.filter(k=>grup(k)===g).map(k=>M[k])}}}
 au.defaultPlaybackRate=au.playbackRate=hiz;au.play().catch(()=>{hata=true;yenile()});yenile()}
// Route mode: while a suggested route (e.g. the Four-Hour Tour) runs, the player follows the route's stops in route order, and the route bar follows the player
const rotaR=()=>{const R=window.tpRota;return R&&R.route?R.route():null};
const stopKeys=st=>{const m=/^c:(.+)$/.exec(st);if(m)return ANAHTAR.filter(k=>YER[k]&&YER[k].c===m[1]);const f=ANAHTAR.filter(k=>k[0]==='B'&&YER[k]&&YER[k].n.length===1&&YER[k].n[0]===st);return f.length?[f[f.length-1]]:[]};
const stopKey=st=>stopKeys(st)[0];
function rotaListe(){const r=rotaR();if(!r)return null;const L=[];r.stops.forEach((st,i)=>stopKeys(st).forEach(k=>L.push({i,f:M[k],k})));return L.length?L:null}
const git=f=>{const RL=rk&&rotaListe(),x=RL&&RL.find(x=>x.f===f),R=window.tpRota;if(x&&R.goto&&R.at()!==x.i)R.goto(x.i,true);else cal(f)};
const adim=n=>{const f=kuyruk[kuyruk.indexOf(aktif)+n];if(f)git(f)};
function durdur(){au.pause();aktif=null;yenile()}
const etiket=f=>{if(f===aktif&&!au.paused)return t3('❚❚ Duraklat','❚❚ Pause','❚❚ Pausar');const e=P[f];
 if(e&&e.k)return t3('✓ Dinlendi','✓ Listened','✓ Escuchado');if(e&&e.p>=10)return t3('▶ Devam et ','▶ Resume ','▶ Reanudar ')+dk(e.p);return t3('▶ Dinle','▶ Listen','▶ Escuchar')};
const bitti=f=>{const e=P[f];return!!(e&&e.k&&!(f===aktif&&!au.paused))};
// mark the place being narrated on the model / plan
function isaretle(){if(aktif===isaretli)return;isaretli=aktif;if(window.tpVurgu)window.tpVurgu(aktif?(YER[KF[aktif]]||{n:[]}).n:[])}
// is the narrated text already readable in an open card? then the player stays small
function kartta(){return[...document.querySelectorAll('.ses button')].some(b=>{if(b.dataset.f!==aktif||b.closest('.mini')||!b.getClientRects().length)return false;
 const r=(b.closest('#panel,#detay,#entp')||b).getBoundingClientRect();return r.bottom>0&&r.top<innerHeight})}
function yenile(){setLang();isaretle();document.querySelectorAll('.ses button').forEach(b=>{b.textContent='🎧 '+etiket(b.dataset.f);b.classList.toggle('bitti',bitti(b.dataset.f))});
 ana.textContent=t3('🎧 Sesli rehber','🎧 Audio guide','🎧 Audioguía');ana.hidden=true;/* the floating badge was removed at the owner's request; narration starts from the Listen buttons on cards and the route bar */bar.hidden=!aktif||!liste.hidden;
 if(aktif){const i=kuyruk.indexOf(aktif),k=KF[aktif];
  const eski=bar.querySelector('.mt'),kaydir=eski&&sonMetin===aktif?eski.scrollTop:0;if(sonMetin!==aktif)zorla=null;sonMetin=aktif;
  const kart=kartta();if(kart!==sonKart)zorla=null;sonKart=kart;acik=zorla!==null?zorla:metin&&!kart;
  const ad=hata?t3('Ses yüklenemedi','Audio unavailable','Audio no disponible'):esc((k[0]==='I'&&acik?grupD(k).split(':')[0]+' · ':'')+baslik(k));
  const baslikD=`<button class="ad" data-a="mt" aria-expanded="${acik}"><span role="status">${ad}</span></button>`;
  const oy=`<button data-a="oy" class="oy">${au.paused?'▶':'❚❚'}</button>`,kapat=`<button data-a="x" class="x" aria-label="${t3('Kapat','Close','Cerrar')}">✕</button>`;
  const katla=`<button data-a="mt" class="katla">${acik?t3('▴ Küçült','▴ Collapse','▴ Contraer'):t3('▾ Metin','▾ Text','▾ Texto')}</button>`;
  bar.classList.toggle('kucuk',!acik);
  bar.innerHTML=!acik?`<div class="al">${oy}${baslikD}${katla}${kapat}</div>`
   :`${baslikD}<div class="al"><button data-a="on" aria-label="${t3('Önceki','Previous','Anterior')}" ${i<1?'disabled':''}>⏮</button>${oy}<button data-a="so" aria-label="${t3('Sonraki','Next','Siguiente')}" ${i<0||i>=kuyruk.length-1?'disabled':''}>⏭</button><button data-a="li">☰ ${t3('Bölümler','Chapters','Capítulos')}</button>${kapat}</div><div class="al alt">${katla}</div>`;
  if(acik){const d=document.createElement('div');d.className='mt';d.lang=lg();d.innerHTML=(()=>{const y=YER[k],e=gos(k,lg());return y?(e?e.x:y.x):[]})().map(p=>'<p>'+esc(p.replace(/<[^>]*>/g,''))+'</p>').join('');bar.appendChild(d);d.scrollTop=kaydir;
   bar.querySelector('.alt').prepend(hizSec())}
  bar.querySelector('.oy').setAttribute('aria-label',au.paused?t3('Oynat','Play','Reproducir'):t3('Duraklat','Pause','Pausar'))}
 yerlestir()}
function listeAc(){setLang();let h=`<div class="ust"><b>${t3('Sesli anlatım (İngilizce)','Audio guide','Audioguía (español)')}</b><button data-a="kapat">✕ ${t3('Kapat','Close','Cerrar')}</button></div><p style="margin:2px 4px 4px;font-size:12px;opacity:.75">${t3('✓ dinlendi · ↻ kaldığın yerden devam','✓ listened · ↻ resume where you left off','✓ escuchado · ↻ continuar donde lo dejaste')}</p>`,son=null;
 const RL=rotaListe(),rr=RL&&rotaR();
 if(rr){h=`<div class="ust"><b>${t3('Tur durakları','Tour stops','Paradas del recorrido')}</b><button data-a="kapat">✕ ${t3('Kapat','Close','Cerrar')}</button></div><p style="margin:2px 4px 4px;font-size:12px;opacity:.75">${t3('✓ dinlendi · ↻ kaldığın yerden devam','✓ listened · ↻ resume where you left off','✓ escuchado · ↻ continuar donde lo dejaste')}</p>`;let bg=-1;
  RL.forEach(x=>{const b=rr.blocks&&rr.blocks.filter(b=>b[0]<=x.i).pop();if(b&&b[0]!==bg){bg=b[0];h+=`<h4>${esc(b[lg()==='tr'?2:lg()==='es'?3:1])}</h4>`}
   const e=P[x.f],mk=e&&e.k?'✓':e&&e.p>=10?'↻':'▶';h+=`<button data-f="${x.f}" aria-current="${x.f===aktif}">${mk} ${esc(baslik(x.k))}${e&&!e.k&&e.p>=10?' · '+dk(e.p):''}</button>`});
  liste.innerHTML=h;liste.hidden=false;yenile();liste.scrollTop=0;return}
 const no=k=>{const N=window.tpAns&&window.tpAns.N,i=N&&Object.keys(N).find(i=>N[i].n&&N[i].t.en===k.slice(2));return i?N[i].tn:999};
 const S=ANAHTAR.filter(k=>k[0]==='I').concat(ANAHTAR.filter(k=>k[0]==='B').sort((a,b)=>no(a)-no(b)),ANAHTAR.filter(k=>k[0]==='E'));
 S.forEach(k=>{const g=grup(k);if(g!==son){son=g;h+=`<h4>${esc(g==='B'?t3('Yapılar','Buildings','Edificios'):g==='E'?t3('Kişiler ve kavramlar','People and terms','Personas y términos'):grupD(k))}</h4>`}
  const e=P[M[k]],mk=e&&e.k?'✓':e&&e.p>=10?'↻':'▶';h+=`<button data-f="${M[k]}" aria-current="${M[k]===aktif}">${mk} ${esc(baslik(k))}${e&&!e.k&&e.p>=10?' · '+dk(e.p):''}</button>`});
 liste.innerHTML=h;liste.hidden=false;yenile();liste.scrollTop=0}
ana.onclick=listeAc;
liste.onclick=e=>{e.stopPropagation();const b=e.target.closest('button');if(!b)return;liste.hidden=true;if(b.dataset.f){if(b.dataset.f===aktif&&!au.paused)return yenile();cal(b.dataset.f)}else yenile()};
bar.onclick=e=>{e.stopPropagation();const b=e.target.closest('button[data-a]')||(!e.target.closest('select,.mt,button,label')&&bar.querySelector('[data-a=mt]'));if(!b)return;({on:()=>adim(-1),so:()=>adim(1),oy:()=>cal(aktif),li:listeAc,x:durdur,mt:()=>{if(sonKart)zorla=!acik;else{metin=!acik;zorla=null;try{localStorage.setItem('tpMetin',metin?'1':'0')}catch(e){}}yenile()}})[b.dataset.a]()};
au.onplay=yenile;au.onpause=()=>{ilerle(true);yenile()};au.ontimeupdate=()=>ilerle();au.onended=()=>{if(aktif){const e=P[aktif]||(P[aktif]={p:0,d:0,k:0});e.k=1;e.p=isFinite(au.duration)?au.duration:e.p;kay()}const f=kuyruk[kuyruk.indexOf(aktif)+1];if(f)git(f);else yenile()};au.onerror=()=>{hata=true;yenile()};
function cubuk(f,bas){const d=document.createElement('div');d.className='ses'+(bas?' bas':'');
 const b=document.createElement('button');b.type='button';b.dataset.f=f;b.textContent='🎧 '+etiket(f);b.classList.toggle('bitti',bitti(f));b.onclick=e=>{e.stopPropagation();cal(f)};
 d.append(b);return d}
function tara(){setLang();for(const id of['panel','detay','entp']){const kok=document.getElementById(id);if(!kok||kok.hidden)continue;
  const bas=kok.querySelector('h1,h3,h4');if(!bas)continue;const t=bas.textContent.trim(),hedef=[];
  if(id==='entp')hedef.push([M[LK['E|'+t]],bas]);else{hedef.push([(bas.dataset.ses&&M[bas.dataset.ses])||M[LK['B|'+t]]||M[LK['B|'+t.replace(/^\d+\.\s*/,'')]],bas]);kok.querySelectorAll('h2').forEach(h=>hedef.push([h.dataset.ses?M[h.dataset.ses]:M[LK['I|'+t+'|'+h.textContent.trim()]],h]))}
  // in the 3D card the button for the building sits under the date line, so it also shows while collapsed
  for(let[f,h]of hedef){const ana_=h===bas;if(ana_&&id!=='entp')h=bas.dataset.ses!==undefined?(bas.nextElementSibling&&bas.nextElementSibling.classList.contains('donem')?bas.nextElementSibling:bas):kok.querySelector('.donem')||h;
   const n=h.nextElementSibling,eski=n&&n.classList.contains('ses')?n:null;
   if(!f||tr()){if(eski)eski.remove();continue}
   if(!eski)h.after(cubuk(f,ana_));else if(eski.firstChild.dataset.f!==f)eski.replaceWith(cubuk(f,ana_))}}}
let bekle=0;new MutationObserver(()=>{if(!bekle)bekle=setTimeout(()=>{bekle=0;tara();if(aktif&&kartta()!==sonKart)yenile()},60)}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden','class']});
new MutationObserver(()=>{tara();yenile();if(!liste.hidden)listeAc()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
window.tpSesSifirla=()=>{aktif=null;P={};try{au.pause()}catch(e){}};
window.tpSesDur=()=>{try{au.pause()}catch(e){}};
window.tpSesStop=st=>{const k=stopKey(st);if(k){const f=M[k];if(aktif!==f||au.paused)cal(f)}else durdur()};
window.tpSesEnd=()=>au.onended();
window.tpSesCalan=()=>!!aktif&&!au.paused;
yenile();tara();
})
