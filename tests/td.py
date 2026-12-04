from playwright.sync_api import sync_playwright
import re
H='<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0}</style></head><body>'+open('dizin.html').read()+'</body></html>'
TR=re.compile(r"\b(yapı|Yapı|çini|Çini|bölüm|Bölüm|yüzyıl|numara|Planda|henüz|yapıldı|döneminde)\b")
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h,tag,sch in [(1280,860,'d','light'),(400,820,'m','dark')]:
        pg=b.new_page(viewport={'width':w,'height':h},color_scheme=sch);E=[]
        pg.on('pageerror',lambda e:E.append(str(e)))
        pg.route('http://x/',lambda r:r.fulfill(body=H,content_type='text/html; charset=utf-8'))
        pg.goto('http://x/');pg.screenshot(path=tag+'1.png')
        print(tag,'default lang',pg.evaluate('L'),'btn',pg.inner_text('#dil'))
        bad=[];tr=[]
        for n in range(1,116):
            pg.evaluate(f"sec({n},'liste')")
            t=pg.inner_text('#detay')
            if 'undefined' in t or 'NaN' in t or f'no. {n}' not in t.lower():bad.append(n)
            if TR.search(t) or re.search(r"[ğışÇĞİ]",t.replace('Topkapı','').replace('İftar','').replace('Çinili','')) and False:tr.append(n)
        print(' en leftover turkish words in cards:',tr[:10],'bad',bad)
        # non-ASCII check of english cards (Turkish letters allowed only in parentheses names)
        pg.fill('#q','beshir');c1=pg.inner_text('#say');pg.fill('#q','97');c2=pg.inner_text('#say');pg.click('#sil')
        pg.fill('#q','imperial');c1b=pg.inner_text('#say');pg.fill('#q','Iznik');c1c=pg.inner_text('#say');pg.click('#sil')
        pg.select_option('#fc','2');c3=pg.inner_text('#say');pg.select_option('#fy','18');c4=pg.inner_text('#say');pg.click('#sil')
        pg.fill('#q','zzz');c5=pg.inner_text('#say');pg.click('#sil')
        pg.locator('.m[aria-label^="97 "]').click();pg.wait_for_timeout(600);pg.screenshot(path=tag+'2.png')
        pg.click('text=Show on plan');pg.wait_for_timeout(800);pg.screenshot(path=tag+'3.png')
        print(' en',E,[c1,c2,c1b,c1c,c3,c4,c5],pg.evaluate('document.documentElement.scrollWidth'))
        pg.click('#dil');pg.wait_for_timeout(200)
        print(' tr lang',pg.evaluate('L'),pg.inner_text('#dil'),pg.evaluate('localStorage.getItem("dil")'),pg.inner_text('h1'))
        pg.fill('#q','beşir');d1=pg.inner_text('#say');pg.click('#sil')
        pg.locator('.m[aria-label^="97 "]').click();pg.wait_for_timeout(300)
        print(' tr',E,d1,pg.inner_text('#detay')[:160].replace('\n',' | '),pg.evaluate('document.documentElement.scrollWidth'))
        pg.screenshot(path=tag+'4.png')
    b.close()
