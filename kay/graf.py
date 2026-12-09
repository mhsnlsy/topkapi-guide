# Builds the linked-encyclopedia data (articles + name cards + plan entries) from veri.json.
import json,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ansik import ART
from ent_data import ENT
from ansik_ek import EK
import es_tm
LS=('en','tr','es')
def kur(veri):
    V=json.load(open(veri))
    N={};AL=dict(en={},tr={},es={});rel=[]
    low=lambda s:s.replace('İ','i').replace('I','ı').lower() if re.search('[çğışöüİ]',s) else s.lower()
    def al(i,L,names):
        for s in names:
            if len(s)>2: AL[L].setdefault(s.lower(),i)
    for a in ART:
        N[a['id']]=dict(k=a['k'],t=dict(a['t'],es=es_tm.tr(a['t']['en'])),x=dict({L:[a['x'][L]]+[p[j] for p in a.get('xx',[])] for j,L in ((0,'en'),(1,'tr'))},es=[es_tm.tr(a['x']['en'])]+[p[2] for p in a.get('xx',[])]),d=dict(en='',tr='',es=''))
        for L in ('en','tr'): al(a['id'],L,a['a'][L])
        al(a['id'],'es',[es_tm.tr(x) for x in a['a']['en']])
        rel+=[(a['id'],j) for j in a['rel']]+[(a['id'],'b%d'%n) for n in a['nums']]
    KIND=dict(valide='person',kizlar='person',iznik='concept',kasikci='object',hancer='object',tanzimat='event',kutahya='place',kaaba='place',hagiasofya='place',tekfur='place')
    for k,v in ENT.items():
        if k in N:
            for L in ('en','tr'): al(k,L,v['a'][L])
            al(k,'es',V['E'][k]['a']['es'])
            continue
        x={};t={};d={}
        for L in LS:
            c=V['E'][k][L] if L=='es' else v[L];t[L]=c['t'];d[L]=c['r'];x[L]=[c['s'],c['e'],c['p']]+[p[LS.index(L)] for p in EK.get(k,[])];al(k,L,V['E'][k]['a']['es'] if L=='es' else v['a'][L])
        N[k]=dict(k=KIND.get(k,'person'),t=t,x=x,d=d,kart=1)
    kisa=lambda s:s.split(' (')[0].strip()
    say={}
    for d in V['D']:
        for L,key in (('en','aE'),('tr','a'),('es','aS')): say[(L,kisa(d[key]).lower())]=say.get((L,kisa(d[key]).lower()),0)+1
    SEC={"İkinci Avlu ve çevresi":'avlu2',"Üçüncü Avlu (Enderun)":'avlu3',"Dördüncü Avlu":'avlu4',"Harem":'harem'}
    for d in V['D']:
        i='b%d'%d['n']
        N[i]=dict(k='building',n=d['n'],tn=d['tn'],t=dict(en=d['aE'],tr=d['a'],es=d['aS']),d=dict(en=d['tE'],tr=d['t'],es=d['tS']),
                  x=dict(en=[a[0] for a in d['bE']+d['cE']],tr=[a[0] for a in d['b']+d['c']],es=[a[0] for a in d['bS']+d['cS']]))
        for L,key in (('en','aE'),('tr','a'),('es','aS')):
            if say[(L,kisa(d[key]).lower())]==1: al(i,L,[d[key],kisa(d[key])])
        rel.append((i,SEC[d['s']]))
    E=set()
    for a,b in rel:
        assert a in N and b in N,(a,b)
        if a!=b:E.add(tuple(sorted((a,b))))
    for L in LS:
        names=sorted(AL[L],key=len,reverse=True)
        rx=re.compile(r'(?<!\w)('+'|'.join(map(re.escape,names))+r')(?!\w)',re.I)
        for i,n in N.items():
            for p in n['x'][L]+[n['d'][L]]:
                for m in rx.finditer(p):
                    j=AL[L].get(m.group(1).lower())
                    if j and j!=i:E.add(tuple(sorted((i,j))))
    G={i:set() for i in N}
    for a,b in E:G[a].add(b);G[b].add(a)
    for i,n in N.items():
        n['g']=sorted(G[i],key=lambda j:(len(G[j]),j))   # specific neighbours first, big hubs last
        assert n['g'],('no links',i)
    return dict(N=N,A=AL)
