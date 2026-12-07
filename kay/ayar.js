// Settings card on the 3D page: reading comfort, accessible-route markers (when data exists), offline download, visit note.
// Loaded after erisim.js, cevrimdisi.js and rota.js (uses tpEris, tpOff, tpRota, konBox helpers ke/q$).
(function(){
 const D={en:{bt:'⚙ Settings',h:'Settings',acc:'Accessible-route markers',accOn:'Show markers on the map and cards',accNote:'♿ step-free access · ⚠ steps on the way. Please confirm on site.',
   offH:'Offline use',offT:'Save the guide on this device so it works without a signal inside the palace.',offDo:'Download for offline use',offUp:'Update',offRm:'Remove saved copy',
   offNo:'Offline use needs the visitor link (https) in a modern browser. It is not available here.',offCtl:'Reload the page once, then try again.',
   offSz:(n,mb)=>`Narration: ${n} files, about ${mb} MB. Use Wi-Fi if you can.`,offHave:(a,b)=>`Saved: ${a} of ${b} narration files`,offReady:'Ready: the guide works without internet.',offProg:(a,b)=>`Saving… ${a} of ${b}`,offBad:n=>`${n} files could not be saved. Try again.`,
   rstH:'Reset',rstT:'Clears what this device remembers: listened marks and resume positions, playback speed, text view, route progress, comfort settings, location calibration and the saved offline copy.',rstDo:'Reset everything on this device',rstSure:'Tap again to confirm',rstDone:'Reset. Reloading…',
   noteH:'Before you visit',note:'Opening days, hours and which sections are open can change. Please check the official museum information before your visit.',close:'Close'},
  tr:{bt:'⚙ Ayarlar',h:'Ayarlar',acc:'Erişilebilir güzergâh işaretleri',accOn:'İşaretleri harita ve kartlarda göster',accNote:'♿ basamaksız erişim · ⚠ yolda basamak var. Lütfen yerinde doğrulayın.',
   offH:'Çevrimdışı kullanım',offT:'Rehberi bu cihaza kaydedin; saray içinde sinyal olmasa da çalışır.',offDo:'Çevrimdışı için indir',offUp:'Güncelle',offRm:'Kayıtlı kopyayı sil',
   offNo:'Çevrimdışı kullanım, güncel bir tarayıcıda ziyaretçi bağlantısıyla (https) çalışır. Burada kullanılamıyor.',offCtl:'Sayfayı bir kez yenileyin, sonra yeniden deneyin.',
   offSz:(n,mb)=>`Anlatım: ${n} dosya, yaklaşık ${mb} MB. Mümkünse Wi-Fi kullanın.`,offHave:(a,b)=>`Kayıtlı: ${b} anlatım dosyasından ${a}`,offReady:'Hazır: rehber internet olmadan çalışır.',offProg:(a,b)=>`Kaydediliyor… ${a} / ${b}`,offBad:n=>`${n} dosya kaydedilemedi. Yeniden deneyin.`,
   rstH:'Sıfırla',rstT:'Bu cihazın hatırladıklarını siler: dinlendi işaretleri ve kaldığın yerler, oynatma hızı, metin görünümü, rota ilerlemesi, okunabilirlik ayarları, konum kalibrasyonu ve kayıtlı çevrimdışı kopya.',rstDo:'Bu cihazdaki her şeyi sıfırla',rstSure:'Onaylamak için tekrar dokun',rstDone:'Sıfırlandı. Yeniden yükleniyor…',
   noteH:'Gezi öncesi',note:'Açık günler, saatler ve hangi bölümlerin açık olduğu değişebilir. Gezmeden önce müzenin resmî bilgilerine bakın.',close:'Kapat'},
  es:{bt:'⚙ Ajustes',h:'Ajustes',acc:'Marcadores de ruta accesible',accOn:'Mostrar marcadores en el mapa y en las fichas',accNote:'♿ acceso sin escalones · ⚠ hay escalones en el camino. Confírmelo sobre el terreno.',
   offH:'Uso sin conexión',offT:'Guarde la guía en este dispositivo para que funcione sin señal dentro del palacio.',offDo:'Descargar para uso sin conexión',offUp:'Actualizar',offRm:'Eliminar la copia guardada',
   offNo:'El uso sin conexión necesita el enlace de visitante (https) en un navegador moderno. Aquí no está disponible.',offCtl:'Recargue la página una vez y vuelva a intentarlo.',
   offSz:(n,mb)=>`Narración: ${n} archivos, unos ${mb} MB. Use Wi-Fi si puede.`,offHave:(a,b)=>`Guardado: ${a} de ${b} archivos de narración`,offReady:'Listo: la guía funciona sin internet.',offProg:(a,b)=>`Guardando… ${a} de ${b}`,offBad:n=>`No se pudieron guardar ${n} archivos. Vuelva a intentarlo.`,
   rstH:'Restablecer',rstT:'Borra lo que este dispositivo recuerda: marcas de escuchado y posiciones de reanudación, velocidad, vista del texto, progreso de la ruta, ajustes de comodidad, calibración de la ubicación y la copia sin conexión.',rstDo:'Restablecer todo en este dispositivo',rstSure:'Toque de nuevo para confirmar',rstDone:'Restablecido. Recargando…',
   noteH:'Antes de su visita',note:'Los días y horarios de apertura y las secciones abiertas pueden cambiar. Consulte la información oficial del museo antes de su visita.',close:'Cerrar'}};
 const t=k=>(D[L]||D.en)[k];
 const st=ke('style','',`#ayKart{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:8;width:min(430px,calc(100% - 24px));max-height:calc(100% - 170px);overflow:auto;box-sizing:border-box;background:var(--p);border:1px solid var(--line);border-radius:18px;padding:14px 16px;box-shadow:0 10px 34px rgba(20,28,40,.3)}#ayKart[hidden]{display:none}
#ayKart h2{margin:0 0 8px;font:700 20px/1.25 Georgia,serif}#ayKart h3{margin:14px 0 6px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}#ayKart p{margin:4px 0 8px}#ayKart .a{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}#ayKart button{padding:6px 14px}#ayKart .pr{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:600}#ayKart progress{width:100%;height:10px}#ayKart .cl{width:100%;margin-top:12px;padding:8px 14px}#ayKart button[aria-pressed=true]{background:var(--ink);color:var(--p)}`);
 document.head.appendChild(st);
 const kart=ke('div');kart.id='ayKart';kart.hidden=true;kart.setAttribute('role','dialog');kart.setAttribute('aria-labelledby','ayH');
 kart.innerHTML='<h2 id="ayH"></h2><div id="ayR"></div><div id="ayA"></div><h3 id="ayOH"></h3><div id="ayO"></div><h3 id="ayRH"></h3><div id="ayRS"></div><h3 id="ayNH"></h3><p id="ayN"></p><button class="cl" id="ayC"></button>';
 document.body.append(kart);
 const b1=ke('button');b1.id='bAyar';b1.setAttribute('aria-haspopup','dialog');$('bYardim').before(b1);
 const b2=ke('button');b2.id='bAyar2';b2.setAttribute('aria-haspopup','dialog');$('gez').append(b2);
 const css2=ke('style','','@media(min-width:901px){#bAyar2{display:none}}@media(max-width:900px){#bAyar{display:none}}#bAyar2{flex:none}');document.head.appendChild(css2);
 let redrawR=null,busy=false,msg='';
 async function drawOff(){const o=q$('ayO');
  if(!tpOff.ok){o.innerHTML='<p class="k"></p>';o.firstChild.textContent=t('offNo');return}
  const s=await tpOff.status();
  o.innerHTML='<p></p><p class="k" id="ayS"></p><progress id="ayP" hidden></progress><div class="a"><button class="pr" id="ayD"></button><button id="ayX"></button></div><p class="k" id="ayM" role="status"></p>';
  o.children[0].textContent=t('offT');q$('ayS').textContent=s.ready?t('offReady'):t('offHave')(s.have,s.total)+' · '+t('offSz')(s.total,s.mb);
  q$('ayD').textContent=s.have||s.pages?t('offUp'):t('offDo');q$('ayX').textContent=t('offRm');q$('ayX').hidden=!(s.have||s.pages);q$('ayM').textContent=msg;
  q$('ayD').onclick=async()=>{if(busy)return;if(!s.ctl){msg=t('offCtl');q$('ayM').textContent=msg;return}
   busy=true;msg='';const p=q$('ayP');p.hidden=false;q$('ayD').disabled=true;
   const bad=await tpOff.download((a,b)=>{p.max=b;p.value=a;q$('ayM').textContent=t('offProg')(a,b)}).catch(()=>-1);
   busy=false;msg=bad>0?t('offBad')(bad):'';drawOff()};
  q$('ayX').onclick=async()=>{await tpOff.remove();msg='';drawOff()}}
 function draw(){q$('ayH').textContent=t('h');b1.textContent=b2.textContent=t('bt');q$('ayOH').textContent=t('offH');q$('ayNH').textContent=t('noteH');q$('ayN').textContent=t('note');q$('ayC').textContent=t('close');
  if(!redrawR)redrawR=tpEris.build(q$('ayR'));else redrawR();
  const A=q$('ayA');A.innerHTML='';
  if(window.tpRota&&tpRota.hasAcc()){A.innerHTML='<h3></h3><div class="a"><button id="ayAc"></button></div><p class="k"></p>';A.firstChild.textContent=t('acc');
   const b=q$('ayAc');b.textContent=t('accOn');let on=false;try{on=localStorage.getItem('tpAcc')==='1'}catch(e){}b.setAttribute('aria-pressed',on);
   b.onclick=()=>{on=!on;b.setAttribute('aria-pressed',on);tpRota.accOn(on)};A.lastChild.textContent=t('accNote')}
  q$('ayRH').textContent=t('rstH');const R=q$('ayRS');R.innerHTML='<p></p><div class="a"><button id="ayRB"></button></div><p class="k" role="status" id="ayRM"></p>';R.firstChild.textContent=t('rstT');
  const rb=q$('ayRB');rb.textContent=t('rstDo');let ask=false;
  rb.onclick=async()=>{if(!ask){ask=true;rb.textContent=t('rstSure');rb.classList.add('pr');setTimeout(()=>{ask=false;rb.textContent=t('rstDo');rb.classList.remove('pr')},5000);return}
   rb.disabled=true;if(window.tpSesSifirla)tpSesSifirla();
   try{const ks=[];for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(/^tp/.test(k))ks.push(k)}ks.forEach(k=>localStorage.removeItem(k))}catch(e){}
   try{if(window.caches){const n=await caches.keys();await Promise.all(n.map(k=>caches.delete(k)))}}catch(e){}
   q$('ayRM').textContent=t('rstDone');setTimeout(()=>location.reload(),600)};
  drawOff()}
 function open(){const a=kart.hidden;kart.hidden=!a;if(a){const r=document.getElementById('rotKart');if(r)r.hidden=true;draw();q$('ayC').focus()}}
 b1.onclick=b2.onclick=open;q$('ayC').onclick=()=>{kart.hidden=true;b1.focus()};
 addEventListener('keydown',e=>{if(e.key==='Escape'&&!kart.hidden){e.stopImmediatePropagation();kart.hidden=true;b1.focus()}},true);
 window.tpAyDil=()=>{b1.textContent=b2.textContent=t('bt');if(!kart.hidden)draw()};tpAyDil();
})();
