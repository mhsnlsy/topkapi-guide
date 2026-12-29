import json,re,sys
TEM=lambda x:re.sub(r"\s*\((?:[A-ZÇÖÜŞİ][a-zçğıöşü]+,\s*)?s\. ?[\d–-]+\)|;?\s*yüzyılı için [^;.]*s\. ?\d+'?[a-z]* bakılmalı|,? s\. ?\d+[–-]?\d*",'',x or '')
sys.path.insert(0,'.')
from kayit import K,PANO
K[72]=(15,[("Cariyeler Taşlığı, Valide Taşlığı ve Altınyol'a kapı verir; Ayverdi'nin planında Fatih dönemine tarihlenen birimler arasında.","vali",222,"Nöbet Yeri")],[],"")
PANO[88]=("Valide Sofası",["Valide Sofası","Sultan Sofas","Sofası batı"])
import geo
# Mutfaklar (6) = bacalı uzun blok (planda 7'nin alt parçası); eski 6 dikdörtgeni gerçekte yok; 7 (Helvahane) üst parçada kalır
_k=geo.BINA[7];geo.BINA[6]=[_k[1]]+[[[1152,1290+58*i],[1216,1290+58*i],[1216,1290+58*(i+1)],[1152,1290+58*(i+1)]] for i in range(10)];geo.BINA[7]=[_k[0]];geo.YER[6]=[1263,1655]
m=open('../model.tpl.html').read()
def js(a,b): i=m.index(a); return m[i+len(a):m.index(b,i+len(a))]
AD=js('const AD="','".split').split('|')
def sek(n):
    if n<=25: return "İkinci Avlu ve çevresi"
    if n<=48: return "Üçüncü Avlu (Enderun)"
    if n<=58: return "Dördüncü Avlu"
    return "Harem"
SEK={n:sek(n) for n in range(1,116)}
for n in range(13,21): SEK[n]="İkinci Avlu ve çevresi"
SEK[48]="Üçüncü Avlu (Enderun)"; SEK[8]="İkinci Avlu ve çevresi"
KAY={'ikin':"Sağdıç, “İkinci Avlu”",'cari':"Uluköylü, “Cariyeler ve Karaağalar”",'hunk':"Tokmak, “Hünkâr Sofası”",'vali':"Ürkmez, “Valide ve İkballer”",'su':"Yıldır, “Su Mimarisi”",'cini':"Torlaklı, “Harem Çinileri”",'pano':"Dumlupınar, “Çini Pano”",'orta':"Ortaylı, Osmanlı Sarayında Hayat"}
at=lambda s,p:KAY.get(s,'')
from ek import E
from rehber import R as RH,BA
from rehber_en import R as RE,BA as BAE
from harem_giris import HG
from avlu_giris import AV
from avlu34_giris import TC,FC
from genel_giris import GN
from avlu1_giris import BC
from ent_data import ENT
import guncel
CN=guncel.CN;DM=guncel.DM
guncel.uygula(GN,BC,AV,HG)
EDATA={k:dict(a=v["a"],en=v["en"],tr=v["tr"]) for k,v in ENT.items()}
from ek_metin import M as EKM
for _n,_l in guncel.EK.items(): EKM[_n]=list(EKM.get(_n,[]))+_l
import kaynak_ek
for _n,_l in kaynak_ek.NOT.items():
    EKM[_n]=list(EKM.get(_n,[]))+[(a,b) for a,b,_c in _l]
    for a,b,c in _l: guncel.ES[b]=c
from adlar_en import N as NE,SEKE,ETE,BAN
P_=json.load(open('pano.json'));used=set();pano={}
for no,(ad,keys) in PANO.items():
    pano[no]=[]
    for i,o in enumerate(P_):
        if i not in used and any(k in o['loc'] for k in keys):
            used.add(i);t=o['t'].lower();pano[no].append([o['pg'],18 if t.startswith('18') else 17 if t.startswith('17') else 0])
assert len(used)==len(P_)
def hull(P):
    P=sorted(set(map(tuple,P)))
    cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[]
    for p in P:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0:lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(P):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0:up.pop()
        up.append(p)
    return [list(p) for p in lo[:-1]+up[:-1]]
