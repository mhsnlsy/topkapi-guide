// Live location on the 3D model. Everything runs on the device: the position is never sent anywhere.
// Pipeline: GPS fix -> metres (local ENU) -> plan pixels (similarity transform fitted to calibration points) -> scene.
// Calibration points come from kay/gps.json; ?kal=1 opens an on-site calibration panel that stores better ones on the device.
const GPS=/*GPS*/;
const KON={on:false,wid:null,raw:null,sm:null,pos:null,hd:null,pus:false,tak:false,dis:false,dist:0,reg:null,aday:null,son:{},rec:null,fit:null,yerel:false,ac:null,pend:false};
// ---- calibration maths (complex numbers as [re,im]) ----
const cx={mul:(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],div:(a,b)=>{const d=b[0]*b[0]+b[1]*b[1];return[(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d]},cj:a=>[a[0],-a[1]],add:(a,b)=>[a[0]+b[0],a[1]+b[1]],sub:(a,b)=>[a[0]-b[0],a[1]-b[1]]};
const kM=lat=>[111320*Math.cos(lat*Math.PI/180),110574];
function konBenzer(pts){
 pts=(pts||[]).filter(p=>isFinite(p.x)&&isFinite(p.y)&&isFinite(p.lat)&&isFinite(p.lon));if(pts.length<3)return null;
 const W=pts.map(p=>p.w>0?p.w:1),sw=W.reduce((a,b)=>a+b,0),lat0=pts.reduce((s,p,i)=>s+W[i]*p.lat,0)/sw,lon0=pts.reduce((s,p,i)=>s+W[i]*p.lon,0)/sw,m=kM(lat0);
 const zs=pts.map(p=>[p.x,-p.y]),ws=pts.map(p=>[(p.lon-lon0)*m[0],(p.lat-lat0)*m[1]]);
 const zm=[0,0],wm=[0,0];pts.forEach((p,i)=>{zm[0]+=W[i]*zs[i][0]/sw;zm[1]+=W[i]*zs[i][1]/sw;wm[0]+=W[i]*ws[i][0]/sw;wm[1]+=W[i]*ws[i][1]/sw});
 let num=[0,0],den=0;pts.forEach((p,i)=>{const dz=cx.sub(zs[i],zm),dw=cx.sub(ws[i],wm),t=cx.mul(dw,cx.cj(dz));num[0]+=W[i]*t[0];num[1]+=W[i]*t[1];den+=W[i]*(dz[0]*dz[0]+dz[1]*dz[1])});
 if(!(den>0))return null;
 const a=[num[0]/den,num[1]/den],b=cx.sub(wm,cx.mul(a,zm)),res=pts.map((p,i)=>{const q=cx.add(cx.mul(a,zs[i]),b),d=cx.sub(q,ws[i]);return Math.hypot(d[0],d[1])});
 const rms=Math.sqrt(res.reduce((s,r,i)=>s+W[i]*r*r,0)/sw);
 return{a,b,lat0,lon0,m,ppm:1/Math.hypot(a[0],a[1]),rms,res,pts};
}
// Local correction: the plan is hand-drawn, so one rotation+scale+shift cannot fit every corner.
// What the similarity transform misses at the calibration points is spread smoothly to their surroundings
// (Gaussian ridge regression; fades to zero away from the points). It is used only when leaving each point out
// in turn shows that it really predicts unseen places better.
function konCoz(M,v){const n=v.length,A=M.map((r,i)=>[...r,v[i]]);
 for(let c=0;c<n;c++){let k=c;for(let r=c+1;r<n;r++)if(Math.abs(A[r][c])>Math.abs(A[k][c]))k=r;[A[c],A[k]]=[A[k],A[c]];if(!A[c][c])return null;
  for(let r=0;r<n;r++)if(r!==c){const f=A[r][c]/A[c][c];if(f)for(let j=c;j<=n;j++)A[r][j]-=f*A[c][j]}}
 return A.map((r,i)=>r[n]/r[i])}
const konOlc=(F,p)=>[(p.lon-F.lon0)*F.m[0],(p.lat-F.lat0)*F.m[1]];
const konDuz=(F,x,y)=>cx.add(cx.mul(F.a,[x,-y]),F.b);
function konEk(F,x,y){const D=F.duz,G=F.guney;let e=0,n=0;
 if(G&&y>KON_Y0){const t=y-KON_Y0,h=x-KON_X0;e=t*(G.u[0]+G.v[0]*h);n=t*(G.u[1]+G.v[1]*h)}
 if(!D)return[e,n];const q=konDuz(F,x,y);
 D.q.forEach((c,i)=>{const k=Math.exp(-((q[0]-c[0])**2+(q[1]-c[1])**2)/(2*D.s*D.s));e+=k*D.e[i];n+=k*D.n[i]});return[e,n]}
function konDuzelt(F,s,l){
 const q=F.pts.map(p=>konDuz(F,p.x,p.y)),r=F.pts.map((p,i)=>cx.sub(konOlc(F,p),q[i]));
 const K=q.map((c,i)=>q.map((d,j)=>Math.exp(-((c[0]-d[0])**2+(c[1]-d[1])**2)/(2*s*s))+(i===j?l/(F.pts[i].w>0?F.pts[i].w:1):0)));
 const e=konCoz(K,r.map(v=>v[0])),n=konCoz(K,r.map(v=>v[1]));return e&&n?{s,l,q,e,n}:null}
// error (metres) at each point when it is left out of the fit; par = null tests the plain similarity transform
function konDisarda(pts,par){let top=0,sw=0;
 for(let i=0;i<pts.length;i++){const F=konBenzer(pts.filter((_,j)=>j!==i));if(!F)return Infinity;
  if(par){F.duz=konDuzelt(F,par[0],par[1]);if(!F.duz)return Infinity}
  const p=pts[i],w=p.w>0?p.w:1,d=cx.sub(cx.add(konDuz(F,p.x,p.y),konEk(F,p.x,p.y)),konOlc(F,p));top+=w*(d[0]*d[0]+d[1]*d[1]);sw+=w}
 return Math.sqrt(top/sw)}
function konCekirdek(pts){
 const F=konBenzer(pts);if(!F||F.pts.length<6||F.pts.length>40)return F;
 const duzsuz=konDisarda(F.pts,null);let en=duzsuz,par=null;
 for(const s of[60,100,160])for(const l of[.1,.3,1]){const d=konDisarda(F.pts,[s,l]);if(d<en){en=d;par=[s,l]}}
 if(par&&en<duzsuz*.85){F.duz=konDuzelt(F,par[0],par[1]);if(F.duz)F.rms=en}
 return F}
// The First Courtyard (south of the Gate of Salutation) is drawn at about half the scale of the rest of the plan.
// So the fit is made on the points north of that gate, and south of it an extra stretch, fitted to the points there,
// grows from zero at the gate: metres += t*(u + v*(x-727)), t = plan pixels south of the gate.
const KON_Y0=2278,KON_X0=727;
function konGuney(F,alt){let a=0,b=0,c=0;const g=[[0,0],[0,0]];
 alt.forEach(p=>{const t=p.y-KON_Y0,k=[t,t*(p.x-KON_X0)],r=cx.sub(konOlc(F,p),cx.add(konDuz(F,p.x,p.y),konEk(F,p.x,p.y)));
  a+=k[0]*k[0];b+=k[0]*k[1];c+=k[1]*k[1];for(let i=0;i<2;i++){g[i][0]+=k[i]*r[0];g[i][1]+=k[i]*r[1]}});
 if(!(a>0))return null;
 const d=a*c-b*b;if(!(d>1e-9*a*c))return{u:[g[0][0]/a,g[0][1]/a],v:[0,0]};// one point: stretch along the courtyard only
 return{u:[(c*g[0][0]-b*g[1][0])/d,(c*g[0][1]-b*g[1][1])/d],v:[(a*g[1][0]-b*g[0][0])/d,(a*g[1][1]-b*g[0][1])/d]}}
function konUydur(pts){
 pts=(pts||[]).filter(p=>isFinite(p.x)&&isFinite(p.y)&&isFinite(p.lat)&&isFinite(p.lon));
 const ust=pts.filter(p=>p.y<=KON_Y0+20),alt=pts.filter(p=>p.y>KON_Y0+20&&p.x>=300);
 const F=ust.length>=3?konCekirdek(ust):null;if(!F)return konCekirdek(pts);
 if(alt.length)F.guney=konGuney(F,alt);
 F.pts=pts;F.res=pts.map(p=>{const d=cx.sub(cx.add(konDuz(F,p.x,p.y),konEk(F,p.x,p.y)),konOlc(F,p));return Math.hypot(d[0],d[1])});
 return F}
function konYukle(){let y=null;try{y=JSON.parse(localStorage.getItem('tpKal'))}catch(e){}
 if(Array.isArray(y)&&y.length>=3){// points recorded on this device; if none is in the First Courtyard, the shipped ones there still apply
  const g=p=>p.y>KON_Y0+20,f=konUydur(y.some(g)?y:y.concat(GPS.pts.filter(g)));if(f){KON.fit=f;KON.yerel=true;return}}
 KON.fit=konUydur(GPS.pts);KON.yerel=false}
konYukle();
const konPlana=(lat,lon,F=KON.fit)=>{const t=[(lon-F.lon0)*F.m[0],(lat-F.lat0)*F.m[1]],z=cx.div(cx.sub(t,F.b),F.a);let p=[z[0],-z[1]];
 if(F.duz||F.guney){const f=(x,y)=>cx.sub(cx.add(konDuz(F,x,y),konEk(F,x,y)),t);
  for(let i=0;i<20;i++){const r=f(p[0],p[1]);if(Math.hypot(r[0],r[1])<.05)break;
   const a=cx.sub(f(p[0]+1,p[1]),r),b=cx.sub(f(p[0],p[1]+1),r),d=a[0]*b[1]-a[1]*b[0];if(!d)break;
   p=[p[0]-(r[0]*b[1]-r[1]*b[0])/d,p[1]-(a[0]*r[1]-a[1]*r[0])/d]}}
 return p};
const konEnlem=(x,y,F=KON.fit)=>{const w=cx.add(konDuz(F,x,y),konEk(F,x,y));return[F.lat0+w[1]/F.m[1],F.lon0+w[0]/F.m[0]]};
// bearing (deg clockwise from north) -> direction on the plan (x right, y down)
const konYonu=b=>{const t=b*Math.PI/180,z=cx.div([Math.sin(t),Math.cos(t)],KON.fit.a),n=Math.hypot(z[0],z[1])||1;return[z[0]/n,-z[1]/n]};
const konBolge=p=>inP(p,V.HP)?'HG':inP(p,V.G.tc)?'TC':inP(p,V.G.fc)?'FC':inP(p,[[0,2215],[1440,2215],[1440,3300],[0,3300]])?'BC':inP(p,V.G.av)?'AV':null;
const konBolgeAd=k=>Tt({HG:'gH',TC:'g3',FC:'g4',BC:'g1',AV:'g2'}[k]);
const konM=(a,b)=>{const p=konEnlem(a[0],a[1]),q=konEnlem(b[0],b[1]),m=KON.fit.m;return Math.hypot((p[1]-q[1])*m[0],(p[0]-q[0])*m[1])};
// ---- scene objects ----
const KG=new THREE.Group();KG.visible=false;KG.position.y=3;sc.add(KG);
const kMat=(c,o)=>new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,depthTest:false,depthWrite:false,side:THREE.DoubleSide});
const kDisk=new THREE.Mesh(new THREE.CircleGeometry(1,48),kMat(0x2f7bff,.13)),kRing=new THREE.Mesh(new THREE.RingGeometry(.97,1,64),kMat(0x2f7bff,.75));
[kDisk,kRing].forEach(m=>{m.rotation.x=-Math.PI/2;m.renderOrder=998;KG.add(m)});
const kYon=new THREE.Group(),kKoni=new THREE.Mesh(new THREE.CircleGeometry(80,24,-Math.PI/6,Math.PI/3),kMat(0x2f7bff,.42));kKoni.rotation.x=-Math.PI/2;kKoni.renderOrder=999;kYon.add(kKoni);kYon.visible=false;KG.add(kYon);
// ---- DOM ----
const ke=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
const kst=ke('style','',`#ben{position:absolute;left:0;top:0;width:0;height:0;z-index:3;pointer-events:none;display:none}#ben i{position:absolute;left:-9px;top:-9px;width:18px;height:18px;border-radius:50%;background:#2f7bff;border:3px solid #fff;box-shadow:0 1px 6px rgba(0,0,0,.45)}#ben i:after{content:"";position:absolute;inset:-12px;border-radius:50%;border:2px solid rgba(47,123,255,.55);animation:benN 2s ease-out infinite}@keyframes benN{from{transform:scale(.4);opacity:1}to{transform:scale(1.3);opacity:0}}@media(prefers-reduced-motion:reduce){#ben i:after{animation:none}}
#konBox{position:absolute;left:12px;right:12px;top:110px;z-index:5;display:flex;flex-direction:column;align-items:center;gap:6px;pointer-events:none}#konBox>*{pointer-events:auto}@media(min-width:901px){#konBox{left:374px}}
#konDur{max-width:100%;box-sizing:border-box;background:var(--p);border:1px solid var(--line);border-radius:16px;padding:6px 10px;box-shadow:var(--sh);font-size:13px;display:flex;gap:4px 6px;align-items:center;flex-wrap:wrap;justify-content:center}#konDur[hidden],#konYakin[hidden],#konIpucu[hidden],#konSor[hidden],#kal[hidden]{display:none}
#konDur .tx{font-weight:600;flex:1 0 100%;text-align:center}#konDur .tx small{font-weight:400;color:var(--mut)}#konDur button{padding:3px 9px;font-size:12px;min-height:0}@media(pointer:coarse){#konDur button{min-height:30px}}
#konYakin{width:min(360px,100%);max-height:46vh;overflow:auto;box-sizing:border-box;background:var(--p);border:1px solid var(--line);border-radius:16px;padding:8px;box-shadow:var(--sh)}
#konYakin h4{margin:2px 6px 6px;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}#konYakin .r{display:flex;gap:8px;align-items:center;width:100%;text-align:left;border:0;border-radius:10px;background:transparent;padding:7px 8px}#konYakin .r b{flex:none;min-width:26px;text-align:center;border-radius:999px;background:var(--ink);color:var(--p);font-size:11px;padding:1px 6px}#konYakin .r span{flex:1;min-width:0}#konYakin .r i{flex:none;font-style:normal;color:var(--mut);font-size:12px}#konYakin .r:hover{background:rgba(127,127,127,.14)}#konYakin p{margin:6px;color:var(--mut)}
#konIpucu,#konSor{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:7;width:min(430px,calc(100% - 24px));box-sizing:border-box;background:var(--p);border:1px solid var(--line);border-radius:18px;padding:12px 14px;box-shadow:0 10px 34px rgba(20,28,40,.3)}#konIpucu .a{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}#konIpucu .a button,#konSor button{padding:6px 14px}#konIpucu .a .p,#konSor .p{background:var(--acc);border-color:var(--acc);color:#fff;font-weight:600}#konSor h2{margin:0 0 6px;font:700 18px/1.25 Georgia,serif}#konSor p{margin:0 0 10px}#konSor .a{display:flex;gap:8px}
#kal{position:absolute;right:max(12px,env(safe-area-inset-right,0px));top:110px;z-index:60;width:min(340px,calc(100% - 24px));max-height:70vh;overflow:auto;box-sizing:border-box;background:var(--p);border:1px solid var(--line);border-radius:16px;padding:12px 14px;box-shadow:0 10px 34px rgba(20,28,40,.3);font-size:13px}#kal h3{margin:0 0 6px;font-size:15px}#kal .a{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}#kal .a button{padding:5px 12px}#kal ol{margin:6px 0;padding-left:20px}#kal li{margin:2px 0}#kal .k{color:var(--mut)}@media(max-width:900px){#kal{left:12px;width:auto;padding:8px 12px;max-height:45vh}#kal>p.k{display:none}#kal h3{margin:0 0 2px}}`);
document.head.appendChild(kst);
const ben=ke('div','');ben.id='ben';ben.appendChild(ke('i'));$('app').after(ben);
const konDur=ke('div');konDur.id='konDur';konDur.hidden=true;konDur.setAttribute('role','status');
konDur.innerHTML='<span class="tx" id="konTx"></span><button id="konOrt"></button><button id="konTak" aria-pressed="false"></button><button id="konYk" aria-pressed="false"></button><button id="konPus" aria-pressed="false"></button><button id="konKp"></button>';
const konYakin=ke('div');konYakin.id='konYakin';konYakin.hidden=true;
const konIpucu=ke('div');konIpucu.id='konIpucu';konIpucu.hidden=true;konIpucu.setAttribute('role','status');
const konSor=ke('div');konSor.id='konSor';konSor.hidden=true;konSor.setAttribute('role','dialog');konSor.setAttribute('aria-labelledby','konSorB');
konSor.innerHTML='<h2 id="konSorB"></h2><p id="konSorT"></p><div class="a"><button class="p" id="konEv"></button><button id="konHay"></button></div>';
const konBox=ke('div');konBox.id='konBox';konBox.append(konDur,konYakin);document.body.append(konBox,konIpucu,konSor);
(function(){const f=()=>window.konYerles&&konYerles();const w=()=>{const b=document.getElementById('sesBar');if(b)new MutationObserver(f).observe(b,{attributes:true,childList:true,subtree:true});const t=document.getElementById('top');if(t)new MutationObserver(f).observe(t,{attributes:true,attributeFilter:['class']})};addEventListener('load',()=>setTimeout(w,1200))})();
function konYerles(){const r=e=>e&&e.offsetHeight?e.getBoundingClientRect().bottom:0;let y=Math.max(r($('top')),innerWidth<=900?Math.max(r($('gez')),r(document.getElementById('sesAna'))):0);y=Math.max(y,r(document.getElementById('sesBar')));
 if(typeof kal!=='undefined'){kal.style.top=Math.round(Math.max(r($('top')),innerWidth<=900?r($('gez')):0)+6)+'px';if(!kal.hidden)y=Math.max(y,r(kal))}
 konBox.style.top=Math.round(y+6)+'px'}
