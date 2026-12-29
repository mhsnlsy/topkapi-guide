# E-book generator: the whole guide (introductions, plan entries, encyclopedia, bibliography) as EPUB 3 and PDF,
# one edition per language (en, tr, es). EPUB uses the standard library only (runs in `npm run build`);
# PDF needs Playwright/Chromium and is made on demand: `python3 kay/kitap.py pdf` (see AGENTS.md).
import html, json, os, re, sys, unicodedata, uuid, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
OUT = os.path.join(ROOT, 'worker', 'public', 'ebook')
LS = ('en', 'tr', 'es')
STAMP = '2026-12-09T00:00:00Z'  # fixed so rebuilding does not change the files

UI = {
 'en': dict(title='Topkapı Palace Guide', sub='Introductions, plan entries and encyclopedia', toc='Contents', about='About this guide',
  about_p=['The texts state the common view. Where sources give different dates, the common view or an estimate is given. The sources are listed in the Bibliography at the end.',
           'Some sections can be closed on a given day. Please check the official museum information before your visit.'],
  tiles='Tiles', also='Also in the 3D model', enc='Encyclopedia', bib='Bibliography', key='Key event', here='At Topkapı', page='Page',
  kinds=dict(person='People', institution='Institutions', concept='Concepts', place='Places', event='Events', object='Objects'), lang='en'),
 'tr': dict(title='Topkapı Sarayı Rehberi', sub='Girişler, plan maddeleri ve ansiklopedi', toc='İçindekiler', about='Bu rehber hakkında',
  about_p=['Metinler yaygın kabul gören görüşü aktarır. Kaynakların farklı tarih verdiği durumlarda yaygın görüş veya bir tahmin verilir. Kaynaklar sonda Kaynakça bölümünde listelenir.',
           'Bazı bölümler bazı günler kapalı olabilir. Gezmeden önce müzenin resmî bilgilerine bakın.'],
  tiles='Çini', also='3B modelde ayrıca', enc='Ansiklopedi', bib='Kaynakça', key='Öne çıkan olay', here="Topkapı'da", page='Sayfa',
  kinds=dict(person='Kişiler', institution='Kurumlar', concept='Kavramlar', place='Yerler', event='Olaylar', object='Eşyalar'), lang='tr'),
 'es': dict(title='Guía del Palacio de Topkapı', sub='Introducciones, entradas del plano y enciclopedia', toc='Índice', about='Sobre esta guía',
  about_p=['Los textos exponen la opinión más extendida. Cuando las fuentes dan fechas distintas, se da la opinión común o una estimación. Las fuentes figuran en la Bibliografía al final.',
           'Algunas zonas pueden estar cerradas un día determinado. Consulte la información oficial del museo antes de su visita.'],
  tiles='Azulejos', also='También en el modelo 3D', enc='Enciclopedia', bib='Bibliografía', key='Hecho clave', here='En Topkapı', page='Página',
  kinds=dict(person='Personas', institution='Instituciones', concept='Conceptos', place='Lugares', event='Acontecimientos', object='Objetos'), lang='es'),
}
AREAS = ('BC', 'AV', 'TC', 'FC', 'HG')  # First Courtyard ... Harem, in visiting order
AREA_SEC = {'AV': 'Second Courtyard and surroundings', 'TC': 'Third Courtyard (Enderun)', 'FC': 'Fourth Courtyard', 'HG': 'Harem', 'BC': 'First Courtyard'}
e = lambda s: html.escape(str(s), quote=False)
sl = lambda s: ''.join(c for c in unicodedata.normalize('NFKD', s.replace('İ', 'i').replace('I', 'ı').casefold()) if not unicodedata.combining(c))


def flat(x):
    """strings of a text field that may be a string, a [text, ''] pair, or a list of those"""
    if isinstance(x, str): return [x] if x.strip() else []
    out = []
    for y in x or []: out += flat(y)
    return out


def paras(items): return ''.join('<p>%s</p>' % e(t) for t in items if t and t.strip())


