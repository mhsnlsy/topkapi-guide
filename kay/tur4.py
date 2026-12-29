# "Topkapı Palace: The Four-Hour Tour": one English EPUB made by merging the owner's EPUB
# (worker/public/ebook/topkapi-four-centuries-hours-en.epub, texts + history chapters + appendices)
# with the guide data (veri.json: plan entries, courtyard introductions, First Courtyard buildings).
# The tour is split into eight independent blocks (15+15+60+36+45+24+30+15 = 240 min).
# Needs beautifulsoup4 (not part of `npm run build`; the finished file is committed):  python3 kay/tur4.py
import html, io, json, os, re, sys, uuid, zipfile
from bs4 import BeautifulSoup
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import kitap
SRC = os.path.join(ROOT, 'worker', 'public', 'ebook', 'topkapi-four-centuries-hours-en.epub')
OUTD = os.path.join(ROOT, 'worker', 'public', 'ebook')
LANGS = ('en', 'tr', 'es')
COVER = os.path.join(HERE, 'tur4', 'cover.jpg')
import tur4_tm
e = kitap.e
Z = zipfile.ZipFile(SRC)
V = json.load(open(os.path.join(ROOT, 'veri.json'), encoding='utf-8'))
LANG = 'en'; TMX = tur4_tm.TM('en', V)
SFX = {'en': 'E', 'tr': '', 'es': 'S'}


def setlang(L):
    global LANG, TMX
    LANG = L; TMX = tur4_tm.TM(L, V)


def X(s):
    """escaped, translated version of a plain English string of this book"""
    return TMX.T(e(s))


def ow(h):
    """translate every text block (p, li, h1-h6, td, th, figcaption) of owner-derived HTML"""
    if LANG == 'en': return h
    blk = r'p|li|h[1-6]|td|th|figcaption|dt|dd|ul|ol|div|section|table|tr|figure'
    return re.sub(r'<(p|li|h[1-6]|td|th|figcaption|dt|dd)(\b[^>]*)>((?:(?!</?(?:%s)\b).)*)</\1>' % blk,
                  lambda m: '<%s%s>%s</%s>' % (m.group(1), m.group(2), TMX.T(m.group(3)), m.group(1)), h, flags=re.S)


def F(d, k): return d[k + SFX[LANG]]
DD = {d['n']: d for d in V['D']}
TNM = V['TN']


def tnl(keys):
    """tour numbers of plan keys ('11', 'k29', 'x:src-cellat', '53–56') -> '9', '9–10' (a run) or '9, 12'"""
    ns = []
    for k in keys:
        m = re.match(r'(\d+)[–-](\d+)$', k)
        ns += [TNM[str(n)] for n in range(int(m.group(1)), int(m.group(2)) + 1)] if m else [TNM[k[2:] if k.startswith('x:') else k]]
    ns.sort(); out, i = [], 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1: j += 1
        out.append('%d–%d' % (ns[i], ns[j]) if j > i else str(ns[i])); i = j + 1
    return ', '.join(out)


def src(name): return Z.read('OEBPS/' + name).decode('utf-8')
def S(name): return BeautifulSoup(src(name), 'html.parser')
def inner(tag): return ''.join(str(c) for c in tag.contents)