addEventListener('resize',konYerles);
const q$=i=>document.getElementById(i);
// ---- text ----
const fmtM=m=>m>=1000?(m/1000).toFixed(1).replace('.',L==='en'?'.':',')+' km':Math.round(m/(m>200?10:1))*(m>200?10:1)+' m';
function konCiz(){
 konYerles();
 q$('konOrt').textContent=Tt('kOrt');q$('konTak').textContent=Tt('kTak');q$('konYk').textContent=Tt('kYk');q$('konPus').textContent='🧭 '+Tt('kPus');q$('konKp').textContent=Tt('kKp');
 q$('konTak').setAttribute('aria-pressed',KON.tak);q$('konYk').setAttribute('aria-pressed',!konYakin.hidden);q$('konPus').setAttribute('aria-pressed',KON.pus);
 q$('konSorB').textContent=Tt('kSorB');q$('konSorT').textContent=Tt('kSorT');q$('konEv').textContent=Tt('kEv');q$('konHay').textContent=Tt('kHay');
 const tx=q$('konTx');let h;
 if(!KON.pos)h=Tt(KON.hata||'kBekle');
 else if(KON.dis)h=Tt('kDisari')(fmtM(KON.dist));
 else{const yk=konYakinlar(1)[0],prec=konPrecise(),a=Math.round(Math.sqrt(KON.sm.v));
  h=yk&&yk.m<=(prec?30:60)?Tt('kYakin')(kisa(isim(yk.o))):KON.reg?Tt('kAv')(konBolgeAd(KON.reg)):Tt('kSaray');
  h+=' <small>±'+Math.max(a,3)+' m'+(prec?'':' · '+Tt('kYakl'))+'</small>'}
 tx.innerHTML=h;
 const dis=!KON.pos||KON.dis;q$('konOrt').disabled=dis;q$('konTak').disabled=dis;q$('konYk').disabled=dis;
 q$('konPus').hidden=!(window.DeviceOrientationEvent);
 if(!konYakin.hidden)konListe();
 if(!kal.hidden)kalCiz();
}
const konPrecise=()=>!!(KON.fit&&KON.fit.rms<=22&&KON.sm&&Math.sqrt(KON.sm.v)<=30);
function konYakinlar(n){
 if(!KON.pos||KON.dis)return[];const px=KON.pos,out=[];
 Y.forEach(o=>{if(durum(o)===0)return;const d=konM([o.mer.x+690,o.mer.z+1200],px);out.push({o,m:d})});
 out.sort((a,b)=>a.m-b.m);return out.slice(0,n)}
