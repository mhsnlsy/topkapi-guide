"""Tour numbering: one continuous number per building along the Four-Hour Tour.
Run `python3 kay/tn.py` after changing the tour; it writes kay/tn.json (keys: plan no. as string, 'kNN' First Courtyard
buildings, 'src-cellat'). Display only - internal ids (plan numbers) never change. The build reads tn.json."""
import json, math, os
H = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(H, '..', 'veri.json')))
C = {d['n']: d['m'] for d in V['D']}
ROUTE = [['k29', 'k30', 'k31', 'src-cellat'], [1, 11, 12, 9, 10, 8], [77, 65, 79, 88, 92, 97, 98, 113, 110],
         [48, 47, 33, 40, 46, 27, 29, 37], [57, 52, 49, 50, 51, 53, 54, 55, 56], [6, 7, 4, 5], [22, 21, 3]]
H1 = [14, 15, 16, 17, 18, 19]
EXTRA = [['k32', 'k33', 'k34'], [2, 13, 20, 23, 24, 25] + H1,
         [n for n in range(59, 116) if n not in ROUTE[2]],
         [26, 28, 30, 31, 32, 34, 35, 36, 38, 39, 41, 42, 43, 44, 45], [58], [], []]
out, blk = [], {}
for b, (r, e) in enumerate(zip(ROUTE, EXTRA)):
    cur = r[-1]; seq = list(r); pool = [x for x in e if x not in r]
    while pool:
        if isinstance(cur, str) or cur not in C: nxt = pool[0]
        else: nxt = min(pool, key=lambda p: math.dist(C[p], C[cur]))
        if nxt in H1: seq += [x for x in H1 if x in pool]; [pool.remove(x) for x in H1 if x in pool]; cur = 19; continue
        seq.append(nxt); pool.remove(nxt); cur = nxt
    for x in seq: blk[str(x)] = b
    out += seq
assert len(out) == len(set(out)) and set(C) == {x for x in out if isinstance(x, int)}
json.dump(dict(tn={str(k): i + 1 for i, k in enumerate(out)}, blk=blk), open(os.path.join(H, 'tn.json'), 'w'), separators=(',', ':'))
print(len(out))
