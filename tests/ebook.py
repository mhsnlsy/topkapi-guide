# E-books: EPUB structure for all languages, PDFs present, and the 3D page's E-book button/popover.
import json, os, re, sys, zipfile, xml.dom.minidom as M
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
            pg.click('#bEbook')
            hrefs = pg.evaluate("[...document.querySelectorAll('#ebPop a')].map(a=>a.getAttribute('href'))")
            assert hrefs == ['/ebook/topkapi-guide-%s.epub' % lang, '/ebook/topkapi-guide-%s.pdf' % lang, '/ebook/topkapi-four-centuries-hours-en.epub'], hrefs
            assert pg.evaluate("document.documentElement.scrollWidth") <= w
            pg.keyboard.press('Escape'); assert pg.evaluate("document.getElementById('ebPop').hidden")
        assert not errs, errs
        print('page', w, 'ok')
    b.close()
print('ebook OK')
