// Suggested routes on the 3D page: pick the time you have, then walk the stops one by one.
// Runs after konum.js (uses Y, sec_, konAcYapi, KON, konM, fmtM, konBox, X, Z). Data: kay/rota.json. Everything stays on the device.
const RT=/*ROTJSON*/;
const RTX={
 en:{bt:'🧭 Routes',title:'Suggested routes',intro:'Choose how much time you have. You can skip any stop. With your location on, a route starts at the stop closest to you.',
  n_t4:'The Four-Hour Tour',d_t4:'All seven blocks in order: courtyards, Harem, kitchens, clocks',
  n_h1:'I have about 1 hour',d_h1:'Second Courtyard, the Gate of Felicity, the Audience Chamber and the Treasury',
  n_h4:'Half a day (about 3 hours)',d_h4:'From the Imperial Gate through all four courtyards, without the Harem',
  n_hh:'Half a day with the Harem (about 4 hours)',d_hh:'All four courtyards and the Harem',
  n_ho:'Harem only (about 1 hour)',d_ho:'From the Black Eunuchs’ Courtyard to the Golden Way',
  n_ha:'Step-free stops only',d_ha:'Only stops marked as step-free',
  stops:n=>`${n} stops`,note:'Times are rough estimates. Opening days, hours and which sections are open can change, so please check the official museum information before your visit.',
  close:'Close',rt:'Route',stop:(i,n)=>`Stop ${i} of ${n}`,prev:'Back',next:'Next stop',fin:'Finish',listen:'Listen',cont:'Continue',end:'End route',
  nx:n=>`Next: ${n}`,near:n=>`You are close to ${n}`,away:'away',done:'Route finished. Thank you for visiting!',
  hos6:'ℹ️ Some sections can be closed on a given day. Please check the official museum information before your visit.'},
 tr:{bt:'🧭 Rotalar',title:'Önerilen rotalar',intro:'Ne kadar vaktiniz olduğunu seçin. Dilediğiniz durağı atlayabilirsiniz. Konumunuz açıksa rota size en yakın duraktan başlar.',
  n_t4:'Dört Saatlik Tur',d_t4:'Yedi blok sırasıyla: avlular, Harem, mutfaklar, saatler',
  n_h1:'Yaklaşık 1 saatim var',d_h1:'İkinci Avlu, Bâbüssaâde, Arz Odası ve Hazine',
  n_h4:'Yarım gün (yaklaşık 3 saat)',d_h4:'Bâb-ı Hümâyûn’dan dört avluyu dolaşan rota, Harem hariç',
  n_hh:'Harem dahil yarım gün (yaklaşık 4 saat)',d_hh:'Dört avlu ve Harem',
  n_ho:'Yalnızca Harem (yaklaşık 1 saat)',d_ho:'Kara Ağalar Taşlığı’ndan Altınyol’a',
  n_ha:'Yalnızca basamaksız duraklar',d_ha:'Yalnızca basamaksız işaretli duraklar',
  stops:n=>`${n} durak`,note:'Süreler kabaca tahmindir. Açık günler, saatler ve hangi bölümlerin açık olduğu değişebilir; gezmeden önce müzenin resmî bilgilerine bakın.',
  close:'Kapat',rt:'Rota',stop:(i,n)=>`${i}. durak / ${n}`,prev:'Geri',next:'Sonraki durak',fin:'Bitir',listen:'Dinle',cont:'Devam et',end:'Rotayı bitir',
  nx:n=>`Sıradaki: ${n}`,near:n=>`${n} yakınındasınız`,away:'uzaklıkta',done:'Rota bitti. Ziyaretiniz için teşekkürler!',
 hos6:'ℹ️ Bazı bölümler bazı günler kapalı olabilir. Gezmeden önce müzenin resmî bilgilerine bakın.'},
 es:{bt:'🧭 Rutas',title:'Rutas sugeridas',intro:'Elija cuánto tiempo tiene. Puede saltarse cualquier parada. Con su ubicación activada, la ruta empieza en la parada más cercana a usted.',
  n_t4:'El recorrido de cuatro horas',d_t4:'Los siete bloques en orden: patios, Harén, cocinas, relojes',
  n_h1:'Tengo aproximadamente 1 hora',d_h1:'Segundo Patio, la Puerta de la Felicidad, la Sala de Audiencias y el Tesoro',
  n_h4:'Medio día (unas 3 horas)',d_h4:'Desde la Puerta Imperial por los cuatro patios, sin el Harén',
  n_hh:'Medio día con el Harén (unas 4 horas)',d_hh:'Los cuatro patios y el Harén',
  n_ho:'Solo el Harén (aprox. 1 hora)',d_ho:'Del Patio de los Eunucos Negros al Camino Dorado',
  n_ha:'Solo paradas sin escalones',d_ha:'Solo las paradas marcadas como sin escalones',
  stops:n=>`${n} paradas`,note:'Los tiempos son estimaciones aproximadas. Los días y horarios de apertura y las secciones abiertas pueden cambiar, así que consulte la información oficial del museo antes de su visita.',
  close:'Cerrar',rt:'Ruta',stop:(i,n)=>`Parada ${i} de ${n}`,prev:'Atrás',next:'Siguiente parada',fin:'Terminar',listen:'Escuchar',cont:'Continuar',end:'Terminar la ruta',
  nx:n=>`Siguiente: ${n}`,near:n=>`Está cerca de ${n}`,away:'de distancia',done:'Ruta terminada. ¡Gracias por su visita!',
  hos6:'ℹ️ Algunas zonas pueden estar cerradas un día determinado. Consulte la información oficial del museo antes de su visita.'}
};
const rtT=k=>(RTX[L]&&RTX[L][k])||RTX.en[k];
// stops: plan number | 'k29'..'k34' (First Courtyard) | 'src-...' (model-only object) | 'c:HG' / 'c:TC' (a courtyard introduction card)
const rtIntro=c=>{const g=V[c];return g?{intro:c,ad:g.tr.t,adE:g.en.t,adS:(g.es||g.en).t}:null};
const rtObj=s=>typeof s==='number'?Y.find(o=>o.no===s):/^c:/.test(s)?rtIntro(s.slice(2)):/^src-/.test(s)?Y.find(o=>o.id===s):Y.find(o=>o.dis&&o.k===+String(s).slice(1));
const RT_KAM=[700,1300,.04];
function rtShow(o){if(o.intro){if(!$('hos').hidden)hosKapat();o.intro==='HG'?haremAc():avluAc(o.intro);mini=false;panel();pinKur()}else konAcYapi(o,{u:Math.min(Math.max(uz,RT_KAM[0]),RT_KAM[1]),k:RT_KAM[2]})}
// route stops: the camera stays farther out than a plain building tap (keeps the surroundings in view) and glides more slowly: [nearest, farthest, speed]
const rtDef=()=>{const a=RT.routes.slice(),ok=n=>RT.acc&&RT.acc[n]==='ok';
 const h4=RT.routes.find(r=>r.id==='h4');if(h4&&RT.acc){const s=h4.stops.filter(x=>typeof x==='number'&&ok(x));if(s.length>=4)a.push({id:'ha',min:120,stops:s})}return a};