# ---------------------------------------------------------------- the eight blocks
# (id, title, minutes, area line, items: (label, minutes, plan no. or '', anchor))
BLOCKS = [
 ('b1', 'The First Courtyard', 15, 'Imperial Gate to the Gate of Salutation', [
   ('Imperial Gate', 4, '', 's1'), ('Hagia Irene', 4, '', 'h30'),
   ('The Imperial Mint and its five museums (a look from outside)', 3, '', 'h31'),
   ('Executioner’s Fountain', 4, '', 'fnt')]),
 ('b2', 'The Second Courtyard', 15, 'The courtyard of the Council, from gate to gate', [
   ('Gate of Salutation', 3, '1', 'g1'), ('Imperial Council, Tower of Justice and Scribes’ Chamber', 7, '11, 12', 's2'),
   ('Outer Treasury, Grand Vizier’s Room and the courtyard’s other buildings', 5, '9, 10', 'g9')]),
 ('b3', 'The Harem', 60, 'The sultan’s private home', [
   ('Halberdiers with Tresses: the way in', 3, '14–19', 'g14'), ('Black Eunuchs’ Dormitory', 5, '65', 's4'),
   ('Concubines’ Corridor, Bath, Pantry and Dormitory', 9, '73–75, 77', 'g73'),
   ('Consorts’ Apartments', 6, '79', 's5'), ('Sultan’s Mother’s Hall', 8, '88', 's6'),
   ('The Sultan’s Mother’s Bath and the Sultan’s Bath', 4, '92, 93', 's7'), ('Imperial Hall', 8, '97', 's8'),
   ('Murad III Pavilion', 5, '98', 's9'), ('Ahmed I and Ahmed III Pavilions', 4, '99, 100', 'g99'),
   ('Courtyard of the Favourites', 3, 'x:src-gozdeler-tasligi', 'fav'), ('Tile Gallery on the Mabeyn Road', 2, 'x:src-mabeyn-yolu', 'gal'),
   ('Golden Way', 3, '110', 's11')]),
 ('b4', 'The Third Courtyard, east side', 36, 'The Enderun: the sultan’s inner palace', [
   ('Aviary Gate and the Third Courtyard', 3, '48', 's12'), ('Audience Chamber', 8, '47', 's13'),
   ('Conqueror’s Pavilion (Treasury)', 25, '33', 's14')]),
 ('b5', 'The Fourth Courtyard', 45, 'The terraces, pools and garden pavilions', [
   ('Mecidiye Pavilion', 8, '57', 's15'), ('Sofa Pavilion (not always open)', 7, '53', 'g53'),
   ('Baghdad Pavilion', 12, '52', 's16'),
   ('Circumcision Room, İftar Pavilion and the Tulip Garden', 10, '50, 51', 'g50'), ('Revan Pavilion', 8, '49', 's17')]),
 ('b6', 'The Third Courtyard, west side', 24, 'The Sacred Relics, the Library and the way back to the Second Courtyard', [
   ('Privy Chamber (Sacred Relics)', 14, '40', 's18'), ('Library of Ahmed III', 7, '46', 's19'),
   ('The pages’ rooms of the Enderun (a look)', 3, '37, 38, 39', 'g37')]),
 ('b7', 'The Gate of Felicity and the Kitchens', 30, 'Where the household was fed', [
   ('Gate of Felicity (Bâbüssaâde)', 4, '8', 's20'),
   ('Kitchen halls: cooking, coffee, porcelain and the cafeteria', 14, '6', 's21'),
   ('Cooks’ Mosque, Cooks’ Bath (today’s toilets) and the tinning workshop', 6, '4, 5', 'g4'), ('Confectionery and sherbet house', 6, '7', 'g7')]),
 ('b8', 'The Clock Collection', 15, 'The Royal Stables, today the Clock Museum', [
   ('Funeral Gate and the way down', 2, '24', 'g24'), ('Clock Museum in the Royal Stables', 8, '22', 's22'),
   ('Saddle Treasury and the Master of the Horse’s hall', 3, '21', 'g21'),
   ('Water Wheel Station and the way out by the Funeral Gate', 2, '3', 'g3')]),
]
assert sum(b[2] for b in BLOCKS) == 240 and all(sum(i[1] for i in b[4]) == b[2] for b in BLOCKS)
NB = len(BLOCKS)
STOPBLOCK = {1: 'b1', 2: 'b2', **{n: 'b3' for n in range(3, 12)}, 12: 'b4', 13: 'b4', 14: 'b4', 15: 'b5', 16: 'b5', 17: 'b5',
             18: 'b6', 19: 'b6', 20: 'b7', 21: 'b7', 22: 'b8'}
