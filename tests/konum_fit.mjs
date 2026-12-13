// Calibration maths without a browser: the local correction must help on a distorted plan and stay off otherwise.
import fs from 'fs';
const src=fs.readFileSync('kay/konum.js','utf8');
const math=src.slice(src.indexOf('// ---- calibration maths'),src.indexOf('function konYukle'))+src.slice(src.indexOf('const konPlana'),src.indexOf('// bearing'));
const {konUydur,konBenzer,konPlana,konEnlem}=new Function('KON',math+';return{konUydur,konBenzer,konPlana,konEnlem}')({fit:null});
let ok=true;const chk=(n,c,i='')=>{ok&&=!!c;console.log((c?'PASS ':'FAIL ')+n,i)};
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,gauss=()=>Math.sqrt(-2*Math.log(rnd()))*Math.cos(2*Math.PI*rnd());
const lat0=41.0122,lon0=28.9833,mLat=110574,mLon=111320*Math.cos(lat0*Math.PI/180),ppm=2.8;
// truth: plan pixel -> metres, optionally with a smooth drawing error of up to ~25 m
const truth=(x,y,boz)=>{let e=(x-600)/ppm,n=-(y-1600)/ppm;if(boz){e+=25*Math.sin(y/350);n+=18*Math.cos(x/250+y/600)}return[lat0+n/mLat,lon0+e/mLon]};
const nok=[[1100,500],[700,1700],[727,2278],[505,1581],[544,274],[1237,152],[800,1200],[250,900],[900,2600],[300,2300]];
const pts=(boz,noise)=>nok.map(([x,y])=>{const[lat,lon]=truth(x,y,boz);return{x,y,lat:lat+gauss()*noise/mLat,lon:lon+gauss()*noise/mLon,w:1}});
const test=[[600,800],[600,1900],[500,2100],[700,500],[900,1500],[400,1300],[650,1700]];
const err=(F,boz)=>Math.sqrt(test.reduce((s,[x,y])=>{const[lat,lon]=truth(x,y,boz),p=konPlana(lat,lon,F);return s+((p[0]-x)**2+(p[1]-y)**2)/ppm**2},0)/test.length);
const P=pts(true,3),A=konBenzer(P),B=konUydur(P);
chk('distorted plan: correction is used',B.duz,'');
chk('distorted plan: unseen places are closer',err(B,true)<err(A,true)*.7,`${err(A,true).toFixed(1)} m -> ${err(B,true).toFixed(1)} m`);
chk('reported error is not optimistic',B.rms>=err(B,true)*.5,`reported ${B.rms.toFixed(1)} m`);
const q=konPlana(...konEnlem(640,1750,B),B);chk('plan -> GPS -> plan round trip',Math.hypot(q[0]-640,q[1]-1750)<1,q);
const C=konUydur(pts(false,4));chk('undistorted plan with GPS noise: stays close to truth',err(C,false)<6,`${err(C,false).toFixed(1)} m, correction ${C.duz?'on':'off'}`);
chk('fewer than 6 points: plain transform',!konUydur(P.slice(0,5)).duz);
const S=JSON.parse(fs.readFileSync('kay/gps.json','utf8')).pts,G=konUydur(S);
const hata=S.map((p,i)=>`${p.n} ${G.res[i].toFixed(0)}`).join(', ');
chk('shipped points: First Courtyard is stretched separately',G.guney);
chk('shipped points: every one within 15 m',Math.max(...G.res)<15,hata);
for(const p of S){const q=konPlana(p.lat,p.lon,G);chk('  GPS -> plan near '+p.n,Math.hypot(q[0]-p.x,q[1]-p.y)<80,q.map(Math.round))}
let geri=0;for(let y=100;y<=3300;y+=100)for(const x of[300,600,900]){const q=konPlana(...konEnlem(x,y,G),G);geri=Math.max(geri,Math.hypot(q[0]-x,q[1]-y))}
chk('plan -> GPS -> plan round trip over the whole palace',geri<1,geri.toFixed(2));
const i=konEnlem(727,2277,G),j=konEnlem(727,2279,G);chk('no jump at the gate',Math.hypot((i[0]-j[0])*mLat,(i[1]-j[1])*mLon)<2);
console.log(ok?'ALL OK':'SOME FAILED');process.exit(ok?0:1);
