"""Tour numbering: one continuous number per building along the Four-Hour Tour.
Run `python3 kay/tn.py` after changing the tour; it writes kay/tn.json (keys: plan no. as string, 'kNN' First Courtyard
buildings, 'src-cellat'). Display only - internal ids (plan numbers) never change. The build reads tn.json."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(H, '..', 'veri.json')))
C = {d['n']: d['m'] for d in V['D']}
H1 = [14, 15, 16, 17, 18, 19]
# One segment per stretch of the Four-Hour Tour, in visiting order (kay/rota.json 't4'): route sights first, then the other buildings of the area.
ROUTE = [['k29', 'k30'],                                                   # 0 First Courtyard
         [1, 12, 11],                                                      # 1 Second Courtyard
         H1 + [65, 73, 74, 75, 77, 79, 88, 92, 97, 98, 99, 100, 'src-gozdeler-tasligi', 'src-mabeyn-yolu', 'src-gozdeler-dairesi', 110, 48],  # 2 Harem
         [47, 33],                                                         # 3 Third Courtyard
         [57, 53, 52, 50, 49],                                             # 4 Fourth Courtyard
         [40, 46],                                                         # 5 Third Courtyard, west side
         [8],                                                              # 6 Gate of Felicity
         [6, 5],                                                           # 7 Kitchens
         [24, 22]]                                                         # 8 Funeral Gate and Royal Stables
EXTRA = [['k31', 'k32', 'k33', 'k34', 'src-cellat'],
         [2, 9, 10, 13, 20, 23, 25],
         [n for n in range(59, 116) if n not in ROUTE[2]],
         [26, 27, 28, 29, 30, 31, 32, 34, 35, 36],
         [51, 54, 55, 56, 58],
         [37, 38, 39, 41, 42, 43, 44, 45],
         [],
         [7, 4],
         [21, 3]]
out, blk = [], {}
for b, (r, e) in enumerate(zip(ROUTE, EXTRA)):
    cur = r[-1]; seq = list(r); pool = [x for x in e if x not in r]
    while pool:
        if isinstance(cur, str) or cur not in C: nxt = pool[0]
        else: nxt = min(pool, key=lambda p: math.dist(C[p], C[cur]))
        
        seq.append(nxt); pool.remove(nxt); cur = nxt
    for x in seq: blk[str(x)] = b
    out += seq
assert len(out) == len(set(out)) and set(C) == {x for x in out if isinstance(x, int)}
json.dump(dict(tn={str(k): i + 1 for i, k in enumerate(out)}, blk=blk), open(os.path.join(H, 'tn.json'), 'w'), separators=(',', ':'))
print(len(out))
