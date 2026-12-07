# Spanish translation memory. English (final, after yazim.hepsi) string -> Spanish string, stored in kay/es/*.json (any file name not starting with "_").
# Anything without a translation falls back to English and is listed in kay/es/_eksik.json; the page only offers "Español" when nothing is missing (V.ES = 1).
import glob, hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
# files map a short key (first 10 hex digits of sha1 of the English text) to the Spanish text, so the English never has to be repeated
H = lambda s: hashlib.sha1(s.encode()).hexdigest()[:10]
TM = {}
for f in sorted(glob.glob(HERE + '/es/[!_]*.json')):
    TM.update(json.load(open(f)))
MISS = {}
def tr(s):
    if not isinstance(s, str) or not s.strip(): return s
    k = H(s)
    if k in TM: return TM[k]
    MISS[s] = 1
    return s
def deep(o, skip=()):
    if isinstance(o, str): return tr(o)
    if isinstance(o, dict): return {k: (v if k in skip else deep(v, skip)) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [deep(x, skip) for x in o]
    return o
def report():
    json.dump(sorted(MISS), open(HERE + '/es/_eksik.json', 'w'), ensure_ascii=False, indent=0)
    n = sum(len(s) for s in MISS)
    print('español: %d textos sin traducir (%d caracteres); traducidos %d' % (len(MISS), n, len(TM)))
    return not MISS
