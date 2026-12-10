"""PDFs of the Four-Hour Tour (EN/TR/ES) made from the finished EPUBs: python3 kay/tur4_pdf.py [en|tr|es ...]
Uses Playwright + Chromium when it can launch; otherwise WeasyPrint (pip install weasyprint), with the EPUB's own Crimson Text fonts embedded."""
import os, re, sys, zipfile, base64, html
HERE = os.path.dirname(os.path.abspath(__file__)); OUTD = os.path.join(os.path.dirname(HERE), 'worker', 'public', 'ebook')
def page_html(L, embed_fonts=False):
    z = zipfile.ZipFile(os.path.join(OUTD, 'topkapi-four-hours-%s.epub' % L))
    opf = z.read('OEBPS/content.opf').decode()
    man = dict(re.findall(r'<item id="([^"]+)" href="([^"]+)"', opf))
    order = [man[i] for i in re.findall(r'<itemref idref="([^"]+)"', opf) if i in man and man[i].endswith('.xhtml')]
    names = {os.path.basename(h): 'f_' + re.sub(r'\W', '', os.path.splitext(os.path.basename(h))[0]) for h in order}
    css = z.read('OEBPS/css/kitap.css').decode()
    if embed_fonts:
        css = re.sub(r'url\(\.\./fonts/([^)]+)\)', lambda mm: 'url(data:font/ttf;base64,%s)' % base64.b64encode(z.read('OEBPS/fonts/' + mm.group(1))).decode(), css)
    else:
        css = re.sub(r'@font-face\s*\{[^}]*\}', '', css)
    title = html.escape(re.search(r'<dc:title[^>]*>([^<]*)', opf).group(1))
    body = ''
    for h in order:
        t = z.read('OEBPS/' + h).decode()
        if os.path.basename(h) == 'icindekiler.xhtml' or 'epub:type="toc"' in t and 'nav' in h: continue
        m = re.search(r'<body[^>]*>(.*)</body>', t, re.S)
        if not m: continue
        b = m.group(1)
        def img(mm):
            p = os.path.normpath(os.path.join('OEBPS', os.path.dirname(h), mm.group(1))).replace('\\', '/')
            ext = p.rsplit('.', 1)[-1].replace('jpg', 'jpeg')
            return 'src="data:image/%s;base64,%s"' % (ext, base64.b64encode(z.read(p)).decode())
        b = re.sub(r'src="([^"#]+\.(?:png|jpg|jpeg))"', img, b)
        b = re.sub(r'href="([^"#]*)\.xhtml#([^"]+)"', lambda mm: 'href="#%s"' % mm.group(2), b)
        b = re.sub(r'href="([^"#]*?)([^"#/]+)\.xhtml"', lambda mm: 'href="#f_%s"' % re.sub(r'\W', '', mm.group(2)), b)
        if embed_fonts:  # WeasyPrint trips over a floated ::first-letter, so the drop cap becomes a real floated span
            b = re.sub(r'(<section class="govde">\s*(?:<h2>.*?</h2>\s*)?<p>)([‘“"\'(]*\w)', r'\1<span class="dc">\2</span>', b)
        cls = 'cov' if 'kapak' in h else ''
        body += '<section id="%s" class="fl %s">%s</section>' % (names[os.path.basename(h)], cls, b)
    foot = ('@page{@bottom-center{content:counter(page) " / " counter(pages);font:8px sans-serif;color:#666}}'
            'section.govde>p:first-of-type:not(.nocap)::first-letter{float:none;font-size:inherit;margin:0;line-height:inherit;color:inherit;font-weight:inherit}'
            '.dc{float:left;font-size:2.6em;line-height:0.9;margin:0.06em 0.08em 0 0;color:#2b4268;font-weight:600}') if embed_fonts else ''
    extra = foot + '@page{size:A5;margin:16mm 14mm 18mm}body{font-family:"Crimson","Crimson Text",Georgia,serif;font-size:11pt}.fl{break-before:page}.fl:first-child{break-before:auto}.cov{break-after:page}.cov img{width:100%;height:auto}img{max-width:100%;height:auto}h1,h2,h3{break-after:avoid}p{orphans:3;widows:3}'
    return '<!doctype html><html lang="%s"><head><meta charset="utf-8"><title>%s</title><style>%s\n%s</style></head><body>%s</body></html>' % (L, title, css, extra, body)
def pdf_weasy(langs):
    from weasyprint import HTML
    for L in langs:
        out = os.path.join(OUTD, 'topkapi-four-hours-%s.pdf' % L)
        HTML(string=page_html(L, embed_fonts=True)).write_pdf(out)
        print(out, os.path.getsize(out))
def pdf(langs):
    try:
        from playwright.sync_api import sync_playwright
        p = sync_playwright().start(); b = p.chromium.launch()
    except Exception as e:
        print('Chromium unavailable (%s), using WeasyPrint' % str(e).splitlines()[0][:80]); return pdf_weasy(langs)
    if True:
        for L in langs:
            pg = b.new_page(); pg.set_content(page_html(L), wait_until='load')
            out = os.path.join(OUTD, 'topkapi-four-hours-%s.pdf' % L)
            pg.pdf(path=out, prefer_css_page_size=True, print_background=True, display_header_footer=True, header_template='<span></span>',
                   footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#666"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
                   margin=dict(top='16mm', bottom='18mm', left='14mm', right='14mm'))
            pg.close(); print(out, os.path.getsize(out))
        b.close(); p.stop()
if __name__ == '__main__': pdf(sys.argv[1:] or ['en', 'tr', 'es'])
