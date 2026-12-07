/*ENT*/
let ENTRE=null,ENTL=null;
function entRe(){if(ENTL===L&&ENTRE)return;ENTL=L;const m={},a=[];Object.entries(EDATA).forEach(([k,v])=>v.a[L].forEach(s=>{m[s.toLowerCase()]=k;a.push(s)}));a.sort((x,y)=>y.length-x.length);ENTRE=[m,new RegExp('(?<![\\p{L}\\p{N}])('+a.map(s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')(?![\\p{L}\\p{N}])','giu')]}
function ent(root){if(!root)return;entRe();const [m,re]=ENTRE,seen=new Set(),w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('h1,h2,h3,button,.bar,.donem,.ent,a,option')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}),nodes=[];while(w.nextNode())nodes.push(w.currentNode);
nodes.forEach(n=>{const t=n.nodeValue;re.lastIndex=0;let last=0,f=null,r;while((r=re.exec(t))){const k=m[r[1].toLowerCase()];if(!k||seen.has(k))continue;seen.add(k);f=f||document.createDocumentFragment();f.append(t.slice(last,r.index));const s=document.createElement('span');s.className='ent';s.tabIndex=0;s.setAttribute('role','button');s.dataset.e=k;s.textContent=r[1];f.append(s);last=r.index+r[1].length}
if(f){f.append(t.slice(last));n.replaceWith(f)}})}
const ELT={en:['Key event','At Topkapı','Close'],tr:['Öne çıkan olay',"Topkapı'da",'Kapat'],es:['Hecho clave','En Topkapı','Cerrar']};
function entKapat(){const p=document.getElementById('entp');if(p)p.hidden=true}
function entAc(el){const k=el.dataset.e,d=EDATA[k][L],EL=ELT[L]||ELT.en;let p=document.getElementById('entp');if(!p){p=document.createElement('div');p.id='entp';p.setAttribute('role','dialog');document.body.appendChild(p)}
p.innerHTML=`<button class="x" aria-label="${EL[2]}">✕</button><h4>${d.t}</h4><div class="r">${d.r}</div><p>${d.s}</p><p><b>${d.el||EL[0]}:</b> ${d.e}</p><p><b>${d.pl||EL[1]}:</b> ${d.p}</p>`;p.hidden=false;p.querySelector('.x').onclick=entKapat;
if(innerWidth>900){const r=el.getBoundingClientRect(),w=Math.min(340,innerWidth-16);p.style.cssText=`width:${w}px;left:${Math.max(8,Math.min(r.left,innerWidth-w-8))}px;top:${Math.min(r.bottom+6,innerHeight-p.offsetHeight-8)}px;bottom:auto`;const h=p.offsetHeight;if(r.bottom+6+h>innerHeight-8)p.style.top=Math.max(8,r.top-h-6)+'px'}else p.style.cssText=''}
document.addEventListener('click',e=>{const s=e.target.closest&&e.target.closest('.ent');if(s){e.preventDefault();e.stopPropagation();entAc(s);return}if(!e.target.closest('#entp'))entKapat()},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape')entKapat();if((e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('ent')){e.preventDefault();entAc(e.target)}});
