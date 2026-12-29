# Search index of places: where every search result is on the model (owner, 2026-12-29: choosing a result must zoom to it).
# A place is: a plan number, 'kNN' (First Courtyard building), 'src-...' (model-only object), 'p:id' (a label of ROTA in model.tpl.html:
# toilets, ticket office, entrances, museums...) or a card key ('BC','AV','TC','FC','HG','GN' = that whole part of the palace).
import yer
# introduction sections (English heading); sections not named here go to the courtyard of their card
BOLUM = {k: dict(v) for k, v in yer.BOLUM.items()}
BOLUM['BC'].update({'Byzantion and the Greek names': ['k30'], 'The museums in the Imperial Mint': ['p:muze'], 'Petitions and the Deavi Pavilion': ['k34']})
BOLUM['AV'].update({'Pay day for the army': [11], 'The cisterns under the palace': ['p:sarnic']})
BOLUM['TC'].update({'What visitors see today': [33, 40]})
BOLUM['CN'] = {'The Harem: tiles of the second half of the 17th century': [64], 'The apartment of Murad III': [98],
               'The pavilions of the Fourth Courtyard': [49, 50, 52], 'The Tile Art Gallery on the Mabeyn road': ['src-mabeyn-yolu']}
BOLUM['DM'] = dict(zip([
    'The Imperial Mint Museums today', 'The mint and how a coin was made', 'The Gallery of Cartography', 'Building plans and road maps', "Melling's Istanbul",
    'The Museum of Calligraphy', 'The Museum of Palace Porcelain', "Celadon, the sultans' green ware", 'Chinese porcelain with Ottoman jewels', 'Japanese porcelain',
    'What the Japanese motifs mean', 'How Europe learned the secret', 'Ottoman porcelain: Eser-i İstanbul and Yıldız', 'The Museum of the Mint and Industrial Instruments',
    'The mint in the Republic', 'The Museum of the Royal Armoury', 'Leaving for war: the horsetail standards', 'Girding the sword', 'A samurai armour in Topkapı'],
    [['p:' + x] for x in 'muze m4 m1 m1 m1 m2 m3 m3 m3 m3 m3 m3 m3 m4 m4 m5 m5 m5 m5'.split()]))
# encyclopedia articles: their plan numbers (ansik.py `nums`) unless given here; [] = no place on the model, the article opens
MADDE = dict(saray=['GN'], avlu1=['BC'], avlu2=['AV'], avlu3=['TC'], avlu4=['FC'], harem=['HG'], surisultani=['k29', 1], eskisaray=[], babihumayun=['k29'], ayairini=['k30'],
             darphane=['k31'], firin=['k33'], cinili=['k32'], ulufe=[11], icoglan=[31, 34, 35], ikbal=['HG'], safiye=['HG'], vaka1651=['HG'], bostanci=[55], devsirme=[27, 29])
# information cards: the place most closely tied to the person or thing
KART = dict(mehmed2=[33], selim1=[40], suleiman=[1], murad3=[98], ahmed1=[99], osman2=[101], murad4=[49, 52], ibrahim=[51], mehmed4=[102], ahmed3=[46, 100], osman3=[96],
            abdulhamid1=[94], selim3=[95], mahmud2=[12], abdulmejid=[57], balyan=[57], hurrem=['HG'], nurbanu=['HG'], safiye=['HG'], sinan=[6, 98], besir=[23], valide=[88], kizlar=[69],
            enderun=[27, 28, 29, 31], iznik=[50, 52], kasikci=[33], hancer=[33], nadirsah=[33], kosem=[88], turhan=[92], cevrikalfa=[110], ibrahimpasa=[40], justinian=['k30'],
            patrona=[49], divan=[11], sadrazam=[10], hasoda=[40], kapiagasi=[26], usta=[87], haseki=[106], kadinefendi=[79], lale=[46], kutsal=[40], ayairini=['k30'])
# extra search words of buildings, in the three languages (accents and case do not matter)
KELIME = {'5': 'toilet toilets wc restroom bathroom loo tuvalet lavabo wc aseo aseos bano banos servicios', 'k33': 'ticket tickets ticket office box office bilet gise taquilla entradas',
          '6': 'cafe cafeteria coffee food kafe kafeterya yemek cafeteria comida cocina', '22': 'clock clocks watch saat reloj relojes', '33': 'diamond dagger throne jewels elmas hancer taht mucevher diamante daga trono joyas',
          '40': 'relics mantle prophet hirka emanetler reliquias manto', '8': 'throne ceremony'}


def kur(V, art):
    en = lambda k: [h for h, _ in V[k]['en']['s']]
    for k, m in BOLUM.items():
        for h in m: assert h in en(k), ('unknown section', k, h)
    s = {k: {str(i): BOLUM[k][h] for i, h in enumerate(en(k)) if h in BOLUM[k]} for k in BOLUM}
    m = {a['id']: MADDE.get(a['id'], a['nums']) for a in art}
    ids = {str(d['n']) for d in V['D']} | {'k%s' % k for k in V['BAN']} | {e['id'] for e in V['EKY']} | {'BC', 'AV', 'TC', 'FC', 'HG', 'GN'}
    for x in list(m.values()) + list(KART.values()) + [r for q in s.values() for r in q.values()]:
        for r in x: assert str(r) in ids or str(r).startswith('p:'), ('unknown place', r)
    for k in KART: assert k in V['E'], ('unknown card', k)
    return dict(s=s, m={k: v for k, v in m.items() if v}, e=KART, w=KELIME)