let RS={r:null,i:0,seen:new Set()};
const rtSave=()=>{try{localStorage.setItem('tpRota',JSON.stringify(RS.r?{id:RS.r.id,i:RS.i,seen:[...RS.seen],ts:Date.now()}:null))}catch(e){}};
(function(){const st=ke('style','',`#rotKart{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:7;width:min(430px,calc(100% - 24px));max-height:calc(100% - 170px);overflow:auto;box-sizing:border-box;background:var(--p);border:1px solid var(--line);border-radius:18px;padding:14px 16px;box-shadow:0 10px 34px rgba(20,28,40,.3)}#rotKart[hidden],#rotBar[hidden]{display:none}
#rotKart h2{margin:0 0 6px;font:700 20px/1.25 Georgia,serif}#rotKart p{margin:0 0 10px}#rotKart .rr{display:block;width:100%;text-align:left;border-radius:14px;padding:10px 14px;margin:0 0 8px}#rotKart .rr b{display:block}#rotKart .rr small{display:block;color:var(--mut);margin-top:2px;line-height:1.35}#rotKart .rr:hover small{color:inherit}#rotKart .k{margin:2px 0 10px}#rotKart .cl{width:100%;padding:8px 14px}
#rotBar{max-width:100%;box-sizing:border-box;background:var(--p);border:1px solid var(--line);border-radius:16px;padding:7px 10px;box-shadow:var(--sh);font-size:13px;display:flex;gap:4px 6px;align-items:center;flex-wrap:wrap;justify-content:center;width:min(430px,100%)}#rotBar .tx{flex:1 0 100%;text-align:center;line-height:1.35}#rotBar .tx small{display:block;font-weight:400;color:var(--mut)}#rotBar .tx #rbW{color:var(--acc);font-weight:600;margin-top:2px}#rotBar .tx #rbW:empty{display:none}#rotBar.here .tx small{color:#2b6a4a;font-weight:600}#rotBar button{padding:4px 10px;font-size:12.5px;min-height:0}#rotBar .p{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:600}@media(pointer:coarse){#rotBar button{min-height:34px}}
#bRota2{display:none!important}`);document.head.appendChild(st)})();
// ---- DOM ----
const rotKart=ke('div');rotKart.id='rotKart';rotKart.hidden=true;rotKart.setAttribute('role','dialog');rotKart.setAttribute('aria-labelledby','rotH');
rotKart.innerHTML='<h2 id="rotH"></h2><p id="rotI"></p><div id="rotL"></div><p class="k" id="rotN"></p><button class="cl" id="rotC"></button>';
const rotBar=ke('div');rotBar.id='rotBar';rotBar.hidden=true;rotBar.setAttribute('role','region');
const rtLive=ke('div');rtLive.setAttribute('aria-live','polite');rtLive.style.cssText='position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap';rotBar.append(rtLive);let rtSaid='';const rtSay=s=>{if(s&&s!==rtSaid){rtSaid=s;rtLive.textContent=s}};
rotBar.insertAdjacentHTML('afterbegin','<div class="tx"><b id="rbT"></b><small id="rbN"></small><small id="rbW"></small></div><button id="rbP"></button><button id="rbX" class="p"></button><button id="rbL"></button><button id="rbE"></button>');
document.body.append(rotKart);konBox.append(rotBar);
// toolbar button (wide screens) and first chip of the place strip (phones)
const rtB1=ke('button');rtB1.id='bRota';rtB1.setAttribute('aria-haspopup','dialog');$('bTur').after(rtB1);
const rtB2=ke('button');rtB2.id='bRota2';rtB2.setAttribute('aria-haspopup','dialog');$('gez').prepend(rtB2);
const li6=ke('li');li6.id='hos6';$('hos').querySelector('ul').append(li6);
// ---- logic ----
function rtDil(){const r=rtDef();
 rtB1.textContent=rtB2.textContent=rtT('bt');$('rotH').textContent=rtT('title');$('rotI').textContent=rtT('intro');$('rotN').textContent=rtT('note');$('rotC').textContent=rtT('close');li6.textContent=rtT('hos6');
 $('rotL').innerHTML='';if(RS.r){const R=RS.r,b=ke('button','rr','<b></b><small></small>');b.firstChild.textContent='▶ '+rtT('cont')+': '+rtT('n_'+R.id);b.lastChild.textContent=rtT('stop')(RS.i+1,R.stops.length);b.onclick=()=>{rotKart.hidden=true;rtGo(RS.i)};$('rotL').appendChild(b)}r.forEach(x=>{const b=ke('button','rr','<b></b><small></small>');b.firstChild.textContent=rtT('n_'+x.id);b.lastChild.textContent=rtT('d_'+x.id)+' · '+rtT('stops')(x.stops.length);b.onclick=()=>rtStart(x.id);$('rotL').appendChild(b)});
 q$('rbP').textContent='◀ '+rtT('prev');q$('rbL').textContent='🎧 '+rtT('listen');q$('rbE').textContent='✕';q$('rbE').setAttribute('aria-label',rtT('end'));q$('rbE').title=rtT('end');rtDraw()}
