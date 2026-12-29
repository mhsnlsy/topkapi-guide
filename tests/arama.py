# Search: every result that has a place (📍) moves the camera there, on phone and computer; everyday words find the everyday places.
import os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = open(root + '/node_modules/three/build/three.min.js').read()
ILK = {'en': {'toilet': 'Toilets', 'wc': 'Toilets', 'ticket': 'Ticket', 'harem entrance': 'Harem entrance', 'gift shop': 'Gift shop', 'cafe': 'Café', 'porcelain': 'Porcelain', 'hagia irene': 'Hagia Irene', 'harem exit': 'Harem exit', 'tower of justice': 'Tower of Justice'},
       'tr': {'tuvalet': 'Tuvalet', 'toilet': 'Tuvalet', 'bilet': 'Bilet', 'aya irini': 'Aya İrini', 'kafe': 'Kafe'}, 'es': {'aseos': 'Aseos', 'taquilla': 'Taquilla'}}
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for w, h in ((390, 844), (1366, 768)):
        g = b.new_page(viewport={'width': w, 'height': h}); errs = []
        g.on('pageerror', lambda e: errs.append(str(e)))
        g.route('**/three.min.js', lambda r: r.fulfill(body=three, content_type='application/javascript'))
        g.goto('file://' + root + '/worker/public/model.html'); g.wait_for_timeout(2500); g.evaluate("hosKapat();window.tpRM=1;0")
        for lang, qs in ILK.items():
            for _ in range(3):
                if g.evaluate('L') == lang: break
                g.evaluate("document.querySelector('#bDil').click()"); g.wait_for_timeout(250)
            for q, want in qs.items():
                g.fill('#ara', q); g.wait_for_timeout(60); t = g.evaluate("document.querySelector('#sonuc button').innerText")
                assert want.lower() in t.split('\n')[0].lower() and '📍' in t, (lang, q, t)
        # choose the toilet for real: camera close, marked label visible
        g.evaluate("(()=>{while(L!=='en')document.querySelector('#bDil').click()})()"); g.evaluate("H1=null;uz=4700;0")
        g.fill('#ara', 'toilet'); g.press('#ara', 'Enter'); g.wait_for_timeout(1500)
        r = g.evaluate("({uz,x:hed.x+690,y:hed.z+1200,p:[...document.querySelectorAll('.pin.hedef')].filter(e=>e.style.display!=='none').map(e=>e.textContent)})")
        assert r['uz'] < 500 and abs(r['x'] - 1170) < 5 and abs(r['y'] - 1900) < 5 and r['p'] and 'Toilets' in r['p'][0], r
        # every located result: the camera target ends inside the palace area and near what was chosen
        bad = g.evaluate("""(()=>{const bad=[];let n=0;ANIMDUR=1;for(const o of araOgeler()){if(!o.yer)continue;n++;H1=null;uz=4700;hed.set(9e3,0,9e3);try{o.go($('ara'))}catch(e){bad.push([o.t,String(e)]);continue}
          if(!H1){bad.push([o.t,'camera did not move']);continue}const x=H1.v.x+690,y=H1.v.z+1200;if(!(x>-1300&&x<1500&&y>-700&&y<3400))bad.push([o.t,x,y]);if(o.k==='Building'&&H1.u>1500||o.k==='Place'&&H1.u>1100)bad.push([o.t,'too far',H1.u])}
          kartKapat();window.NN=[n,araOgeler().length];return bad})()""")
        assert not bad, bad[:10]
        assert g.evaluate("!hedefYer&&!vurgu.size&&!mad")
        assert not errs, errs
        print('arama ok', w, g.evaluate('NN')); g.close()
    b.close()
