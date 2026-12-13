// Calibration maths without a browser: the local correction must help on a distorted plan and stay off otherwise.
import fs from 'fs';
const src=fs.readFileSync('kay/konum.js','utf8');
const math=src.slice(src.indexOf('// ---- calibration maths'),src.indexOf('function konYukle'))+src.slice(src.indexOf('const konPlana'),src.indexOf('// bearing'));
const {konUydur,konBenzer,konPlana,konEnlem}=new Function('KON',math+';return{konUydur,konBenzer,konPlana,konEnlem}')({fit:null});
let ok=true;const chk=(n,c,i='')=>{ok&&=!!c;console.log((c?'PASS ':'FAIL ')+n,i)};
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647,gauss=()=>Math.sqrt(-2*Math.log(rnd()))*Math.cos(2*Math.PI*rnd());
const lat0=41.0122,lon0=28.9833,mLat=110574,mLon=111320*Math.cos(lat0*Math.PI/180),ppm=2.8;
// truth: plan pixel -> metres, optionally with a smooth drawing error of up to ~25 m
const truth=(x,y,boz)=>{let e=(x-600)/ppm,n=-(y-1600)/ppm;if(boz){e+=25*Math.sin(y/700);n+=18*Math.cos(x/400+y/900)}return[lat0+n/mLat,lon0+e/mLon]};
const nok=[[448,2975],[716,3284],[727,2278],[505,1581],[544,274],[1237,152],[800,1200],[250,900],[900,2600],[300,2300]];
const pts=(boz,noise)=>nok.map(([x,y])=>{const[lat,lon]=truth(x,y,boz);return{x,y,lat:lat+gauss()*noise/mLat,lon:lon+gauss()*noise/mLon,w:1}});
const test=[[600,800],[600,1900],[500,2600],[700,500],[900,1500],[400,1300],[650,3000]];
const err=(F,boz)=>Math.sqrt(test.reduce((s,[x,y])=>{const[lat,lon]=truth(x,y,boz),p=konPlana(lat,lon,F);return s+((p[0]-x)**2+(p[1]-y)**2)/ppm**2},0)/test.length);
const P=pts(true,3),A=konBenzer(P),B=konUydur(P);
chk('distorted plan: correction is used',B.duz,'');
chk('distorted plan: unseen places are closer',err(B,true)<err(A,true)*.7,`${err(A,true).toFixed(1)} m -> ${err(B,true).toFixed(1)} m`);
chk('reported error is not optimistic',B.rms>=err(B,true)*.5,`reported ${B.rms.toFixed(1)} m`);
const q=konPlana(...konEnlem(640,1750,B),B);chk('plan -> GPS -> plan round trip',Math.hypot(q[0]-640,q[1]-1750)<1,q);
const C=konUydur(pts(false,4));chk('undistorted plan with GPS noise: stays close to truth',err(C,false)<6,`${err(C,false).toFixed(1)} m, correction ${C.duz?'on':'off'}`);
chk('fewer than 6 points: plain transform',!konUydur(P.slice(0,5)).duz);
const G=konUydur(JSON.parse(fs.readFileSync('kay/gps.json','utf8')).pts);chk('shipped points still fit',G.rms<60,`rms ${G.rms.toFixed(1)} m, correction ${G.duz?'on':'off'}`);
console.log(ok?'ALL OK':'SOME FAILED');process.exit(ok?0:1);