BTITLE = {b[0]: b[1] for b in BLOCKS}
STARTS, t = {}, 0
for b in BLOCKS: STARTS[b[0]] = t; t += b[2]
hm = lambda m: '%d:%02d' % (m // 60, m % 60)


# ---------------------------------------------------------------- pieces from the owner's EPUB
FIX = [('; tap their names for a short note on each.', '.'),
       ('<p><i>At Topkapı.</i> Part of the palace’s Imperial Treasury collection.</p>', ''),
       ('<i>At Topkapı.</i> Part of the palace’s Imperial Treasury collection. The 1964', '<i>At Topkapı.</i> The 1964'),
       (' “Queen Mother” was never an official title: she was simply the mother of the sultan.', ''),
       (' Sultans of this period generally did not take official wives; a favourite who bore the sultan a child became his consort. (Hürrem Sultan (Roxelana) is the famous exception: Suleiman I married her.)', ''),
       ('The the sultan’s mother’s bath', 'The sultan’s mother’s bath'),
       ('About a hundred people worked here at the end of the 15th century, and some 160 at the start of the 16th century.', ''),
       ('After a great fire in the 16th century the architect Sinan reorganised the kitchens.', 'The architect Sinan rebuilt the kitchens after the fire of 1574.'),
       ('In the 15th century the kitchens cooked each day for about 5,000 to 6,000 people; by the 16th century the number had reached 12,000.',
        'On ordinary days the kitchens cooked for about 5,000 people, and for as many as 15,000 on pay days and at accessions.'),
       ('On ordinary days they cooked for about four thousand people, and in the 18th century roughly five hundred cooks and helpers worked here, plus a few hundred more in the sweet-making sections.',
        'Hundreds of cooks and helpers worked here, and a few hundred more in the sweet-making sections.'),
       ('The kitchens fed on average about 5,000 people a day, and as many as 15,000 on pay days and at accessions; petitioners at the council were fed too, whatever their religion.',
        'Petitioners at the council were fed too, whatever their religion.')]


def fix(s):
    for a, b in FIX: s = s.replace(a, b)
    return s


def own(h):
    """owner-derived HTML: references to old plan numbers become tour numbers, then the text blocks are translated"""
    h = h.replace('<p class="etiket">Story</p>', '')   # stand-alone label lines are not wanted (see clean())
    return ow(re.sub(r'\(no\. (\d+)\)', lambda m: '(no. %d)' % TNM[m.group(1)], h))


def stop(n):
    """-> (title, alt, plan no., lead, html of the body without header and navigation)"""
    s = S('text/stop-%02d.xhtml' % n)
    title = s.find('h1').get_text(); alt = s.find('p', class_='alt').get_text()
    meta = s.find('p', class_='meta').get_text(); m = re.search(r'Plan no\. ([\d, –-]+\d)', meta)
    lead = s.find('p', class_='lead').get_text()
    body = ''.join(str(x) for x in s.find_all(['section']))
    body = own(fix(body))
    return TMX.T(e(title)), TMX.T(e(alt)), (m.group(1) if m else ''), TMX.T(e(lead)), body   # title, alt, lead: escaped (translated) HTML


def stage_sections(n, keep):
    """each h2 of the stage page's background text with its paragraphs, if the heading is in `keep` (one 'arka' section holds many h2)"""
    s = S('text/stage-%d.xhtml' % n); out = ''
    for h in s.find_all('h2'):
        if h.get_text() not in keep: continue
        sec = '<h2>%s</h2>' % e(h.get_text())
        for sib in h.find_next_siblings():
            if sib.name == 'h2': break
            if sib.name == 'p': sec += str(sib)
        out += '<section class="arka">%s</section>' % sec
    return own(fix(out))


def chapter_links(n):
    return None


def stop_html(n, extra=''):
    title, alt, plan, lead, body = stop(n)
    anchor = 's%d' % n
    h = stop_head(n, e(title), e(alt), plan or STOPNO.get(n, ''), e(lead))
    return h + body + extra + '</div>'


# ---------------------------------------------------------------- pieces from the guide data
def dp(n):
    d = DD[n]; return [x[0] if isinstance(x, list) else x for x in F(d, 'b') if (x[0] if isinstance(x, list) else x)]


def d_entry(n, anchor=None, tiles=True):
    d = DD[n]
    h = '<div class="ent"%s><h3>%s <span class="pn">%s</span></h3>' % (' id="%s"' % anchor if anchor else '', e(F(d, 'a')), X('No. %d') % d['tn'])
    if F(d, 't'): h += '<p class="d">%s</p>' % e(F(d, 't'))
    h += kitap.paras(dp(n))
    c = kitap.flat(F(d, 'c'))
    if tiles and c: h += '<p class="tl"><b>%s</b> %s</p>' % (X('Tiles.'), e(' '.join(c)))
    return h + '</div>'


import kaynak_ek
def nots(n, have=''):
    """extra sentences (kaynak_ek.NOT) of plan no. n in this language"""
    i = {'tr': 0, 'en': 1, 'es': 2}[LANG]
    return kitap.paras([t[i] for t in kaynak_ek.NOT.get(n, []) if t[i] not in have])


def short(n):
    d = DD[n]; p = dp(n)[0] if dp(n) else ''
    if len(p) > 230:
        m = re.match(r'(.{60,230}?[.!?])\s', p + ' '); p = m.group(1) if m else p[:230].rsplit(' ', 1)[0] + '…'
    return p


def also(nums, title='Also here', note=''):
    h = '<div class="kutu"><h2>%s</h2>%s<ul class="also">' % (X(title), '<p>%s</p>' % X(note) if note else '')
    for n in sorted(nums, key=lambda n: DD[n]['tn']):
        d = DD[n]; h += '<li><b>%s</b> <span class="pn">%s</span>. %s</li>' % (e(F(d, 'a')), X('no. %d') % d['tn'], e(short(n)))
    return h + '</ul></div>'


def ba_rec(n):
    """(name, short line, paragraphs) of a First Courtyard building in this language"""
    n = str(n)
    if LANG == 'en': r = V['BAE'][n]; return V['BAN'][n], r[0], r[1]
    if LANG == 'es': r = V['BAS'][n]; return V['BANS'][n], r[0], r[1]
    r = V['BA'][n]; return TMX.T(e(V['BAN'][n])), r[1], r[2]   # Turkish: name from the translation memory (already escaped)


def ba_entry(n, anchor):
    name, d0, ps = ba_rec(n)
    return '<div class="ent" id="%s"><h3>%s</h3><p class="d">%s</p>%s</div>' % (anchor, name if LANG == 'tr' else e(name), e(d0), kitap.paras(ps))


def intro_sections(key):
    """[(English heading, heading, paragraphs)] of an introduction in this language (sections are parallel across languages)"""
    return [(a[0], b[0], kitap.flat(b[1:])) for a, b in zip(V[key]['en']['s'], V[key][LANG]['s'])]


def intro_sec(key, heads):
    out = ''
    for en, h, tx in intro_sections(key):
        if en in heads: out += '<section class="arka"><h2>%s</h2>%s</section>' % (e(h), kitap.paras(tx))
    return out


def eky(i, anchor='fnt'):
    x = [y for y in V['EKY'] if y['id'] == i][0]
    return '<div class="ent" id="%s"><h3>%s</h3>%s</div>' % (anchor, e(F(x, 'a')), kitap.paras(kitap.flat(F(x, 'b'))))


TOK = {'s1': ['k29'], 'h30': ['k30'], 'h31': ['k31'], 'fnt': ['x:src-cellat'], 'fav': ['x:src-gozdeler-tasligi'], 'gal': ['x:src-mabeyn-yolu', 'x:src-gozdeler-dairesi']}


def tokens(it):
    if it[3] in TOK: return TOK[it[3]]
    out = []
    for part in re.split(r',\s*', it[2]):
        m = re.match(r'(\d+)[–-](\d+)$', part)
        out += [str(n) for n in range(int(m.group(1)), int(m.group(2)) + 1)] if m else [part]
    return out


def toc_box(b):
    bid, title, mins, area, items = b
    rows = ''.join('<p class="yil"><b>%s</b> · <a href="#%s">%s</a></p>' % (tnl(tokens(it)), it[3], X(it[0])) for k, it in enumerate(items))
    fig = '<figure><img src="../img/map_%s.png" alt="%s"/><figcaption>%s</figcaption></figure>' % (bid, X('Plan of the palace: you are here, %s') % X(title), X('You are here: %s. Left, the whole palace; right, the sights of this block, numbered as in the list.') % X(title))
    return '<div class="kutu"><h2>%s</h2>%s</div>%s' % (X('What you will see'), rows, fig)


def head(b):
    bid, title, mins, area, items = b
    k = [x[0] for x in BLOCKS].index(bid) + 1
    return ('<p class="kicker">%s</p><h1>%s</h1><p class="alt">%s</p><p class="sus">· · ·</p>' %
            (X('Block %d of %d · %d min · %s–%s') % (k, NB, mins, hm(STARTS[bid]), hm(STARTS[bid] + mins)), X(title), X(area)))


def nxt(bid):
    ids = [x[0] for x in BLOCKS]; k = ids.index(bid)
    p = '<a href="%s.xhtml">← %s</a>' % (ids[k - 1], X(BTITLE[ids[k - 1]])) if k else '<a href="giris.xhtml">← %s</a>' % X('Introduction')
    n = '<a href="%s.xhtml">%s →</a>' % (ids[k + 1], X(BTITLE[ids[k + 1]])) if k < NB - 1 else '<a href="tarih.xhtml">%s →</a>' % X('The palace in time')
    return '<p class="nav-alt">%s · <a href="giris.xhtml#plan">%s</a> · %s</p>' % (p, X('Timetable'), n)


def chap_links(stopnums):
    """'In the story of the palace' box of a stop, from the owner's file, with new links"""
    return ''


def story_box(n):
    s = S('text/stop-%02d.xhtml' % n); b = s.find('div', class_='rota-kutu')
    if not b: return ''
    for a in b.find_all('a'): a['href'] = 'tarih.xhtml#' + a['href'].split('.')[0]
    return '<div class="rota-kutu">%s</div>' % own(inner(b))


STOPNO = {1: 'k29', 20: '8', 21: '6'}   # owner's stops without "Plan no.": Imperial Gate, Gate of Felicity, Kitchens


def stop_head(n, t, alt, no, lead):
    """heading with the tour number in it (like the other entries), the Turkish name only when the title does not already give it"""
    pn = ' <span class="pn">%s</span>' % (X('No. %s') % tnl(re.split(r',\s*', no))) if no else ''
    a = '' if html.unescape(alt).lower() in html.unescape(t).lower() else '<p class="alt">%s</p>' % alt
    return '<div class="stop" id="s%d"><h2 class="stopt">%s%s</h2>%s<p class="lead">%s</p>' % (n, t, pn, a, lead)


def stop_full(n):
    t, alt, plan, lead, body = stop(n)
    if n == 1: body = own(''.join(str(x) for x in S('text/stop-01.xhtml').find_all('section', class_='govde'))) + '<p>%s</p>' % X('The gate stands opposite the royal entrance of Hagia Sophia, the mosque where the sultans usually attended Friday, tarawih and festival prayers. It was the only gate of the palace that could be passed on horseback, and it was guarded day and night.')
    h = stop_head(n, t, alt, plan or STOPNO.get(n, ''), lead)
    if plan:
        for part in re.split(r',\s*', plan):
            m = re.match(r'(\d+)[–-](\d+)$', part)
            for q in (range(int(m.group(1)), int(m.group(2)) + 1) if m else [int(part)]): body += nots(q, body)
    return h + body + story_box(n) + '</div>'


# ---------------------------------------------------------------- the blocks
def block(bid):
    B = [b for b in BLOCKS if b[0] == bid][0]
    h = head(B) + toc_box(B)
    if bid == 'b1':
        h += stage_sections(1, ['A court open to the public', 'Byzantion and the Greek names'])
        h += stop_full(1)
        h += ba_entry(30, 'h30').replace('</div>', '<p>%s</p></div>' % X('Because arms and trophies were kept here it was also called the Armoury (Cebehane). The antiquities collected here later moved to the new Archaeological Museum, opened in 1891 next to the Tiled Pavilion.'), 1)
        h += '<div class="ent" id="h31"><h3>%s</h3>' % X('The Imperial Mint and its museums') + \
             kitap.paras([x for en, hh, tx in intro_sections('BC') if en == 'The Mint and the service buildings' for x in tx]) + '</div>'
        h += intro_sec('DM', ['The Imperial Mint Museums today', 'The mint and how a coin was made', 'The Museum of Palace Porcelain', 'The Museum of Calligraphy',
                              'The Museum of the Royal Armoury', 'The Museum of the Mint and Industrial Instruments', 'The Gallery of Cartography'])
        h += stage_sections(1, ['Petitions and the Deavi Pavilion', 'Processions and ambassadors'])
        h += eky('src-cellat')
    elif bid == 'b2':
        h += d_entry(1, 'g1')
        h += stage_sections(1, ['What the name means', 'A courtyard of silence'])
        h += stop_full(2)
        h += d_entry(12) + d_entry(9, 'g9') + d_entry(10)
        h += stage_sections(1, ['The cisterns under the palace'])
        h += '<p>%s</p>' % X('The Gate of Felicity you see across the court is not the next stop. You come to it later, on the way back from the Third and Fourth Courtyards (block 7). From here the tour goes through the Carriage Gate into the Harem.')
        h += also([2, 3, 13, 14, 20, 23, 24, 25], 'Also in the courtyard', 'Smaller buildings you will pass; none needs a stop.')
    elif bid == 'b3':
        h += '<p>%s</p>' % X('The Harem is entered from the Second Courtyard through the Carriage Gate. First comes the general introduction to the Harem, then the rooms in the order of the walk.')
        h += intro_sec('HG', [en for en, hh, tx in intro_sections('HG')])
        h += d_entry(14, 'g14') + also([15, 16, 17, 18, 19], 'Around the Halberdiers’ quarters')
        h += stop_full(4)
        h += d_entry(73, 'g73') + d_entry(74) + d_entry(75) + stop_full(3)
        h += stop_full(5) + stop_full(6) + stop_full(7) + d_entry(93)
        h += stop_full(8) + stop_full(9) + d_entry(99, 'g99') + d_entry(100)
        h += eky('src-gozdeler-tasligi', 'fav') + eky('src-mabeyn-yolu', 'gal') + eky('src-gozdeler-dairesi', 'gal2')
        h += d_entry(113, 's10')
        h += stop_full(11)
        h += also([59, 60, 61, 62, 63, 64, 66, 67, 68, 69, 70, 71, 72, 76, 78, 80, 81, 82, 83, 84, 85, 86, 87, 89, 90, 91, 94, 95, 96,
                   101, 102, 103, 104, 105, 106, 107, 108, 109, 111, 112, 114, 115],
                  'Also in the Harem', 'The other rooms and courts of the Harem. The numbers are those of the interactive guide and its 3D model.')
    elif bid == 'b4':
        h += '<p>%s</p>' % X('You leave the Harem by the Aviary Gate and step out into the Third Courtyard. This block covers the east side of the court.')
        h += stage_sections(3, ['What the name means', 'When it was built', 'The Enderun School', 'The pages’ dormitories'])
        h += ''.join(stop_full(n) for n in (12, 13, 14))
        h += also([26, 27, 28, 29, 30, 31, 32, 34, 35, 36], 'Also in the Third Courtyard', 'Rooms of the pages around the east side of the court.')
    elif bid == 'b5':
        h += '<p>%s</p>' % X('You reach the Fourth Courtyard along the east side of the Third Courtyard.')
        h += stage_sections(4, ['What the name means', 'When it was built', 'The Tulip Garden and the Tulip Period', 'What visitors see today'])
        h += stop_full(15) + '<div id="g53"></div>' + d_entry(53) + stop_full(16)
        h += '<div id="g50"></div>' + d_entry(50) + d_entry(51) + stop_full(17)
        h += also([54, 55, 56, 58], 'Also on the terraces')
    elif bid == 'b6':
        h += '<p>%s</p>' % X('Go down the stairs and come back into the Third Courtyard from the west side. The Sacred Relics exhibition and the Library are here; then the door beside the Audience Chamber leads out to the Second Courtyard.')
        h += ''.join(stop_full(n) for n in (18, 19))
        h += d_entry(37, 'g37') + also([38, 39, 41, 42, 43, 44, 45], 'Also in the Third Courtyard', 'Rooms of the pages and of the Privy Chamber around the court.')
    elif bid == 'b7':
        h += '<p>%s</p>' % X('You come back into the Second Courtyard by the door beside the Audience Chamber and stand before the Gate of Felicity. The kitchens run along the east side of the court.')
        h += stop_full(20)
        h += stop_full(21)
        h += '<div id="g4"></div>' + d_entry(5) + d_entry(4) + '<div id="g7"></div>' + d_entry(7)
    elif bid == 'b8':
        h += '<p>%s</p>' % X('From the kitchens walk to the Funeral Gate and take the road down to the old stables, today the Clock Collection. When you have seen it, go back to the Funeral Gate and leave the museum part of the palace by the west side into the First Courtyard.')
        h += d_entry(24, 'g24')
        h += stop_full(22)
        h += d_entry(21, 'g21') + d_entry(3, 'g3')
    return h + nxt(bid)


# ---------------------------------------------------------------- front matter, history, appendices
def timetable():
    rows = ''.join('<p class="yil"><b>%d.</b> <a href="%s.xhtml">%s</a> · %s · %s</p>' % (k + 1, b[0], X(b[1]), X('%d min') % b[2], X('starts at %s') % hm(STARTS[b[0]])) for k, b in enumerate(BLOCKS))
    return rows + '<p class="yil"><b>%s</b> · %s · 4:00</p>' % (X('Total'), X('%d min') % 240)


def giris():
    P = lambda items: ''.join('<p>%s</p>' % X(t) for t in items)
    h = '<h1>%s</h1><p class="sus">· · ·</p>' % X('How to use this book')
    h += P([
        'This book is a four-hour tour of Topkapı Palace, cut into eight blocks. After this introduction each block is independent: you can read one on the spot, skip one or do them in another order. The blocks follow the walk below, from the public courtyards inwards, through the Harem and the Third and Fourth Courtyards, and back to the kitchens and the stables.',
        'Each block opens with a short list of what you will see, with the number of each sight. Then come the sights in full, and last the smaller buildings you pass on the way.',
        'Dates. Where the sources disagree about a date, the book gives the commonly accepted one, or an estimate when there is none. The earliest buildings are the most uncertain.',
        'Names and numbers. Buildings are named in English with the Ottoman or Turkish name beside them. Each building has one number, counted along the tour; it is the same number as in the interactive Topkapı guide (plan index and 3D model).',
        'Times. Each block has its own time and a little walking is included; the eight blocks add up to exactly four hours. Opening days, hours and which sections are open can change, so please check the official museum information before your visit. The Harem and the Treasury are the busiest places; give them the full time.',
        'Voice. The texts state the common view and do not name researchers.'])
    h += '<h2 id="plan">%s</h2>' % X('The tour at a glance') + timetable()
    h += '<figure><img src="../img/map_overview.png" alt="%s"/><figcaption>%s</figcaption></figure>' % (X('The eight blocks on the palace plan'), X('The eight blocks on the plan of the palace. The numbers are the block numbers.'))
    h += '<p>%s</p>' % X('The route is a suggestion. The Imperial Mint museums in the First Courtyard are a visit of their own (one to two hours) and are not counted in the four hours.')
    h += '<h2>%s</h2>' % X('A first orientation') + P([
        'The three parts of the plan. The palace has three linked parts. The Birun, the outer service, held the Council, the treasury, the kitchens and the stables. The Enderun, the inner service, was the sultan’s private palace with the pages’ school and the Treasury. The Harem was the family quarter. Four courtyards connect them, each more private than the last. A visitor moving from the First Courtyard to the Third passed through a series of gates that marked rank and distance from the sultan.'])
    h += ''.join('<p class="yil"><b>%s</b> · %s · %s</p>' % (X('Block %s') % x[0], X(x[1]), X(x[2])) for x in [
        ('1', 'First Courtyard (Birun)', 'Imperial Gate'), ('2', 'Second Courtyard (Birun)', 'Gate of Salutation'),
        ('3', 'Harem', 'Carriage Gate, Gate of the Curtain'), ('4', 'Third Courtyard, east side (Enderun)', 'Aviary Gate'),
        ('5', 'Fourth Courtyard (terraces)', 'from the Third Courtyard'), ('6', 'Third Courtyard, west side', 'back from the Fourth Courtyard'),
        ('7', 'Gate of Felicity and the Kitchens', 'door beside the Audience Chamber'), ('8', 'Royal Stables and the Clock Collection', 'Funeral Gate')])
    h += intro_sec('GN', ['What the name means', 'Where it stands', 'When work began', 'From palace to museum']).replace('<h2>', '<h3>').replace('</h2>', '</h3>')
    h += '<p class="nav-alt"><a href="b1.xhtml">%s →</a> · <a href="tarih.xhtml">%s</a></p>' % (X('The First Courtyard'), X('The palace in time'))
    return h


def tarih_chapters():
    """the owner's ten history chapters, with the stop lists pointing at the new blocks"""
    out = []
    names = {}
    for n in range(1, 23):
        names[n] = stop(n)[0]   # escaped, translated
    for k in range(1, 11):
        s = S('text/ch-%d.xhtml' % k)
        kick = s.find('p', class_='kicker').get_text(); title = s.find('h1').get_text(); lead = s.find('p', class_='lead').get_text()
        kutu = own(''.join(str(x) for x in s.find_all('div', class_='kutu'))); body = own(fix(''.join(str(x) for x in s.find_all('section'))))
        rk = s.find('div', class_='rota-kutu'); lis = ''
        if rk:
            for a in rk.find_all('a'):
                m = re.search(r'Stop (\d+)', a.get_text()); n = int(m.group(1))
                lis += '<li><a href="%s.xhtml#s%d">%s</a> <span class="dk">(%s)</span></li>' % (STOPBLOCK[n], n, names[n], X(BTITLE[STOPBLOCK[n]]))
        out.append(('ch-%d' % k, '<h2 id="ch-%d" class="chap"><span class="kicker">%s</span>%s</h2><p class="lead">%s</p>%s%s%s' % (
            k, TMX.T(e(kick)), TMX.T(e(title)), TMX.T(e(lead)), kutu, body, '<div class="rota-kutu"><h2>%s</h2><ul>%s</ul></div>' % (X('On the tour'), lis) if lis else '')))
    return out


def tarih():
    h = '<h1>%s</h1><p class="sus">· · ·</p><p class="lead">%s</p>' % (X('The palace in time'), X('The history of Topkapı in ten chapters, from the hill of Byzantion to the museum. Each chapter ends with the places on the tour where you can still see what it describes.'))
    h += ''.join(x[1] for x in tarih_chapters())
    return h


def appendix(name, h1):
    s = S('text/%s.xhtml' % name)
    body = s.find('body'); b = body.find('h1'); b.extract()
    return '<h1>%s</h1>%s' % (X(h1), own(fix(inner(body))))


def sultans():
    h = appendix('sultanlar', 'The sultans at a glance')
    return h.replace('<h1>%s</h1>' % X('The sultans at a glance'), '<h1>%s</h1>' % X('The sultans of the Topkapı era at a glance'))


def other():
    return ('<h1>Other routes</h1><p class="sus">· · ·</p><p>The interactive guide also suggests shorter walks. Stop names are given in the order of each route. '
            'Each of them is a part of this tour, so the blocks above give the detail.</p>' + re.sub(r'^.*?</p>', '', inner(S('text/diger.xhtml').find('body')).split('<p class="sus">· · ·</p>', 1)[1].replace('<p>The interactive guide also suggests shorter walks. Stop names are given in the order of each route.</p>', ''), count=0))


def sources():
    s = S('text/kaynakca.xhtml'); body = s.find('body'); body.find('h1').extract()
    x = fix(inner(body))
    x = x.replace('Typeset in Crimson Text (SIL Open Font License).',
                  'This book merges two books: “Topkapı Palace: Four Centuries, Four Hours” (the history chapters, the stop texts, the who’s who, the glossary and the tile guide) and the Topkapı guide (the introductions to the courtyards and the plan entries that fill the gaps: the First Courtyard buildings, the smaller buildings of each courtyard, the Fourth Courtyard pavilions). The stops were regrouped into eight blocks and the times were set to 240 minutes. Repeated passages were removed and the figures for the palace kitchens were made consistent.<br/>Typeset in Crimson Text (SIL Open Font License).')
    return '<h1>Sources and method</h1>' + x


# ---------------------------------------------------------------- packaging
CSS_EXTRA = '''\nfigure img{max-width:100%;height:auto}\n
h2.stopt{font-size:1.5em;text-align:center;margin:2em 0 .1em;color:#1c2c47;page-break-before:always;break-before:page}
h2.chap{font-size:1.4em;text-align:center;margin:2em 0 .2em;page-break-before:always;break-before:page}
h2.chap .kicker{display:block;margin:0 0 .3em}
.stop{margin-top:1em}.ent{margin:1em 0}.ent h3{margin-top:1.2em}.pn{font-style:normal;font-weight:normal;font-size:.8em;color:#8a5f1f;letter-spacing:.03em}
.d{font-style:italic;text-indent:0;margin:.1em 0 .5em}.tl{text-indent:0}
ul.also{margin:.4em 0;padding-left:1.1em}ul.also li{margin:.35em 0;text-align:left}
.yil{text-indent:0;text-align:left;margin:.35em 0}
'''


def clean(h):
    """reader-friendly markup: no tables, no stand-alone label lines, no ornament lines"""
    h = h.replace('<p class="sus">· · ·</p>', '').replace('<p class="etiket">Story</p>', '')
    def years(m):
        return ''.join('<p class="yil"><b>%s</b> — %s</p>' % (a, b) for a, b in re.findall(r'<tr><td class="t">(.*?)</td><td>(.*?)</td></tr>', m.group(0), re.S))
    h = re.sub(r'<table class="tarihler">.*?</table>', years, h, flags=re.S)
    def rows(m):
        out = ''
        for r in re.findall(r'<tr>(.*?)</tr>', m.group(0), re.S):
            c = re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)
            if len(c) == 3: out += '<p class="yil"><b>%s</b> · %s · %s</p>' % tuple(c)
        return out
    h = re.sub(r'<table(?! class="tarihler")[^>]*>.*?</table>', rows, h, flags=re.S)
    return h


