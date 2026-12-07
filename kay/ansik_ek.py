# Encyclopedia: longer texts. Extra paragraphs for existing entries (articles in ansik.py and name cards in ent_data.py)
# and new entries, in English, Turkish and Spanish. Same rules as everywhere: common consensus, simple wording,
# no researcher names in the text (sources are in the bibliography), no present-day use of buildings.
# The extra paragraphs are shown only in the encyclopedia (not in popups, not narrated).
#   P(id, en, tr, es)                      one more paragraph for entry `id`
#   NA(id, kind, (title en, tr, es), (aliases en, tr, es as "a|b"), (first paragraph en, tr, es), rel="ids", nums=[...])
EK = {}
NEW = []
ES = {}


def P(i, en, tr, es):
    EK.setdefault(i, []).append((en, tr, es))


def NA(i, k, t, a, x, rel="", nums=()):
    ES[t[0]] = t[2]
    ae, at, as_ = [s.split('|') for s in a]
    assert len(ae) == len(as_), (i, ae, as_)
    for e, s in zip(ae, as_):
        ES[e] = s
    ES[x[0]] = x[2]
    NEW.append((i, k, t[0], t[1], a[0], a[1], x[0], x[1], rel, list(nums)))


import ansik_p1, ansik_p2, ansik_p3, ansik_p4  # noqa: E402,F401  (they call P and NA)

# Spanish for titles, aliases and first paragraphs of the new entries goes into the translation memory
import es_tm, yazim  # noqa: E402
for _e, _s in ES.items():
    es_tm.TM[es_tm.H(_e)] = _s
    es_tm.TM[es_tm.H(yazim.yaz(_e))] = _s
