// Read marks per section: a section of an open card counts as read after 10 s mostly on screen.
// A card counts as read (ticks on buttons, map labels, lists) once all of its sections are read.
// Each page sets window.tpOkuCfg before this script runs.
(function(){const C=window.tpOkuCfg;if(!C)return;
const AN='tpOku2';let OKU=new Set();
const yukle=()=>{try{JSON.parse(localStorage.getItem(AN)||'[]').forEach(k=>OKU.add(k))}catch(e){}};
const kaydet=()=>{yukle();try{localStorage.setItem(AN,JSON.stringify([...OKU]))}catch(e){}};
yukle();
const say={},bol=()=>{const r=C.kok();return r?C.bolumler(r):[]};
// a section = its h2 plus everything up to the next h2
function aralik(h){const a=h.getBoundingClientRect();let b=a.bottom,n=h.nextElementSibling;while(n&&n.tagName!=='H2'){const r=n.getBoundingClientRect();if(r.height)b=Math.max(b,r.bottom);n=n.nextElementSibling}return[a.top,b]}
function yenile(){const k=C.anahtar(),t=C.dil()==='tr'?'Okundu':'Read';bol().forEach((h,i)=>{const o=!!k&&OKU.has('S|'+k+'|'+i);h.classList.toggle('okd',o);if(o)h.dataset.okt='✓ '+t;else delete h.dataset.okt})}
const ad=x=>{OKU.add(x);window.tpStat&&window.tpStat(x)};
let son=performance.now();
setInterval(()=>{const t=performance.now(),dt=Math.min(1500,t-son)/1000;son=t;const k=C.anahtar();if(!k||document.hidden||!C.etkin())return;const hs=bol(),[v0,v1]=C.gorunum(),vh=v1-v0;if(vh<=0)return;let d=false;
 if(!hs.length){if(!OKU.has(k)&&(say[k]=(say[k]||0)+dt)>=10){ad(k);d=true}}
 else{hs.forEach((h,i)=>{const sk='S|'+k+'|'+i;if(OKU.has(sk))return;const[a,b]=aralik(h),hh=b-a,vis=Math.min(b,v1)-Math.max(a,v0);
   if(hh<=0||vis<Math.min(hh*.7,vh*.5))return;if((say[sk]=(say[sk]||0)+dt)>=10){ad(sk);d=true}});
  if(!OKU.has(k)&&hs.every((h,i)=>OKU.has('S|'+k+'|'+i))){ad(k);d=true}}
 if(d){kaydet();yenile();C.degisti&&C.degisti()}},1000);
window.tpOku={has:k=>OKU.has(k),yenile};
})();
