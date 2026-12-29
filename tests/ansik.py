from playwright.sync_api import sync_playwright
import os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three=open(root+'/node_modules/three/build/three.min.js').read()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for name,card,q,lang in (('model','#panel','#ara','#bDil'),('dizin','#detay','#q','#dil')):
        for w in (400,1200):
            g=b.new_page(viewport={'width':w,'height':800});errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
            g.route('**/three.min.js',lambda r:r.fulfill(body=three,content_type='application/javascript'))
            g.goto('file://'+root+f'/worker/public/{name}.html');g.wait_for_timeout(2500)
            if name=='model': g.click('#bMenu' if w==400 else '#bDaha')
            g.click('#ansAc');assert g.is_visible('#ans')
            assert g.locator('#ans .cip button').count()>=200
            g.screenshot(path=f'/tmp/a_{name}_{w}_list.png')
            g.fill('#ans input','murad');assert 0<g.locator('#ans .cip button').count()<60
            g.click('#ans [data-m="murad4"]');assert 'Murad IV' in g.inner_text('#ans h3 >> nth=0')
            g.screenshot(path=f'/tmp/a_{name}_{w}_art.png')
            g.click('#ans svg [data-h="b52"]');assert 'Baghdad' in g.inner_text('#ans h3')
            g.screenshot(path=f'/tmp/a_{name}_{w}_map.png')
            g.click('#ans [data-b="geri"]');assert 'Murad IV' in g.inner_text('#ans h3 >> nth=0')
            # every node renders, article and map
            bad=g.evaluate("()=>Object.keys(tpAns.N).filter(i=>{for(const v of['madde','harita']){tpAns.ac(v,i);const e=document.querySelector('#ans .ic');if(e.scrollWidth>e.clientWidth+1||!e.querySelector('svg'))return true}return false})")
            assert not bad,bad
            # go from an entry to the building on the plan / model
            g.evaluate("tpAns.ac('madde','b52')");g.click('#ans [data-git]');g.wait_for_timeout(700)
            assert not g.is_visible('#ans') and 'Baghdad' in g.inner_text(card)
            assert g.locator(card+' .ans-bag').count()==1
            g.locator(card+' .ans-bag').evaluate('e=>e.click()');assert 'Baghdad' in g.inner_text('#ans h3 >> nth=0')
            g.keyboard.press('Escape');g.evaluate('tpAns.kapat()')
            # search box finds encyclopedia entries
            g.fill(q,'devshirme');g.wait_for_timeout(300)
            g.locator('#sonuc button',has_text='Devshirme').first.click();g.wait_for_timeout(200);(g.is_visible('#ans') or g.evaluate("document.getElementById('madAc').click()"));assert g.is_visible('#ans');g.evaluate('tpAns.kapat()')
            g.locator(lang).evaluate('e=>e.click()');g.wait_for_timeout(300)
            g.evaluate("tpAns.ac('madde','divan')");assert 'Bağlantılar' in g.inner_text('#ans')
            if w==400: g.screenshot(path=f'/tmp/a_{name}_{w}_tr.png')
            if name=='dizin' and w==400:
                # longer articles: every article and name card has extra paragraphs in all three languages
                r=g.evaluate("()=>{const o=[];for(const[i,n]of Object.entries(tpAns.N)){if(/^b\\d/.test(i))continue;const c=['en','tr','es'].map(L=>n.x[L].length);if(c[0]<2||c[0]!==c[1]||c[1]!==c[2])o.push(i+':'+c)}return o}")
                assert not r,r
            assert not errs,errs
            assert g.evaluate('document.documentElement.scrollWidth')<=w
            print(name,w,'encyclopedia OK');g.close()