function konListe(){
 const L2=konYakinlar(7).filter(r=>r.m<=140);
 konYakin.innerHTML='<h4>'+Tt('kListe')+'</h4>'+(L2.length?'':'<p>'+Tt('kYokY')+'</p>');
 L2.forEach(({o,m})=>{const b=ke('button','r','<b></b><span></span><i></i>');b.firstChild.textContent=o.no||'·';b.children[1].textContent=kisa(isim(o));b.children[2].textContent=fmtM(m);
  b.onclick=()=>{konYakin.hidden=true;konCiz();konAcYapi(o)};konYakin.appendChild(b)})}
function konAcYapi(o,uc){if(durum(o)===0)donemSec(0);sec_(o,uc);$('panel').hidden=false;$('bBilgi').setAttribute('aria-pressed',true)}
// ---- toast ----
let kIpT=0;
function konIpucuGoster(tx,acts,ms=14000,tur=''){clearTimeout(kIpT);konIpucu.dataset.t=tur;konIpucu.innerHTML='<div></div><div class="a"></div>';konIpucu.firstChild.textContent=tx;
 acts.forEach(([t,f,p])=>{const b=ke('button',p?'p':'');b.textContent=t;b.onclick=()=>{konIpucu.hidden=true;f&&f()};konIpucu.lastChild.appendChild(b)});
 konIpucu.hidden=false;kIpT=setTimeout(()=>{konIpucu.hidden=true},ms)}
