# Text and place of every narratable card: key -> {x:[paragraphs], n:[plan numbers to highlight]}
import json
def R(a,b): return list(range(a,b+1))
AVLU={'BC':['k%d'%k for k in R(29,34)],'AV':R(1,25),'TC':R(26,48),'FC':R(49,58),'HG':R(59,114),'GN':[],'CN':[],'DM':['k31']}
# sections that talk about particular buildings (English headings); others highlight their whole courtyard
BOLUM={
 'BC':{'The Imperial Gate':['k29'],'Hagia Irene':['k30'],'The Mint and the service buildings':['k31','k33','k34']},
 'AV':{'The Gate of Salutation':[1],'The Imperial Council':[10,11],'The latticed window and the Tower of Justice':[11,12],'Receiving foreign ambassadors':[8,11,47],
       'The palace kitchens':[4,5,6,7],'Stables, wells and service buildings':[3,14,15,21,22,23],'The Gate of Felicity':[8]},
 'TC':{'The Gate of Felicity and the rule of silence':[8],'The Audience Chamber':[47],'The Enderun School':[27,28,29,31],"The pages' dormitories":[31,34,35,36,42],
       'The Treasury':[33],'The Privy Chamber and the Sacred Relics':[37,38,40],'The Library of Ahmed III':[46],'Mosques, baths and service rooms':[28,30,32,39,43]},
 'FC':{'The Revan Pavilion':[49],'The Baghdad Pavilion':[52],'The Circumcision Room':[50],'The İftar Pavilion':[51],'The Mecidiye Pavilion':[57],
       "The Chief Physician's Room and the Sofa Mosque":[54,56],'The Wardrobe Room and the gardeners':[55]},
 'HG':{'Why there were eunuchs':R(61,68),'Who the Karaağalar were':R(61,68),'Privacy and the way in':[13,60,72]},
}
KART={'kasikci':[33],'hancer':[33]}
def yer(veri):
    V=json.load(open(veri));O={};var=set()
    for i,n in AVLU.items():
        g=V[i]['en'];ge=V[i].get('es') or g
        for (h,t),(he,te) in zip(g['s'],ge['s']):
            O['I|%s|%s'%(g['t'],h)]=dict(x=[t],n=BOLUM.get(i,{}).get(h,n),c=i,es=dict(x=[te],t=he,g=ge['t']));var.add((i,h))
    for i,m in BOLUM.items():
        for h in m: assert (i,h) in var,('unknown section',i,h)
    for d in V['D']: O['B|'+d['aE']]=dict(x=[a[0] for a in d['bE']+d['cE']],n=[d['n']],es=dict(x=[a[0] for a in d.get('bS',[])+d.get('cS',[])],t=d.get('aS',d['aE'])))
    for k,e in V['E'].items():
        c=e['en'];ce=e.get('es') or c;O['E|'+c['t']]=dict(x=[c['s'],'Key event: '+c['e'],c['p']],n=KART.get(k,[]),es=dict(x=[ce['s'],'Hecho clave: '+ce['e'],ce['p']],t=ce['t']))
    for k,v in V['BAE'].items(): O['B|'+V['BAN'][k]]=dict(x=v[1],n=['k'+k],es=dict(x=V.get('BAS',V['BAE'])[k][1],t=V.get('BANS',V['BAN'])[k]))
    # model-only objects and the merged Halberdiers' Barracks: stops of the tour need their narration key too
    for e in V.get('EKY',[]): O['B|'+e['aE']]=dict(x=[a[0] for a in e['bE']],n=[e['id']],es=dict(x=[a[0] for a in e['bS']],t=e['aS']))
    K=V.get('KISLA')
    if K: O['B|'+K['aE']]=dict(x=[a[0] for a in K['bE']],n=[14],es=dict(x=[a[0] for a in K['bS']],t=K['aS']))
    return O