const rtDist=o=>{if(!o||!o.mer||!KON.pos||KON.dis)return null;return konM(Math.hypot(o.mer.x-X(KON.pos[0]),o.mer.z-Z(KON.pos[1])))};
function rtDraw(){const r=RS.r;rotBar.hidden=!r;if(!r)return;q$('rbL').hidden=document.documentElement.lang==='tr';
 const n=r.stops.length,i=RS.i,nxS=r.stops[i+1],nx=nxS!==undefined?rtObj(nxS):null,last=nxS===undefined;
 const bl=r.blocks&&r.blocks.filter(b=>b[0]<=i).pop();q$('rbT').textContent=(bl?bl[L==='tr'?2:L==='es'?3:1]:rtT('n_'+r.id).replace(/ \(.*\)$/,''))+' · '+rtT('stop')(i+1,n);
 let s='',here=false;
 if(nx){const d=rtDist(nx);here=d!==null&&d<=25&&konPrecise();s=here?rtT('near')(kisa(isim(nx))):rtT('nx')(kisa(isim(nx)))+(d!==null?' · '+fmtM(d)+' '+rtT('away'):'')}
 else s=rtT('done');
 const wn=r.notes&&r.notes[i];q$('rbN').textContent=s;q$('rbW').textContent=wn?'🚶 '+(wn[L]||wn.en):'';rotBar.classList.toggle('here',here);if(here)rtSay(s);
 q$('rbX').textContent=last?rtT('fin'):rtT('next')+' ▶';q$('rbP').disabled=i===0}