HP=hull([p for n in list(range(60,115))+[13] for poly in geo.BINA[n] for p in poly])
D=[]
for n in range(1,116):
    y,b,c,u=K.get(n,(None,[],[],''))
    gr={'b':{},'c':{}}
    for tur,L in (('b',b),('c',c)):
        for t,src,p,_ in L: t=TEM(t);gr[tur].setdefault(src,[]).append(t)
    for tur,t,src in E.get(n,[]): gr[tur].setdefault(src,[]).append(t)
    b=[(t,s,0,0) for s,L in gr['b'].items() for t in L];c=[(t,s,0,0) for s,L in gr['c'].items() for t in L]
    if n in RH:
        ry,rt,rb,rc=RH[n];y=ry;b=[(x,'',0,0) for x in rb];c=[(x,'',0,0) for x in rc];u=''
    else: rt=''
    ee=RE.get(n);tE,bE_,cE_=(ee if ee else ('',[],[]))
    bE_=list(bE_)
    for x_tr,x_en in EKM.get(n,[]): b=list(b)+[(x_tr,'',0,0)];bE_.append(x_en)
    D.append(dict(aE=NE[n-1],sE=SEKE[SEK[n]],tE=tE,bE=[[x,''] for x in bE_],cE=[[x,''] for x in cE_],t=rt,n=n,a=AD[n-1],s=SEK[n],y=y,b=[[t,at(s,p)] for t,s,p,_ in b],c=[[t,at(s,p)] for t,s,p,_ in c],p=pano.get(n,[]),pa=PANO.get(n,[''])[0],u=TEM(u),r=geo.BINA[n],m=geo.YER[n]))
print('numara',len(D),'koordinatlı',len(D),'kayıtlı',sum(1 for d in D if d['b'] or d['c'] or d['p']),'çinili',sum(1 for d in D if d['c'] or d['p']),'pano',sum(len(d['p']) for d in D))
from yazim import hepsi
for d in D:
    for k in ('tE','bE','cE'): d[k]=hepsi(d[k])
for g in (HG,AV,TC,FC,GN,BC,CN,DM): g['en']=hepsi(g['en'])
for v in EDATA.values(): v['en']=hepsi(v['en'])
BAE=hepsi(BAE)
# ---- Spanish (translation memory in kay/es/, see es_tm.py) ----
import es_tm,yazim
es_tm.TM.update({es_tm.H(yazim.yaz(k)):v for k,v in guncel.ES.items()})
for d in D:
    d['aS']=es_tm.tr(d['aE']);d['sS']=es_tm.tr(d['sE']);d['tS']=es_tm.tr(d['tE'])
    for k in ('b','c'): d[k+'S']=[[es_tm.tr(x[0]),''] for x in d[k+'E']]
for g in (HG,AV,TC,FC,GN,BC,CN,DM): g['es']=es_tm.deep(g['en'])
for v in EDATA.values():
    v['es']=es_tm.deep(v['en']);v['a']['es']=[es_tm.tr(s) for s in v['a']['en']]
BAS={k:es_tm.deep(list(v)) for k,v in BAE.items()};BANS={k:es_tm.tr(v) for k,v in BAN.items()};ETS=[es_tm.tr(x) for x in ETE]
from ansik import ART as _ART
for _a in _ART:
    es_tm.tr(_a['t']['en']);es_tm.tr(_a['x']['en']);[es_tm.tr(s) for s in _a['a']['en']]
ES_OK=es_tm.report()
# ---- tour numbering (kay/tn.py): display numbers follow the Four-Hour Tour; internal plan numbers (d['n']) never change ----
import re as _re
_TNJ=json.load(open('tn.json'))
for d in D: d['tn']=_TNJ['tn'][str(d['n'])];d['tb']=_TNJ['blk'][str(d['n'])]
def _tnref(o):
    f=lambda m:'(%s %d)'%(m.group(1),_TNJ['tn'][m.group(2)])
    if isinstance(o,dict):
        for k in o: o[k]=_tnref(o[k])
    elif isinstance(o,list):
        for i in range(len(o)): o[i]=_tnref(o[i])
    elif isinstance(o,str): return _re.sub(r'\((no\.|n\.º) (\d+)\)',f,o)
    return o