const kartAcik=()=>!$('panel').hidden&&!!(sec||hg||ag);
function konOner(p,prec){
 if(!prec||kartAcik()||(!konIpucu.hidden&&konIpucu.dataset.t==='o'))return;const now=Date.now(),yk=konYakinlar(1)[0];
 if(yk&&yk.m<=20){if(KON.aday&&KON.aday.o===yk.o)KON.aday.n++;else KON.aday={o:yk.o,n:1};
  const k='o'+(yk.o.no||yk.o.k||yk.o.ad);
  if(KON.aday.n>=2&&(!KON.son[k]||now-KON.son[k]>6e5)&&now-(KON.son.g||0)>3e4){KON.son[k]=KON.son.g=now;const o=yk.o,s=document.querySelector('#panel .ses button');
   konIpucuGoster(Tt('kIp')(kisa(isim(o))),[[Tt('kAc'),()=>konAcYapi(o),true],[Tt('kDin'),()=>{konAcYapi(o);setTimeout(()=>{const b=document.querySelector('#panel .ses button');b&&b.click()},250)}],['✕',()=>{KON.son[k]=now+18e5}]],14000,'o');return}}
 else KON.aday=null;
 const r=KON.reg;if(r&&('r'+r)!==KON.sonR&&konIpucu.hidden){const k='r'+r;KON.sonR=k;if(!KON.son[k]||now-KON.son[k]>9e5){KON.son[k]=now;
  konIpucuGoster(Tt('kAvIp')(konBolgeAd(r)),[[Tt('kAc'),()=>r==='HG'?haremAc():avluAc(r,true),true],['✕']],10000)}}}
