# E-books: EPUB structure for all languages, PDFs present, and the 3D page's E-book button/popover.
import json, os, re, sys, zipfile, zlib, xml.dom.minidom as M
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
man = json.load(open('worker/public/ebook/manifest.json'))
for L in ('en', 'tr', 'es'):
    p = 'worker/public/ebook/topkapi-guide-%s.epub' % L
    z = zipfile.ZipFile(p); n = z.namelist()
    assert n[0] == 'mimetype' and z.infolist()[0].compress_type == 0 and z.read('mimetype') == b'application/epub+zip'
    for f in n:
        if f.endswith(('.xhtml', '.opf', '.ncx', '.xml')): M.parseString(z.read(f))
    opf = z.read('OEBPS/content.opf').decode()
    for href in re.findall(r'href="([^"]+)"', opf): assert 'OEBPS/' + href in n, href
    assert 'dc:language>%s<' % L in opf
    txt = ''.join(z.read(f).decode() for f in n if f.endswith('.xhtml'))
    assert len(re.findall(r'<section id="b\d+"', txt)) == 115 and len(re.findall(r'<section id="e-', txt)) >= 100, L
    assert 'undefined' not in txt and '>None<' not in txt
    pdf = open('worker/public/ebook/topkapi-guide-%s.pdf' % L, 'rb').read()
    assert pdf[:5] == b'%PDF-' and len(re.findall(rb'/Type\s*/Page[^s]', pdf)) > 100, L
    assert man[L]['epub'] == os.path.getsize(p)
    print(L, 'ok', man[L])
# the merged four-hour tour in three languages: 7 blocks, 240 minutes, links resolve, PDF present
for L in ('en', 'tr', 'es'):
    p = 'worker/public/ebook/topkapi-four-hours-%s.epub' % L
    z = zipfile.ZipFile(p); n = z.namelist()
    assert n[0] == 'mimetype' and z.infolist()[0].compress_type == 0
    for f in n:
        if f.endswith(('.xhtml', '.opf', '.ncx', '.xml')): M.parseString(z.read(f))
    ids = {(f.split('/')[-1], i) for f in n if f.endswith('.xhtml') for i in re.findall(r'id="([^"]+)"', z.read(f).decode())}
    for f in n:
        if f.endswith('.xhtml'):
            for h in re.findall(r'href="([^"#]*)(?:#([^"]*))?"', z.read(f).decode()):
                if h[0].startswith(('http', '../')): continue
                t = h[0] or f.split('/')[-1]
                assert 'OEBPS/text/' + t in n, (L, f, h)
                assert not h[1] or (t, h[1]) in ids, (L, f, h)
    allt = ''.join(z.read(f).decode() for f in n if f.endswith('.xhtml'))
    mins = [int(m) for m in re.findall(r'(?:of|de|/) 8 · (\d+) (?:min|dk)', ''.join(z.read('OEBPS/text/b%d.xhtml' % i).decode() for i in range(1, 9)))]
    assert mins == [15, 15, 60, 36, 45, 24, 30, 15] and sum(mins) == 240, (L, mins)
    assert 'The the' not in allt and 'undefined' not in allt and '>None<' not in allt
    # every tour number 1..N appears in the book, stop headings carry their number, no stand-alone "No. N" / area label lines
    tnmax = max(json.load(open('kay/tn.json'))['tn'].values()); seen = set()
    for a, b in re.findall(r'(?:No\. |N\.º |no\. |n\.º |<b>)(\d+)(?:–(\d+))?', allt): seen.update(range(int(a), int(b or a) + 1))
    assert not [i for i in range(1, tnmax + 1) if i not in seen], (L, [i for i in range(1, tnmax + 1) if i not in seen])
    assert 'class="meta"' not in allt and len(re.findall(r'<h2 class="stopt">[^<]*<span class="pn">', allt)) == allt.count('<h2 class="stopt">') > 0, L
    for i in range(1, 9):
        box = re.search(r'<div class="kutu">(.*?)</div>', z.read('OEBPS/text/b%d.xhtml' % i).decode()).group(1)
        first = [int(x) for x in re.findall(r'<b>(\d+)', box)]; assert first == sorted(first), (L, i, first)
    assert 'dc:language>%s<' % L in z.read('OEBPS/content.opf').decode()
    q = 'worker/public/ebook/topkapi-four-hours-%s.pdf' % L
    pdf = open(q, 'rb').read(); assert pdf[:5] == b'%PDF-', L
    objs = pdf + b''.join(zlib.decompress(m) for m in re.findall(rb'/Type\s*/ObjStm.*?stream\r?\n(.*?)\r?\nendstream', pdf, re.S))  # WeasyPrint packs pages in object streams
    assert len(re.findall(rb'/Type\s*/Page[^s]', objs)) > 100, L
    assert man['tur'][L] == {'epub': os.path.getsize(p), 'pdf': os.path.getsize(q)}, L
    print('tour', L, 'ok', mins)
three = open('node_modules/three/build/three.min.js').read()
page_html = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>' + open('model.html').read() + '</body></html>'
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
    for w, h in ((1280, 800), (400, 800)):
        pg = b.new_page(viewport={'width': w, 'height': h}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
        pg.route('http://x/', lambda r: r.fulfill(body=page_html, content_type='text/html'))
        pg.goto('http://x/'); pg.wait_for_timeout(2500); pg.evaluate('hosKapat()')
        if w < 900: pg.click('#bMenu')
        for lang, name in (('en', 'English'), ('tr', 'Türkçe'), ('es', 'Español')):
            pg.click('#dilT button[aria-label="%s"]' % name); pg.wait_for_timeout(200)
            pg.is_visible('#bEbook') or pg.click('#bMenu' if pg.is_visible('#bMenu') else '#bDaha')  # the phone menu closes after each choice
            pg.click('#bEbook')
            hrefs = pg.evaluate("[...document.querySelectorAll('#ebPop a')].map(a=>a.getAttribute('href'))")
            assert hrefs == ['/ebook/topkapi-four-hours-%s.epub' % lang, '/ebook/topkapi-four-hours-%s.pdf' % lang, '/ebook/topkapi-guide-%s.pdf' % lang], hrefs
            assert pg.evaluate("document.documentElement.scrollWidth") <= w
            pg.keyboard.press('Escape'); assert pg.evaluate("document.getElementById('ebPop').hidden")
        assert not errs, errs
        print('page', w, 'ok')
    b.close()
print('ebook OK')