def load():
    V = json.load(open(os.path.join(ROOT, 'veri.json'), encoding='utf-8'))
    import graf
    return V, graf.kur(os.path.join(ROOT, 'veri.json'))['N']


def bibliography():
    lt = open(os.path.join(HERE, 'liste.tpl.html'), encoding='utf-8').read()
    ps = re.findall(r'<p>((?:(?!</p>).)*?(?:Üniversitesi|Yayınları|Wikimedia|Ansiklopedisi|Aydın Gastronomy)(?:(?!</p>).)*?)</p>', lt)
    out = []
    for p in ps:
        p = re.sub(r'<(?!/?i>)[^>]*>', '', p)  # keep only <i>
        out.append(''.join(('<i>' if t == '<i>' else '</i>' if t == '</i>' else e(html.unescape(t))) for t in re.split(r'(</?i>)', p)))
    return out


def book(L):
    """-> list of chapters (id, title, body html); the first has no h1 of its own (cover)"""
    V, N = load()
    U = UI[L]
    F = lambda d, k: d.get(k + 'S') if L == 'es' else d.get(k + 'E') if L == 'en' else d.get(k)
    ch = []
    # about
    ch.append(('about', U['about'], '<h1>%s</h1>%s' % (e(U['about']), paras(U['about_p']))))

    def intro(k):
        g = V[k][L]
        h = '<h1>%s</h1>' % e(g['t'])
        if g.get('d'): h += '<p class="lead">%s</p>' % e(g['d'])
        for s in g['s']:
            h += '<h2>%s</h2>%s' % (e(s[0]), paras(flat(s[1:])))
        return h
    ch.append(('gn', V['GN'][L]['t'], intro('GN')))
    eky = {}
    for x in V['EKY']: eky.setdefault(x['skE'], []).append(x)
    for k in AREAS:
        h = intro(k)
        if k == 'BC':  # the First Courtyard buildings have their own data
            h += '<h2>%s</h2>' % e(U['kinds'] and {'en': 'Buildings', 'tr': 'Yapılar', 'es': 'Edificios'}[L])
            for n in sorted(V['BAN'], key=int):
                rec = V['BAS'][n] if L == 'es' else V['BAE'][n] if L == 'en' else V['BA'][n][1:]
                h += '<section id="k%s"><h3>%s</h3><p class="d">%s</p>%s</section>' % (n, e(V['BANS'][n] if L == 'es' else V['BAN'][n] if L == 'en' else V['BAN'][n]), e(rec[0]), paras(flat(rec[1:])))
        else:
            h += '<h2>%s</h2>' % e({'en': 'Entries', 'tr': 'Maddeler', 'es': 'Entradas'}[L])
            for d in sorted(V['D'], key=lambda d: d['tn']):
                if d['sE'] != AREA_SEC[k]: continue
                h += '<section id="b%d"><h3>%d. %s</h3>' % (d['n'], d['tn'], e(F(d, 'a')))
                if F(d, 't'): h += '<p class="d">%s</p>' % e(F(d, 't'))
                h += paras(flat(F(d, 'b')))
                c = flat(F(d, 'c'))
                if c: h += '<p class="tl"><b>%s</b></p>%s' % (e(U['tiles']), paras(c))
                h += '</section>'
        ex = eky.get(AREA_SEC[k], [])
        if ex:
            h += '<h2>%s</h2>' % e(U['also'])
            for x in ex:
                h += '<section id="%s"><h3>%s</h3>%s</section>' % (e(x['id']), e(F(x, 'a')), paras(flat(F(x, 'b'))))
        ch.append((k.lower(), V[k][L]['t'], h))
    # tile guide
    ch.append(('cn', V['CN'][L]['t'], intro('CN')))
    ch.append(('dm', V['DM'][L]['t'], intro('DM')))  # Imperial Mint museums
    # encyclopedia: everything that is not a plan building, grouped by kind
    kinds = {}
    for i, n in N.items():
        if n['k'] == 'building' or n.get('n'): continue
        kinds.setdefault(n['k'], []).append((i, n))
    ench = []
    for kd in ('person', 'institution', 'concept', 'place', 'event', 'object'):
        items = sorted(kinds.get(kd, []), key=lambda t: sl(t[1]['t'][L]))
        if not items: continue
        h = '<h1>%s</h1>' % e(U['kinds'][kd])
        for i, n in items:
            x = n['x'][L]
            h += '<section id="e-%s"><h2>%s</h2>' % (e(i), e(n['t'][L]))
            if n.get('kart'):
                h += '<p class="d">%s</p>' % e(n['d'][L])
                h += paras([x[0]])
                if len(x) > 1 and x[1]: h += '<p><b>%s.</b> %s</p>' % (e(U['key']), e(x[1]))
                if len(x) > 2 and x[2]: h += '<p><b>%s.</b> %s</p>' % (e(U['here']), e(x[2]))
                h += paras(x[3:])
            else:
                h += paras(x)
            h += '</section>'
        ench.append(('enc-' + kd, U['kinds'][kd], h))
    ch.append(('enc', U['enc'], '<h1>%s</h1><p>%s</p>' % (e(U['enc']), e({'en': 'People, institutions, concepts, places, events and objects mentioned in the guide.', 'tr': 'Rehberde geçen kişiler, kurumlar, kavramlar, yerler, olaylar ve eşyalar.', 'es': 'Personas, instituciones, conceptos, lugares, acontecimientos y objetos que aparecen en la guía.'}[L]))))
    ch += ench
    ch.append(('bib', U['bib'], '<h1>%s</h1>%s' % (e(U['bib']), ''.join('<p class="bib">%s</p>' % b for b in bibliography()))))
    return ch