// ---- fixes ----
function konFix(lat,lon,acc,hd,spd){
 const F=KON.fit;if(!F)return;acc=Math.max(3,+acc||50);const t=performance.now(),e=(lon-F.lon0)*F.m[0],n=(lat-F.lat0)*F.m[1];KON.raw={lat,lon,acc,t};
 if(KON.rec)KON.rec.l.push({lat,lon,acc});
 let s=KON.sm;if(!s)s=KON.sm={e,n,v:acc*acc,t};
 else{const dt=Math.max(0,(t-s.t)/1000);s.v+=dt*9;const d=Math.hypot(e-s.e,n-s.n);
  if(dt>10||d>Math.max(40,5*Math.sqrt(s.v+acc*acc))){s.e=e;s.n=n;s.v=acc*acc}// after a pause or a jump, trust the new fix
  else{const K=s.v/(s.v+acc*acc);s.e+=K*(e-s.e);s.n+=K*(n-s.n);s.v*=1-K}s.t=t}
 const ll=[F.lat0+s.n/F.m[1],F.lon0+s.e/F.m[0]],p=konPlana(ll[0],ll[1]);KON.pos=p;
 const bx=Math.max(0,-250-p[0],p[0]-1650),by=Math.max(0,-250-p[1],p[1]-3550);KON.dis=bx>0||by>0||isNaN(p[0]);
 KON.dist=Math.hypot(Math.max(0,-p[0],p[0]-1380),Math.max(0,-p[1],p[1]-3300))/F.ppm;
 if(!KON.pus&&spd>1&&hd!=null&&!isNaN(hd))KON.hd=hd;
 const reg=KON.dis?null:konBolge(p);KON.reg=reg;
 konMark();konCiz();if(!KON.dis){konOner(p,konPrecise());if(KON.tak&&!H1)konOrtala(true)}}