def maps():
    import tur4_map as TM
    from PIL import Image
    def png(im):
        o = io.BytesIO(); im.convert('P', palette=Image.ADAPTIVE, colors=48).save(o, 'PNG', optimize=True); return o.getvalue()
    out = {}
    for k, b in enumerate(BLOCKS):
        items = [(tnl(tokens(it)), tokens(it)) for it in b[4]]
        out['map_' + b[0]] = png(TM.block_map(Z, b[1], items, TM.PALETTE[k], link=None, here=html.unescape(X('YOU ARE HERE'))))
    out['map_overview'] = png(TM.overview(Z, [(k + 1, [t for it in b[4] for t in tokens(it)]) for k, b in enumerate(BLOCKS)]))
    return out


def cover_path():
    p = os.path.join(HERE, 'tur4', 'cover_%s.jpg' % LANG)
    return p if os.path.exists(p) else COVER


def outpath(L): return os.path.join(OUTD, 'topkapi-four-hours-%s.epub' % L)


def build(L='en'):
    setlang(L); OUTF = outpath(L)
    MAPS = maps()
    cssb = Z.read('OEBPS/css/kitap.css').decode('utf-8') + CSS_EXTRA
    pages = [('kapak', X('Cover'), '<div class="kapak"><img src="../img/cover.jpg" alt="%s"/></div>' % X('Cover: Topkapı. The Four-Hour Tour.'), 'cover'),
             ('baslik', X('Title page'), '<div class="baslik"><p class="ust">· · ·</p><h1>TOPKAPI</h1><p class="alt">%s</p><p>%s</p><p class="kunye">Istanbul · 09.12.2026<br/>%s</p></div>' % (X('The Four-Hour Tour'), X('Eight blocks through the courtyards and the Harem, minute by minute'), X('Texts follow the interactive Topkapı guide.')), 'titlepage'),
             ('giris', X('How to use this book'), giris(), 'preface')]
    for b in BLOCKS: pages.append((b[0], '%d. %s · %s' % ([x[0] for x in BLOCKS].index(b[0]) + 1, X(b[1]), X('%d min') % b[2]), block(b[0]), 'bodymatter chapter'))
    pages += [('tarih', X('The palace in time'), tarih(), 'appendix'),
              ('sultanlar', X('The sultans at a glance'), sultans(), 'appendix'),
              ('kimdir', X('Who’s who'), appendix('kimdir', 'Who’s who'), 'appendix'),
              ('sozluk', X('Glossary'), appendix('sozluk', 'Glossary'), 'glossary'),
              ('cini', X('Tiles of the palace'), appendix('cini', 'Tiles of the Palace (İznik and Kütahya)'), 'appendix')]
    def page(title, body, typ):   # title: escaped
        return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="%s" lang="%s"><head><meta charset="utf-8"/>'
                '<title>%s</title><link rel="stylesheet" type="text/css" href="../css/kitap.css"/></head><body epub:type="%s">%s</body></html>') % (L, L, title, typ, body)
    # contents page with block / sight links
    nav = '<nav epub:type="toc" id="toc"><h1>%s</h1><ol>' % X('Contents')
    nav += '<li><a href="giris.xhtml">%s</a></li>' % X('How to use this book')
    for k, b in enumerate(BLOCKS):
        nav += '<li><a href="%s.xhtml">%d. %s · %s</a><ol>%s</ol></li>' % (b[0], k + 1, X(b[1]), X('%d min') % b[2], ''.join('<li><a href="%s.xhtml#%s">%s</a></li>' % (b[0], i[3], X(i[0])) for i in b[4]))
    nav += '<li><a href="tarih.xhtml">%s</a></li>' % X('The palace in time') + ''.join('<li><a href="%s.xhtml">%s</a></li>' % (p[0], p[1]) for p in pages if p[0] in ('sultanlar', 'kimdir', 'sozluk', 'cini')) + '</ol></nav>'
    ident = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'https://github.com/mhsnlsy/topkapi-guide/four-hours-' + L))
    items = ['<item id="nav" href="text/icindekiler.xhtml" media-type="application/xhtml+xml" properties="nav"/>', '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
             '<item id="css" href="css/kitap.css" media-type="text/css"/>', '<item id="kapakimg" href="img/cover.jpg" media-type="image/jpeg" properties="cover-image"/>']
    for mk in MAPS: items.append('<item id="%s" href="img/%s.png" media-type="image/png"/>' % (mk, mk))
    for i, f in enumerate(['Bold', 'Italic', 'Regular', 'SemiBold']): items.append('<item id="font%d" href="fonts/CrimsonText-%s.ttf" media-type="font/ttf"/>' % (i, f))
    spine = []; ncx = []
    order = [('kapak', None)] + [('baslik', None), ('icindekiler', None)] + [(p[0], p[1]) for p in pages[2:]]
    for p in pages: items.append('<item id="%s" href="text/%s.xhtml" media-type="application/xhtml+xml"/>' % (p[0], p[0]))
    items.append('<item id="icindekiler" href="text/icindekiler.xhtml" media-type="application/xhtml+xml"/>') if False else None
    spine = ['kapak', 'baslik', 'nav'] + [p[0] for p in pages[2:]]
    spine = ''.join('<itemref idref="%s"/>' % i for i in spine)
    n = 0
    for p in pages[2:]:
        n += 1; ncx.append('<navPoint id="n%d" playOrder="%d"><navLabel><text>%s</text></navLabel><content src="text/%s.xhtml"/></navPoint>' % (n, n, p[1], p[0]))
    opf = ('<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="%s"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
           '<dc:identifier id="bookid">%s</dc:identifier><dc:title>%s</dc:title><dc:creator>Topkapı Palace Guide</dc:creator><dc:language>%s</dc:language>'
           '<dc:subject>%s</dc:subject><dc:subject>%s</dc:subject><dc:description>%s</dc:description>'
           '<dc:date>2026-12-09</dc:date><meta property="dcterms:modified">2026-12-09T00:00:00Z</meta><meta name="cover" content="kapakimg"/></metadata><manifest>%s</manifest><spine toc="ncx">%s</spine></package>') % (
               L, ident, X('Topkapı Palace: The Four-Hour Tour'), L, X('Topkapı Palace'), X('Istanbul'),
               X('A four-hour tour of Topkapı Palace in eight blocks (First, Second, Third and Fourth Courtyards, the Harem, the Kitchens and the Clock Collection), with the history of the palace and the building numbers of the interactive guide.'), ''.join(items), spine)
    toc = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="%s"/></head><docTitle><text>%s</text></docTitle><navMap>%s</navMap></ncx>') % (ident, X('Topkapı Palace: The Four-Hour Tour'), ''.join(ncx))
    T = (2026, 12, 9, 0, 0, 0)
    def add(z, name, data, comp=zipfile.ZIP_DEFLATED):
        zi = zipfile.ZipInfo(name, T); zi.compress_type = comp; zi.external_attr = 0o644 << 16
        z.writestr(zi, data.encode('utf-8') if isinstance(data, str) else data)
    with zipfile.ZipFile(OUTF, 'w') as z:
        add(z, 'mimetype', 'application/epub+zip', zipfile.ZIP_STORED)
        add(z, 'META-INF/container.xml', '<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        add(z, 'OEBPS/content.opf', opf); add(z, 'OEBPS/toc.ncx', toc); add(z, 'OEBPS/css/kitap.css', cssb)
        add(z, 'OEBPS/img/cover.jpg', open(cover_path(), 'rb').read())
        for mk, data in MAPS.items(): add(z, 'OEBPS/img/%s.png' % mk, data)
        for f in ('Bold', 'Italic', 'Regular', 'SemiBold'): add(z, 'OEBPS/fonts/CrimsonText-%s.ttf' % f, Z.read('OEBPS/fonts/CrimsonText-%s.ttf' % f))
        add(z, 'OEBPS/text/icindekiler.xhtml', page(X('Contents'), nav, 'toc'))
        for p in pages: add(z, 'OEBPS/text/%s.xhtml' % p[0], page(p[1], clean(p[2]), p[3]))
    return OUTF


if __name__ == '__main__':
    a = sys.argv[1:] or ['all']
    for L in (LANGS if 'all' in a else [x for x in a if x in LANGS]):
        p = build(L); n = TMX.report()
        print(p, os.path.getsize(p), ('— %d units without translation (kay/tur4/_eksik_%s.json)' % (n, L)) if n else '')