function rtGo(i,auto){const r=RS.r;if(!r)return;if(i>=r.stops.length){rtEnd();return}
 RS.i=Math.max(0,i);RS.seen.add(RS.i);rtSave();const o=rtObj(r.stops[RS.i]);rotKart.hidden=true;if(o)rtSay(rtT('stop')(RS.i+1,r.stops.length)+': '+kisa(isim(o)));
 const cal_=auto===undefined?!!(window.tpSesCalan&&window.tpSesCalan()):!!auto;
 if(o)rtShow(o);else if(RS.i<r.stops.length-1)return rtGo(RS.i+1);
 if(o&&cal_&&window.tpSesStop)window.tpSesStop(r.stops[RS.i]);
 rtDraw()}
function rtStart(id){const r=rtDef().find(x=>x.id===id);if(!r)return;RS={r,i:0,seen:new Set()};
 if(KON.pos&&!KON.dis){let b=60,k=0;r.stops.forEach((s,j)=>{const d=rtDist(rtObj(s));if(d!==null&&d<b){b=d;k=j}});RS.i=k}
 rotKart.hidden=true;rtGo(RS.i)}
function rtEnd(){RS={r:null,i:0,seen:new Set()};rtSave();rtDraw()}
function rtOpen(){const a=rotKart.hidden;rotKart.hidden=!a;if(a){const s=document.getElementById('ayKart');if(s)s.hidden=true;rtDil();const b=rotKart.querySelector('.rr');b&&b.focus()}}
rtB1.onclick=rtB2.onclick=rtOpen;q$('rotC').onclick=()=>{rotKart.hidden=true;rtB1.focus()};
q$('rbX').onclick=()=>rtGo(RS.i+1);q$('rbP').onclick=()=>rtGo(RS.i-1);q$('rbE').onclick=rtEnd;
q$('rbL').onclick=()=>{const o=RS.r&&rtObj(RS.r.stops[RS.i]);if(o&&(o.intro||sec!==o))rtShow(o);setTimeout(()=>{const b=document.querySelector('#panel .ses button');b&&b.click()},250)};
addEventListener('keydown',e=>{if(e.key==='Escape'&&!rotKart.hidden){e.stopImmediatePropagation();rotKart.hidden=true;rtB1.focus()}},true);
setInterval(()=>{if(RS.r)rtDraw()},2500);
// ---- accessible-route markers (shown only when kay/rota.json "acc" has entries and the visitor turned them on) ----
const rtAcc={on:false,sym:{ok:'♿',steps:'⚠'}};
try{rtAcc.on=localStorage.getItem('tpAcc')==='1'}catch(e){}
const rtAccAd=n=>({ok:{en:'Step-free access',tr:'Basamaksız erişim',es:'Acceso sin escalones'},steps:{en:'Steps on the way',tr:'Yolda basamak var',es:'Hay escalones en el camino'}}[RT.acc&&RT.acc[n]]||{})[L]||'';
function rtMark(){if(!rtAcc.on||!RT.acc)return;pins.forEach(([b,o])=>{const a=o&&o.no&&RT.acc[o.no];if(a&&!b.dataset.ac){b.dataset.ac=1;b.textContent=rtAcc.sym[a]+' '+b.textContent;b.setAttribute('aria-label',b.textContent+' — '+rtAccAd(o.no))}})}
const rtPk=pinKur;pinKur=function(){rtPk.apply(this,arguments);rtMark()};
const rtPa=panel;panel=function(){rtPa.apply(this,arguments);const a=rtAcc.on&&sec&&sec.no&&RT.acc&&RT.acc[sec.no];if(a){const h=document.querySelector('#panel h1');h&&h.insertAdjacentHTML('afterend','<p class="donem">'+rtAcc.sym[a]+' '+rtAccAd(sec.no)+'</p>')}};
window.tpRota={goto:rtGo,at:()=>RS.i,route:()=>RS.r?{id:RS.r.id,stops:RS.r.stops.slice(),blocks:RS.r.blocks||null,notes:RS.r.notes||null}:null,resume:()=>rtGo(RS.i),start:rtStart,end:rtEnd,state:()=>({id:RS.r&&RS.r.id,i:RS.i,seen:[...RS.seen]}),acc:RT.acc,accOn:v=>{rtAcc.on=!!v;try{localStorage.setItem('tpAcc',v?'1':'0')}catch(e){}pinKur();panel()},hasAcc:()=>!!(RT.acc&&Object.keys(RT.acc).length),redraw:rtDil};
// restore a route that was running in the last 12 hours (without opening a card)
try{const s=JSON.parse(localStorage.getItem('tpRota'));const r=s&&rtDef().find(x=>x.id===s.id);if(r&&Date.now()-s.ts<432e5){RS={r,i:Math.min(s.i,r.stops.length-1),seen:new Set(s.seen)}}}catch(e){}
rtDil();
