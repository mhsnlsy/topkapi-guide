// Reading comfort for both pages: text size, high contrast, reduced motion. Saved only on this device (localStorage "tpA").
// tpEris.build(el) puts the three controls into any container (used by the 3D settings card and the index page).
(function(){
 let a={t:0,c:0,m:0},saved=false;
 try{const s=JSON.parse(localStorage.getItem('tpA'));if(s&&typeof s==='object'){a=Object.assign(a,s);saved=true}}catch(e){}
 // a visitor who never chose anything gets the system preferences
 if(!saved){try{if(matchMedia('(prefers-contrast: more)').matches)a.c=1;if(matchMedia('(prefers-reduced-motion: reduce)').matches)a.m=1}catch(e){}}
 // selector, base size in px (the value the page uses today); phones that change the base are listed after the "@" rule
 const D3=!!document.getElementById('app');   // 3D page; otherwise the plan index
 const T=D3?[['body',14],['#panel h1',24],['#panel h2',11],['.w',12.5],['.k',12.5],['#bib',12.5],['#entp',13],['#entp h4',15],['#entp .r',12],['#gez button',11],['#hos li',14],['.pin',9.5],['.pin.n',8],['#time small',11],['#time .tlk',12],
  ['#konDur',13],['#konDur button',12],['#konYakin .r i',12],['#konYakin h4',11],['#rotBar',13],['#rotBar button',12.5],['#ayKart',13.5],['#sesBar .mt p',14],['.ses button',14],['#sesBar button',13],['#ans .cip button',13],['#ans .tur',12.5],['#ans h4',12],['.ans-bag',13],['.yzc',12.5],['.yzn',12.5]]
 :[['body',15],['h1',26],['h2',12],['h3',20],['.mut',13],['.at',12.5],['.et',11.5],['.uy',13.5],['.zum',12.5],['details',13.5],['#entp',13],['#entp h4',15],['#entp .r',12],['#sesBar .mt p',14],['.ses button',14],['#sesBar button',13],['#ans .cip button',13],['#ans .tur',12.5],['#ans h4',12],['.ans-bag',13],['#aaP',13.5]];
 const sz=(k)=>T.map(([s,p])=>`html.${k} ${s}{font-size:calc(var(--ts)*${p}px)!important}`).join('');
 const css=`html.t1{--ts:1.2}html.t2{--ts:1.4}${sz('t1')}${sz('t2')}
@media(max-width:900px){html.t1 #panel h1,html.t2 #panel h1{font-size:calc(var(--ts)*19px)!important}}
html.t1 #top button,html.t2 #top button,html.t1 #ara,html.t2 #ara{padding:8px 14px}html.t2 #ara{width:230px}
html.t1 #panel,html.t2 #panel{line-height:1.55}
@media(min-width:901px){html.t1 #panel,html.t2 #panel{top:var(--tb,62px)}}@media(max-width:900px){html.t1 #gez,html.t2 #gez{top:var(--tb,58px)}}
html.hc{--p:#fff;--ink:#000;--mut:#1c1c1c;--acc:#7a1f00;--line:#000;--warn:#fff1b8;--bg:#fff;--k:#fff;--yer:#f0f0f0;--yesil:#e8f5e8;color-scheme:light}
html.hc[data-theme=dark]{--p:#000;--ink:#fff;--mut:#f2f2f2;--acc:#ffc2a8;--line:#fff;--warn:#332800;--bg:#000;--k:#000;--yer:#1a1a1a;--yesil:#0f2a12;color-scheme:dark}
@media(prefers-color-scheme:dark){html.hc:not([data-theme=light]){--p:#000;--ink:#fff;--mut:#f2f2f2;--acc:#ffc2a8;--line:#fff;--warn:#332800;--bg:#000;--k:#000;--yer:#1a1a1a;--yesil:#0f2a12;color-scheme:dark}}
html.hc button,html.hc input,html.hc select,html.hc #ara,html.hc #panel,html.hc #time,html.hc #bib,html.hc .pin,html.hc #entp,html.hc #konDur,html.hc #rotBar,html.hc #rotKart,html.hc #ayKart,html.hc #hos{border-width:2px}
html.hc #vin{display:none}html.hc .okn,html.hc h2.okd::after{color:var(--ink)}html.hc button[aria-pressed=true]{outline:2px solid var(--ink);outline-offset:-5px}
html.hc :focus-visible{outline:3px solid var(--acc)!important;outline-offset:2px}html.hc .mut,html.hc .k{opacity:1}
html.rm *,html.rm *::before,html.rm *::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}
.tpe{display:grid;gap:8px}.tpe .r{display:flex;gap:6px;flex-wrap:wrap;align-items:center}.tpe .r>span{flex:1 0 100%;font-weight:600}.tpe button{padding:6px 14px}.tpe button[aria-pressed=true]{background:var(--ink);color:var(--p)}`;
 const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
 const R=document.documentElement;
 // larger text makes the toolbar wrap onto more rows: keep the card and the place strip below it
 function fit(){const t=D3&&document.getElementById('top');if(!t||!a.t){R.style.removeProperty('--tb');return}R.style.setProperty('--tb',Math.ceil(t.getBoundingClientRect().bottom+8)+'px')}
 function apply(){R.classList.toggle('t1',a.t===1);R.classList.toggle('t2',a.t===2);R.classList.toggle('hc',!!a.c);R.classList.toggle('rm',!!a.m);window.tpRM=!!a.m;
  try{localStorage.setItem('tpA',JSON.stringify(a))}catch(e){}window.dispatchEvent(new Event('resize'));setTimeout(fit,60)}
 addEventListener('resize',()=>{if(a.t)fit()});addEventListener('load',()=>setTimeout(fit,300));
 const X={en:{h:'Reading',ts:'Text size',n:'Normal',l:'Large',xl:'Extra large',hc:'High contrast',rm:'Reduce motion'},tr:{h:'Okuma',ts:'Yazı boyutu',n:'Normal',l:'Büyük',xl:'Çok büyük',hc:'Yüksek karşıtlık',rm:'Hareketi azalt'},es:{h:'Lectura',ts:'Tamaño del texto',n:'Normal',l:'Grande',xl:'Muy grande',hc:'Alto contraste',rm:'Reducir movimiento'}};
 const tx=k=>(X[R.lang]||X.en)[k];
 window.tpEris={get:()=>Object.assign({},a),set:(k,v)=>{a[k]=v;apply();all.forEach(f=>f())},tx,
  build(el){const draw=()=>{const g=(k)=>`<button data-k="${k}" aria-pressed="${k==='t0'?a.t===0:k==='t1'?a.t===1:k==='t2'?a.t===2:k==='c'?!!a.c:!!a.m}">`;
   el.innerHTML=`<div class="tpe"><div class="r" role="group" aria-label="${tx('ts')}"><span>${tx('ts')}</span>${g('t0')}${tx('n')}</button>${g('t1')}${tx('l')}</button>${g('t2')}${tx('xl')}</button></div><div class="r">${g('c')}${tx('hc')}</button>${g('m')}${tx('rm')}</button></div></div>`;
   el.querySelectorAll('button').forEach(b=>b.onclick=()=>{const k=b.dataset.k;if(k[0]==='t')tpEris.set('t',+k[1]);else tpEris.set(k,a[k]?0:1)})};
   draw();all.push(draw);return draw}};
 const all=[];apply();
 if(!D3){const hd=document.querySelector('.hd'),dl=document.getElementById('dil');if(hd&&dl){const b=document.createElement('button');b.id='aa';b.textContent='Aa';b.setAttribute('aria-haspopup','dialog');b.setAttribute('aria-expanded','false');
  const pp=document.createElement('div');pp.id='aaP';pp.hidden=true;pp.setAttribute('role','dialog');pp.style.cssText='position:absolute;right:0;top:100%;margin-top:6px;z-index:50;background:var(--k,#fff);color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:12px 14px;box-shadow:0 8px 28px rgba(0,0,0,.28);width:min(320px,calc(100vw - 32px));box-sizing:border-box';
  hd.style.position='relative';dl.before(b);hd.append(pp);window.tpEris.build(pp);
  const lab=()=>{b.setAttribute('aria-label',tx('h'))};lab();all.push(lab);b.onclick=()=>{pp.hidden=!pp.hidden;b.setAttribute('aria-expanded',!pp.hidden)};
  addEventListener('keydown',e=>{if(e.key==='Escape'&&!pp.hidden){pp.hidden=true;b.setAttribute('aria-expanded','false');b.focus()}})}}
})();
