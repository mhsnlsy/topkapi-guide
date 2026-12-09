// Offline mode (both pages). A service worker (/sw.js, served by the Worker) keeps the pages, the 3D library and the narration files,
// so the guide keeps working inside the palace without a signal. Nothing is sent anywhere; saved files live in the browser's own storage.
// window.TPAUD = {files:[...mp3 names], mb:total size} is written by build.py.
(function(){
 const SH='tp-shell',AU='tp-audio',PAGES=['/','/dizin','/three.min.js'];
 const A=window.TPAUD||{files:[],mb:0};
 const ok=!!(navigator.serviceWorker&&window.caches&&(location.protocol==='https:'||/^(localhost|127\.0\.0\.1)$/.test(location.hostname)));
 let reg=null;
 const lang=()=>{const l=document.documentElement.lang;return l==='tr'||l==='es'?l:'en'};
 const X={en:{off:'Offline — saved content still works.',on:'Back online.'},tr:{off:'Çevrimdışı — kayıtlı içerik çalışmaya devam eder.',on:'Yeniden çevrimiçi.'},es:{off:'Sin conexión: el contenido guardado sigue funcionando.',on:'De nuevo en línea.'}};
 if(ok){reg=navigator.serviceWorker.register('/sw.js',{scope:'/'}).catch(()=>null)}
 const url=n=>new URL('/audio/'+n,location.origin).href;
 async function status(){
  if(!ok)return{ok:false};
  const sh=await caches.open(SH),au=await caches.open(AU),keys=(await au.keys()).map(r=>r.url);
  const have=A.files.filter(f=>keys.includes(url(f))).length;
  const pages=(await Promise.all(PAGES.map(p=>sh.match(new URL(p,location.origin).href)))).every(Boolean);
  return{ok:true,ctl:!!navigator.serviceWorker.controller,pages,have,total:A.files.length,mb:A.mb,ready:pages&&have===A.files.length}}
 // prog(done,total) is called after every file; resolves with the number of files that failed
 async function download(prog){
  if(!ok)throw new Error('unsupported');
  await reg;if(!navigator.serviceWorker.controller)await navigator.serviceWorker.ready;
  const sh=await caches.open(SH),au=await caches.open(AU),have=new Set((await au.keys()).map(r=>r.url)),todo=A.files.filter(f=>!have.has(url(f)));
  const total=PAGES.length+todo.length;let done=0,bad=0;const tick=()=>{done++;prog&&prog(done,total)};
  for(const p of PAGES){try{const r=await fetch(p,{credentials:'same-origin',cache:'reload'});if(r.ok)await sh.put(new URL(p,location.origin).href,r.clone());else bad++}catch(e){bad++}tick()}
  let i=0;await Promise.all([0,1,2].map(async()=>{while(i<todo.length){const f=todo[i++];try{const r=await fetch(url(f),{credentials:'same-origin'});if(r.status===200)await au.put(url(f),r);else bad++}catch(e){bad++}tick()}}));
  try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}
  return bad}
 async function remove(){await Promise.all([caches.delete(SH),caches.delete(AU)])}
 window.tpOff={ok,status,download,remove};
 // anonymous reading counters: only when the page is served by the link-protected mirror (it answers with X-Tp-Exp); ids of read cards only
 window.tpStat=(()=>{let on=null,q=[],t=null;
  const flush=()=>{t=null;if(!on||!q.length)return;const b=q.splice(0).join(',');try{navigator.sendBeacon('/__st',new Blob([b],{type:'text/plain'}))}catch(e){}};
  fetch('/',{method:'HEAD',credentials:'same-origin'}).then(r=>{on=!!r.headers.get('X-Tp-Exp');flush()}).catch(()=>{on=false});
  return id=>{if(on===false)return;q.push(id);if(!t)t=setTimeout(flush,4000)}})();
 // small notice when the connection drops or returns
 let pill=null;
 function say(t){if(!pill){pill=document.createElement('div');pill.setAttribute('role','status');pill.style.cssText='position:fixed;left:50%;transform:translateX(-50%);top:calc(8px + env(safe-area-inset-top,0px));z-index:70;background:var(--p,#fff);color:var(--ink,#111);border:1px solid var(--line,#ccc);border-radius:999px;padding:5px 14px;font:13px system-ui,sans-serif;box-shadow:0 4px 14px rgba(0,0,0,.25);pointer-events:none';document.body.appendChild(pill)}
  pill.textContent=t;pill.hidden=false;clearTimeout(say.t);if(navigator.onLine)say.t=setTimeout(()=>pill.hidden=true,3500)}
 addEventListener('offline',()=>say(X[lang()].off));addEventListener('online',()=>say(X[lang()].on));
 if(navigator.onLine===false)say(X[lang()].off);
})();