function konMark(){
 const p=KON.pos;if(!p||KON.dis){KG.visible=false;ben.style.display='none';kirli=true;return}
 KG.visible=true;KG.position.x=X(p[0]);KG.position.z=Z(p[1]);
 const r=Math.min(700,Math.max(14,Math.hypot(Math.sqrt(KON.sm.v),KON.fit.rms)*KON.fit.ppm));kDisk.scale.set(r,r,1);kRing.scale.set(r,r,1);
 if(KON.hd!=null){const d=konYonu(KON.hd);kYon.rotation.y=Math.atan2(-d[1],d[0]);kYon.visible=true}else kYon.visible=false;
 kirli=true;benYer()}
const kv=new THREE.Vector3();
function benYer(){if(!KG.visible){ben.style.display='none';return}kv.set(KG.position.x,KG.position.y,KG.position.z).project(cam);
 if(kv.z>1){ben.style.display='none';return}ben.style.display='block';ben.style.transform='translate('+((kv.x+1)/2*innerWidth)+'px,'+((1-kv.y)/2*innerHeight)+'px)'}
function konOrtala(yumusak){const p=KON.pos;if(!p||KON.dis)return;git(new THREE.Vector3(X(p[0]),0,Z(p[1])),Math.min(uz,yumusak?Math.max(uz,600):650))}
// ---- compass ----
let kPusT=0;
function konPusulaOlay(e){let h=null;if(typeof e.webkitCompassHeading==='number')h=e.webkitCompassHeading;else if(e.alpha!=null&&e.beta!=null&&e.gamma!=null&&(e.absolute||e.type==='deviceorientationabsolute')){
  const d=Math.PI/180,x=e.beta*d,y=e.gamma*d,z=e.alpha*d,cY=Math.cos(y),cZ=Math.cos(z),sX=Math.sin(x),sY=Math.sin(y),sZ=Math.sin(z),Vx=-cZ*sY-sZ*sX*cY,Vy=-sZ*sY+cZ*sX*cY;h=Math.atan2(Vx,Vy)*180/Math.PI;if(h<0)h+=360}
 if(h==null||isNaN(h))return;const t=performance.now();if(t-kPusT<100)return;kPusT=t;
 if(KON.hd!=null&&KON.pus){let dd=h-KON.hd;dd=((dd+540)%360)-180;if(Math.abs(dd)<3)return;h=(KON.hd+dd*.4+360)%360}
 KON.hd=h;konMark()}