for _g in (HG,AV,TC,FC,GN,BC,CN,DM,EDATA): _tnref(_g)
t=open('liste.tpl.html').read().replace('/*ARA*/',open('ara.js').read()).replace('/*D*/',json.dumps(D,ensure_ascii=False,separators=(',',':'))).replace('/*HG*/',json.dumps(dict(ES=int(ES_OK),HG=HG,AV=AV,TC=TC,FC=FC,GN=GN,BC=BC,CN=CN,DM=DM,HP=HP,E=EDATA),ensure_ascii=False,separators=(',',':'))).replace('/*G*/',json.dumps(dict(geo.GEO,e=geo.ETIKET,eE=ETE,eS=ETS),ensure_ascii=False,separators=(',',':')))
open('../dizin.html','w').write(t)

# ---- 3D-only objects from the source plan (kay/kaynak_ek.py) ----
def _y(x): return yazim.yaz(x)
_REF={'src-gozdeler-tasligi':100,'src-mabeyn-yolu':113,'src-gozdeler-dairesi':113,'src-cellat':3,'src-tulumba-kapisi':3,'src-cenaze-ic':24,'src-yazicilar':10}
_L=lambda v: v if isinstance(v,list) else [v]
EKY=[dict(sk=SEK[_REF.get(x['id'],13 if x['id'].split('-')[1] in ('selam','sarnic','kuyu','nisan','sohum','arabalar','revaklar') else 6)],id=x['id'],tp=list(x['tp']),kut=x.get('kut',0),r=x['r'],a=x['a']['tr'],aE=x['a']['en'],aS=x['a']['es'],b=[[t] for t in _L(x['b']['tr'])],bE=[[_y(t)] for t in _L(x['b']['en'])],bS=[[t] for t in _L(x['b']['es'])]) for x in kaynak_ek.X]
_dd={d['n']:d for d in D}
_kb,_kbE,_kbS=[[kaynak_ek.KISLA_GIRIS['tr'],'']],[[_y(kaynak_ek.KISLA_GIRIS['en']),'']],[[kaynak_ek.KISLA_GIRIS['es'],'']]
for _n in range(14,20):
    _d=_dd[_n]
    for _i in range(len(_d['b']) if _n==14 else 1):
        _p=lambda t,e: (t if _n==14 else _d['a']+': '+t)
        _kb.append([_p(_d['b'][_i][0],0),''])
        _kbE.append([_d['bE'][_i][0] if _n==14 else _d['aE']+': '+_d['bE'][_i][0],''])
        _kbS.append([_d['bS'][_i][0] if _n==14 else _d['aS']+': '+_d['bS'][_i][0],''])
for _e in EKY:
    _e['skE']=SEKE[_e['sk']];_e['skS']=es_tm.tr(_e['skE'])
    if _e['id'] in ('src-cellat','src-tulumba-kapisi'): _e['sk'],_e['skE'],_e['skS']='Birinci Avlu','First Courtyard','Primer Patio'
    if _e['id'] in ('src-gotlar-sutunu','src-gulhane-parki'): _e['sk'],_e['skE'],_e['skS']='Sarayın aşağısı (Gülhane)','Below the palace (Gülhane)','Bajo el palacio (Gülhane)'
KISLA=dict(nums=list(range(14,20)),a=kaynak_ek.KISLA_AD['tr'],aE=kaynak_ek.KISLA_AD['en'],aS=kaynak_ek.KISLA_AD['es'],y=_dd[14]['y'],t=_dd[14]['t'],tE=_dd[14]['tE'],tS=_dd[14]['tS'],b=_kb,bE=_kbE,bS=_kbS,r=[kaynak_ek.KISLA_R,kaynak_ek.KISLA_R2],tavan=[q for n in range(14,20) for q in _dd[n]['r']],m=kaynak_ek.KISLA_M,h=kaynak_ek.KISLA_H)
import arama as _arama,graf as _graf
AY=_arama.kur(dict(D=D,BAN=BAN,EKY=EKY,E=EDATA,GN=GN,BC=BC,AV=AV,TC=TC,FC=FC,HG=HG,CN=CN,DM=DM),_graf.ART)
json.dump(dict(AY=AY,EKY=EKY,KISLA=KISLA,ES=int(ES_OK),BAS=BAS,BANS=BANS,BA={k:list(v) for k,v in BA.items()},BAE={k:list(v) for k,v in BAE.items()},BAN=BAN,HG=HG,AV=AV,TC=TC,FC=FC,GN=GN,BC=BC,CN=CN,DM=DM,HP=HP,E=EDATA,D=D,TN=_TNJ['tn'],G=dict(geo.GEO,e=geo.ETIKET,eE=ETE,eS=ETS)),open('../veri.json','w'),ensure_ascii=False,separators=(',',':'))
