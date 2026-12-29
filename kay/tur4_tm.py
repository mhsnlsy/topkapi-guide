# Translation memory for the Four-Hour Tour e-book (kay/tur4.py), English -> Turkish / Spanish.
# Unit = the inner HTML of one text block (paragraph, list item, heading, table cell) of the English book, whitespace collapsed.
# Key = first 10 hex digits of sha1 of that unit; files kay/tur4/tm_<lang>.json map key -> translation (same inline tags: <i>, <b>, <a href=...>, %d / %s placeholders).
# Translations that already exist in the guide data (veri.json, parallel EN/TR/ES fields) are found automatically.
# Anything missing falls back to English and is listed in kay/tur4/_eksik_<lang>.json (the build prints the count).
#   python3 kay/tur4_tm.py add <lang> <file>   file lines: <key>|<translation>   (merges them into tm_<lang>.json after checking tags/placeholders)
import hashlib, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, 'tur4')
e = lambda s: html.escape(str(s), quote=False)


def norm(s): return re.sub(r'\s+', ' ', s).strip()


def H(inner): return hashlib.sha1(norm(inner).encode()).hexdigest()[:10]


def flat(x):
    if isinstance(x, str): return [x] if x.strip() else []
    out = []
    for y in x or []: out += flat(y)
    return out


def auto(V, L):
    """(English, other language) string pairs from the parallel fields of veri.json -> {key: translation}"""
    sfx = {'tr': '', 'es': 'S'}[L]
    pairs = []

    def add(a, b):
        if isinstance(a, str) and isinstance(b, str) and a.strip() and b.strip(): pairs.append((a, b))

    def lst(a, b):
        fa, fb = flat(a), flat(b)
        if len(fa) == len(fb):
            for p, q in zip(fa, fb): add(p, q)

    def walk(a, b):
        if isinstance(a, str): add(a, b)
        elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
            for p, q in zip(a, b): walk(p, q)
        elif isinstance(a, dict) and isinstance(b, dict):
            for k in a:
                if k in b: walk(a[k], b[k])
    for d in V['D']:
        add(d['aE'], d['a' + sfx]); add(d['tE'], d['t' + sfx]); lst(d['bE'], d['b' + sfx]); lst(d['cE'], d['c' + sfx])
    for x in V['EKY']:
        add(x['aE'], x['a' + sfx]); lst(x['bE'], x['b' + sfx])
    for k in ('GN', 'BC', 'AV', 'TC', 'FC', 'HG', 'CN', 'DM', 'HP'):
        if k in V and 'en' in V[k] and L in V[k]: walk(V[k]['en'], V[k][L])
    for n, r in V['BAE'].items():
        if L == 'es':
            walk(r, V['BAS'][n]); add(V['BAN'][n], V['BANS'][n])
        else: walk(r, V['BA'][n][1:])
    if 'KISLA' in V:
        k = V['KISLA']; add(k['aE'], k['a' + sfx]); lst(k.get('bE', []), k.get('b' + sfx, []))
    return {H(e(a)): e(b) for a, b in pairs}


class TM:
    def __init__(s, L, V):
        s.L = L; s.miss = {}; s.m = {}
        if L == 'en': return
        s.m.update(auto(V, L))
        p = os.path.join(DIR, 'tm_%s.json' % L)
        if os.path.exists(p): s.m.update(json.load(open(p, encoding='utf-8')))

    def T(s, inner):
        """translate one unit (escaped inner HTML)"""
        if s.L == 'en' or not re.search(r'[^\W\d_]', re.sub(r'<[^>]+>', '', inner)): return inner
        k = H(inner)
        if k in s.m: return s.m[k]
        s.miss[k] = norm(inner); return inner

    def report(s):
        if s.L == 'en': return 0
        p = os.path.join(DIR, '_eksik_%s.json' % s.L)
        if s.miss: json.dump(s.miss, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        elif os.path.exists(p): os.remove(p)
        return len(s.miss)


def sig(t): return (sorted(re.findall(r'<[^>]+>', t)), sorted(re.findall(r'%[ds]', t)))


def add_file(L, path):
    tm = os.path.join(DIR, 'tm_%s.json' % L)
    cur = json.load(open(tm, encoding='utf-8')) if os.path.exists(tm) else {}
    src = {}
    for L2 in ('tr', 'es'):
        p = os.path.join(DIR, '_eksik_%s.json' % L2)
        if os.path.exists(p): src.update(json.load(open(p, encoding='utf-8')))
    n = bad = 0
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if '|' not in line: continue
        k, t = line.split('|', 1); k = k.strip(); t = t.strip()
        if k not in src: print('unknown key', k); bad += 1; continue
        if sig(src[k]) != sig(t): print('tag/placeholder mismatch', k, '\n  EN:', src[k][:160], '\n  ', L.upper(), ':', t[:160]); bad += 1; continue
        cur[k] = t; n += 1
    json.dump(cur, open(tm, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    print('added %d, rejected %d, total %d' % (n, bad, len(cur)))


if __name__ == '__main__':
    if sys.argv[1:2] == ['add']: add_file(sys.argv[2], sys.argv[3])
