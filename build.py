import re
src=open('topkapi.html').read()
a=src.index('const M=['); b=src.index('\n];',a) if '\n];' in src[a:a+30000] else None
e=src.index('null,2]];',a)+len('null,2]];')
M=src[a:e]
helpers=re.search(r'const U=p=>.*?;\n',src).group(0)
bib=re.findall(r'<(?:p|li)[^>]*>((?:(?!</(?:p|li)>).)*?(?:Üniversitesi|University|Yayınları|Timaş|Press)(?:(?!</(?:p|li)>).)*?)</(?:p|li)>',src,re.S)
print(len(bib))
t=open('model.tpl.html').read()
import re as _r
lt=open('kay/liste.tpl.html').read();bib=_r.findall(r'<p>((?:(?!</p>).)*?(?:Üniversitesi|Yayınları)(?:(?!</p>).)*?)</p>',lt)
t=t.replace('/*HELPERS*/',helpers).replace('/*M*/',M).replace('<!--BIB-->',''.join('<p>%s</p>'%x for x in bib))
t=t.replace('/*V*/',open('veri.json').read())
open('model.html','w').write(t)

# ---- public mirror (PIN-gated Worker) and admin build -------------------------------------------------
import os,json as _j
SKEL='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><style>html,body{margin:0}</style></head><body>%s</body></html>'
os.makedirs('worker/public',exist_ok=True)
open('worker/public/model.html','w').write(SKEL%t)
open('worker/public/dizin.html','w').write(SKEL%open('dizin.html').read())
if os.path.exists('.admin_secret'):
    sec=open('.admin_secret').read().strip()
    url=open('.admin_url').read().strip() if os.path.exists('.admin_url') else ''
    pj=open('worker/src/pin.js').read().replace('export ','')
    adm=("<script>(()=>{"+pj+"const S="+_j.dumps(sec)+",U="+_j.dumps(url)+";"
     "const css='position:fixed;inset:0;z-index:99;display:grid;place-items:center;background:rgba(0,0,0,.55)';"
     "document.getElementById('bPin').onclick=async()=>{const p=periodNow(),pin=await pinFor(S,p),e=new Date(periodEnd(p)*1000),n=new Date(periodEnd(p+1)*1000);"
     "const d=document.createElement('div');d.style.cssText=css;d.innerHTML='<div style=\"background:#fff;color:#222;border-radius:14px;padding:20px;width:min(320px,calc(100vw - 32px));text-align:center;font:15px system-ui\"><div style=\"opacity:.7\">Public mirror PIN</div><div style=\"font:700 44px/1.3 monospace;letter-spacing:.3em\">'+pin+'</div><div style=\"opacity:.7;margin:6px 0\">'+e.toLocaleString('tr-TR',{dateStyle:'medium',timeStyle:'short'})+' tarihine kadar<br>Sonraki PIN: '+await pinFor(S,p+1)+' ('+n.toLocaleDateString('tr-TR')+' sonuna kadar)</div>'+(U?'<div style=\"word-break:break-all;margin:8px 0\">'+U+'</div>':'')+'<button style=\"padding:10px 22px;border-radius:10px;border:0;background:#9c4a2f;color:#fff\">Kapat</button></div>';"
     "d.onclick=ev=>{if(ev.target===d||ev.target.tagName==='BUTTON')d.remove()};document.body.appendChild(d)}})()</script>")
    a=t.replace('<button id="bSol"','<button id="bPin">PIN</button><button id="bSol"',1)
    assert 'id="bPin"' in a
    open('model.admin.html','w').write(a+adm)
    print('admin build written')