CSS = '''body{font-family:serif;line-height:1.5;margin:0 .4em}h1{font-size:1.7em;line-height:1.2;margin:1.2em 0 .6em;page-break-before:always;break-before:page}
h2{font-size:1.25em;margin:1.4em 0 .4em;page-break-after:avoid}h3{font-size:1.1em;margin:1.2em 0 .2em;page-break-after:avoid}p{margin:.5em 0;text-align:left}
.lead{font-style:italic}.d{font-style:italic;margin:.1em 0 .5em}.tl{margin-bottom:0}.bib{padding-left:1.4em;text-indent:-1.4em;font-size:.92em}
.cover{text-align:center;margin-top:30%}.cover h1{page-break-before:avoid;font-size:2.2em}.cover p{font-style:italic}
nav ol{list-style:none;padding-left:0}nav li{margin:.3em 0}'''


def xhtml(L, title, body, extra_head=''):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="%s" lang="%s"><head><meta charset="utf-8"/>'
            '<title>%s</title><link rel="stylesheet" type="text/css" href="style.css"/>%s</head><body>%s</body></html>') % (L, L, e(title), extra_head, body)


def epub(L):
    U = UI[L]
    ch = book(L)
    files = [('cover', U['title'], '<div class="cover"><h1>%s</h1><p>%s</p><p>Topkapı Palace</p></div>' % (e(U['title']), e(U['sub'])))] + ch
    ident = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'https://github.com/mhsnlsy/topkapi-guide/' + L))
    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>', '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>', '<item id="css" href="style.css" media-type="text/css"/>']
    spine = []
    navli, ncx = [], []
    for i, (cid, title, body) in enumerate(files):
        manifest.append('<item id="%s" href="%s.xhtml" media-type="application/xhtml+xml"/>' % (cid, cid))
        spine.append('<itemref idref="%s"/>' % cid)
        if cid != 'cover':
            navli.append('<li><a href="%s.xhtml">%s</a></li>' % (cid, e(title)))
            ncx.append('<navPoint id="n%d" playOrder="%d"><navLabel><text>%s</text></navLabel><content src="%s.xhtml"/></navPoint>' % (i, len(ncx) + 1, e(title), cid))
    nav = xhtml(L, U['toc'], '<nav epub:type="toc" id="toc"><h1>%s</h1><ol>%s</ol></nav>' % (e(U['toc']), ''.join(navli)))
    opf = ('<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="%s"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
           '<dc:identifier id="uid">%s</dc:identifier><dc:title>%s</dc:title><dc:language>%s</dc:language><dc:creator>Muhsin</dc:creator><meta property="dcterms:modified">%s</meta></metadata>'
           '<manifest>%s</manifest><spine toc="ncx">%s</spine></package>') % (L, ident, e(U['title']), L, STAMP, ''.join(manifest), ''.join(spine))
    toc = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="%s"/></head><docTitle><text>%s</text></docTitle><navMap>%s</navMap></ncx>') % (ident, e(U['title']), ''.join(ncx))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, 'topkapi-guide-%s.epub' % L)
    T = (2026, 12, 9, 0, 0, 0)

    def add(z, name, data, comp=zipfile.ZIP_DEFLATED):
        zi = zipfile.ZipInfo(name, T); zi.compress_type = comp; zi.external_attr = 0o644 << 16
        z.writestr(zi, data.encode('utf-8') if isinstance(data, str) else data)
    with zipfile.ZipFile(path, 'w') as z:
        add(z, 'mimetype', 'application/epub+zip', zipfile.ZIP_STORED)
        add(z, 'META-INF/container.xml', '<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        add(z, 'OEBPS/content.opf', opf); add(z, 'OEBPS/nav.xhtml', nav); add(z, 'OEBPS/toc.ncx', toc); add(z, 'OEBPS/style.css', CSS)
        for cid, title, body in files: add(z, 'OEBPS/%s.xhtml' % cid, xhtml(L, title, body))
    return path


def one_html(L):
    """single page for the PDF: cover, contents with links, all chapters"""
    U = UI[L]
    ch = book(L)
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (cid, e(t)) for cid, t, _ in ch)
    body = '<div class="cover"><h1>%s</h1><p>%s</p><p>Topkapı Palace</p></div><h1 id="toc">%s</h1><ol>%s</ol>' % (e(U['title']), e(U['sub']), e(U['toc']), toc)
    for cid, t, b in ch: body += '<div id="%s"></div>%s' % (cid, b)
    return '<!doctype html><html lang="%s"><head><meta charset="utf-8"><title>%s</title><style>%s\n@page{margin:18mm 16mm 20mm}body{font-size:10.5pt;margin:0;font-family:"Noto Serif","DejaVu Serif",Georgia,serif}.cover{margin-top:70mm}h1{font-size:19pt}section{break-inside:avoid-page}</style></head><body>%s</body></html>' % (L, e(U['title']), CSS, body)


