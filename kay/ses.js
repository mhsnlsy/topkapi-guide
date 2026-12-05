// Narration player: adds "Listen" + speed choice under the heading of every card that has a prerecorded file.
(function(M){
if(!M||!Object.keys(M).length)return;
const HIZ=[0.9,1,1.2,1.3,1.5,2],au=new Audio();au.preload='none';let hiz=1,aktif=null;
try{const v=+localStorage.getItem('tpHiz');if(HIZ.includes(v))hiz=v}catch(e){}
const st=document.createElement('style');st.textContent='.ses{display:flex;gap:6px;align-items:center;margin:4px 0 8px}.ses button,.ses select{font:inherit;font-size:12.5px;padding:5px 10px;border-radius:999px;border:1px solid var(--line);background:transparent;color:inherit;cursor:pointer}.ses option{color:#000}';document.head.appendChild(st);
const ad=b=>b.dataset.f===aktif&&!au.paused?'❚❚ Pause':'▶ Listen';
const yenile=()=>document.querySelectorAll('.ses button').forEach(b=>b.textContent=ad(b));
au.onplay=au.onpause=au.onended=yenile;
function cubuk(f){const d=document.createElement('div');d.className='ses';
 const b=document.createElement('button');b.type='button';b.dataset.f=f;b.textContent=ad(b);
 b.onclick=()=>{if(aktif===f&&!au.paused)return au.pause();if(aktif!==f){aktif=f;au.src='audio/'+f}au.defaultPlaybackRate=au.playbackRate=hiz;au.play().catch(()=>{b.textContent='Audio unavailable'})};
 const s=document.createElement('select');s.setAttribute('aria-label','Playback speed');HIZ.forEach(v=>s.add(new Option(v+'×',v,false,v===hiz)));
 s.onchange=()=>{hiz=+s.value;au.defaultPlaybackRate=au.playbackRate=hiz;try{localStorage.setItem('tpHiz',hiz)}catch(e){}document.querySelectorAll('.ses select').forEach(x=>x.value=hiz)};
 d.append(b,s);return d}
function tara(){const en=document.documentElement.lang!=='tr',var_=new Set();
 for(const id of['panel','detay','entp']){const kok=document.getElementById(id);if(!kok||kok.hidden)continue;
  const bas=kok.querySelector('h1,h3,h4');if(!bas)continue;const t=bas.textContent.trim(),hedef=[];
  if(id==='entp')hedef.push([M['E|'+t],bas]);else{hedef.push([M['B|'+t]||M['B|'+t.replace(/^\d+\.\s*/,'')],bas]);kok.querySelectorAll('h2').forEach(h=>hedef.push([M['I|'+t+'|'+h.textContent.trim()],h]))}
  for(const[f,h]of hedef){const n=h.nextElementSibling,eski=n&&n.classList.contains('ses')?n:null;
   if(!f||!en){if(eski)eski.remove();continue}var_.add(f);
   if(!eski)h.after(cubuk(f));else if(eski.firstChild.dataset.f!==f)eski.replaceWith(cubuk(f))}}
 // stop when the playing card is closed or the language changes
 if(aktif&&!au.paused&&!var_.has(aktif))au.pause()}
let bekle=0;new MutationObserver(()=>{if(!bekle)bekle=setTimeout(()=>{bekle=0;tara()},60)}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden']});
new MutationObserver(tara).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
tara();
})