async function konPusula(a){
 if(a){try{if(window.DeviceOrientationEvent&&DeviceOrientationEvent.requestPermission){const r=await DeviceOrientationEvent.requestPermission();if(r!=='granted')return}}catch(e){return}
  KON.pus=true;addEventListener('deviceorientationabsolute',konPusulaOlay,true);addEventListener('deviceorientation',konPusulaOlay,true)}
 else{KON.pus=false;removeEventListener('deviceorientationabsolute',konPusulaOlay,true);removeEventListener('deviceorientation',konPusulaOlay,true);KON.hd=null;konMark()}
 konCiz()}
// ---- start / stop ----
function konHata(e){
 if(e.code===1){konKapat();konIpucuGoster(Tt('kRed'),[['OK']],9000)}
 else if(e.code===2){KON.hata='kYok2';konCiz()}
 else{KON.hata=KON.pos?null:'kSinyal';konCiz()}}
function konBaslat(){
 if(KON.on)return;KON.on=true;KON.hata=null;konBtn(true);konDur.hidden=false;konYerles();konCiz();
 KON.wid=navigator.geolocation.watchPosition(p=>{KON.hata=null;konFix(p.coords.latitude,p.coords.longitude,p.coords.accuracy,p.coords.heading,p.coords.speed)},konHata,{enableHighAccuracy:true,maximumAge:1000,timeout:25000})}
function konKapat(){
 if(KON.wid!=null)navigator.geolocation.clearWatch(KON.wid);KON.wid=null;KON.on=false;KON.sm=null;KON.pos=null;KON.raw=null;KON.reg=null;KON.sonR=null;KON.aday=null;KON.tak=false;KON.hd=null;
 if(KON.pus)konPusula(false);konDur.hidden=true;konYakin.hidden=true;konIpucu.hidden=true;KG.visible=false;ben.style.display='none';kirli=true;konBtn(false)}
function konAc(){
 if(KON.on){konKapat();return}
 if(!window.isSecureContext||!navigator.geolocation){konIpucuGoster(Tt('kYok'),[['OK']],9000);return}
 const sor=()=>{konSor.hidden=false;konCiz();q$('konEv').focus()};
 if(navigator.permissions&&navigator.permissions.query)navigator.permissions.query({name:'geolocation'}).then(r=>r.state==='granted'?konBaslat():sor(),sor);else sor()}