def pdf(langs=LS):
    from playwright.sync_api import sync_playwright
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for L in langs:
            pg = b.new_page(); pg.set_content(one_html(L), wait_until='load')
            pg.pdf(path=os.path.join(OUT, 'topkapi-guide-%s.pdf' % L), format='A5', print_background=False, display_header_footer=True,
                   header_template='<span></span>', footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#666"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
                   margin=dict(top='18mm', bottom='20mm', left='16mm', right='16mm'))
            pg.close()
        b.close()


def manifest(langs):
    """sizes (bytes) of the files that exist; written to worker/public/ebook/manifest.json and injected into the 3D page"""
    m = {}
    for L in langs:
        for f in ('epub', 'pdf'):
            p = os.path.join(OUT, 'topkapi-guide-%s.%s' % (L, f))
            if os.path.exists(p): m.setdefault(L, {})[f] = os.path.getsize(p)
    for L in LS:  # the four-hour tour (made by kay/tur4.py, PDFs by kay/tur4_pdf.py), one per language
        for f in ('epub', 'pdf'):
            x = os.path.join(OUT, 'topkapi-four-hours-%s.%s' % (L, f))
            if os.path.exists(x): m.setdefault('tur', {}).setdefault(L, {})[f] = os.path.getsize(x)
    os.makedirs(OUT, exist_ok=True)
    json.dump(m, open(os.path.join(OUT, 'manifest.json'), 'w'), separators=(',', ':'))
    return m


def epub_all(langs=LS):
    for L in langs: epub(L)
    return manifest(langs)


if __name__ == '__main__':
    a = sys.argv[1:] or ['epub']
    if 'epub' in a: print(epub_all())
    if 'pdf' in a: pdf(); print(manifest(LS))