function konBtn(a){document.querySelectorAll('.konb').forEach(b=>b.setAttribute('aria-pressed',a))}
document.querySelectorAll('.konb').forEach(b=>b.onclick=e=>{e.stopPropagation();konAc()});
q$('konEv').onclick=()=>{konSor.hidden=true;konBaslat()};q$('konHay').onclick=()=>{konSor.hidden=true};
q$('konKp').onclick=konKapat;q$('konOrt').onclick=()=>konOrtala(false);
q$('konTak').onclick=()=>{KON.tak=!KON.tak;if(KON.tak)konOrtala(false);konCiz()};
q$('konYk').onclick=()=>{konYakin.hidden=!konYakin.hidden;konCiz()};
q$('konPus').onclick=()=>konPusula(!KON.pus);
el_.addEventListener('pointerdown',()=>{if(KON.tak){KON.tak=false;konCiz()}},true);
function konDil(){konCiz();if(!kal.hidden)kalCiz()}
// ---- on-site calibration (?kal=1) ----
const kal=ke('div');kal.id='kal';kal.hidden=true;document.body.appendChild(kal);
function kalKayit(){let y=[];try{y=JSON.parse(localStorage.getItem('tpKal'))||[]}catch(e){}return Array.isArray(y)?y:[]}
function kalYaz(y){try{localStorage.setItem('tpKal',JSON.stringify(y))}catch(e){}konYukle();KON.sm=null;if(KON.raw)konFix(KON.raw.lat,KON.raw.lon,KON.raw.acc);konCiz()}
function kalCiz(){
 const y=kalKayit(),F=KON.fit;
 kal.innerHTML='<h3></h3><p class="k"></p><div class="a"></div><div id="kalS" class="k"></div><ol></ol><div class="a"></div>';
 kal.firstChild.textContent=Tt('kalB');kal.children[1].textContent=Tt('kalAd');
 const bt=(p,t,f)=>{const b=ke('button');b.textContent=t;b.onclick=f;p.appendChild(b);return b};
 const a1=kal.children[2];const kb=bt(a1,Tt('kalKay'),kalKaydet);kb.disabled=!(sec&&sec.mer&&KON.raw);if(!KON.raw)bt(a1,Tt('kalAc'),()=>{if(!KON.on)konAc()});
 q$('kalS').textContent=(KON.rec?Tt('kalSur')(KON.rec.l.length):KON.kalYok?Tt('kalYok'):!KON.raw?Tt('kalGps'):sec&&sec.mer?'→ '+kisa(isim(sec)):Tt('kalSec'))+' · '+(F?Tt('kalHata')(Math.round(F.rms))+(KON.yerel?'':' ('+Tt('kalVar')+')'):'');
 const ol=kal.children[4];y.forEach((p,i)=>{const li=ke('li');const r=KON.yerel&&F&&F.res?F.res[i]:null;li.textContent=p.n+' · ±'+Math.round(p.acc||0)+' m'+(r!=null?' · Δ'+Math.round(r)+' m':'');const x=ke('button');x.textContent='✕';x.style.marginLeft='6px';x.style.padding='0 7px';x.onclick=()=>{const z=kalKayit();z.splice(i,1);kalYaz(z)};li.appendChild(x);ol.appendChild(li)});
 const a2=kal.lastChild;bt(a2,Tt('kalKop'),async()=>{const t=JSON.stringify(kalKayit().map(p=>({n:p.n,x:p.x,y:p.y,lat:+p.lat.toFixed(7),lon:+p.lon.toFixed(7),w:1})));try{await navigator.clipboard.writeText(t);q$('kalS').textContent=Tt('kalKopt')}catch(e){prompt('Copy',t)}});
 bt(a2,Tt('kalSil'),()=>{kalYaz([])});bt(a2,Tt('kalKap'),()=>{kal.hidden=true;konYerles()});konYerles()}
function kalKaydet(){
 if(!sec||!sec.mer||!KON.raw||KON.rec)return;const o=sec;KON.kalYok=false;KON.rec={l:[]};kalCiz();
 setTimeout(()=>{const l=KON.rec.l;KON.rec=null;KON.kalYok=!l.length;if(!l.length){kalCiz();return}
  let sw=0,la=0,lo=0;l.forEach(r=>{const w=1/(r.acc*r.acc);sw+=w;la+=w*r.lat;lo+=w*r.lon});
  const acc=Math.max(3,Math.sqrt(1/sw)),y=kalKayit();y.push({n:kisa(isim(o)),x:Math.round(o.mer.x+690),y:Math.round(o.mer.z+1200),lat:la/sw,lon:lo/sw,acc,w:Math.min(4,25/(acc*acc))+.05});kalYaz(y)},8000)}
// keep the panel in step with the selected building and the GPS state (the buttons enable themselves)
let kalSig='';setInterval(()=>{if(kal.hidden||KON.rec)return;const g=(sec&&sec.no)+'|'+!!(sec&&sec.mer)+'|'+!!KON.raw+'|'+!!KON.kalYok;if(g!==kalSig){kalSig=g;kalCiz()}},400);
if(/[?&#]kal(=1|\b)/.test(location.search+location.hash)){kal.hidden=false;kalCiz()}
// test / demo hook: feed a position without the GPS
window.tpKon={fix:(lat,lon,acc,hd,spd)=>{if(!KON.on){KON.on=true;konBtn(true);konDur.hidden=false}konFix(lat,lon,acc,hd,spd)},toPlan:konPlana,toLatLon:konEnlem,state:()=>({on:KON.on,pos:KON.pos,dis:KON.dis,dist:KON.dist,reg:KON.reg,rms:KON.fit&&KON.fit.rms,ppm:KON.fit&&KON.fit.ppm,hd:KON.hd,tak:KON.tak,vis:KG.visible,yerel:KON.yerel}),calibrate:y=>kalYaz(y)};
