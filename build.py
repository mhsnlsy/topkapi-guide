import re
src=open('topkapi.html').read()
a=src.index('const M=['); b=src.index('\n];',a) if '\n];' in src[a:a+30000] else None
e=src.index('null,2]];',a)+len('null,2]];')
M=src[a:e]
helpers=re.search(r'const U=p=>.*?;\n',src).group(0)
bib=re.findall(r'<(?:p|li)[^>]*>((?:(?!</(?:p|li)>).)*?(?:Üniversitesi|University|Yayınları|Timaş|Press|Wikimedia)(?:(?!</(?:p|li)>).)*?)</(?:p|li)>',src,re.S)
print(len(bib))
t=open('model.tpl.html').read()
__import__('sys').path.insert(0,'kay')
import kitap  # e-books (EPUB always; PDFs are made on demand, see AGENTS.md)
_eb=kitap.epub_all()
import re as _r
lt=open('kay/liste.tpl.html').read();bib=_r.findall(r'<p>((?:(?!</p>).)*?(?:Üniversitesi|Yayınları|Wikimedia|Ansiklopedisi|Aydın Gastronomy)(?:(?!</p>).)*?)</p>',lt)
t=t.replace('/*KONUM*/',open('kay/konum.js').read().replace('/*GPS*/',open('kay/gps.json').read().strip()))
t=t.replace('/*ROTA*/',open('kay/rota.js').read().replace('/*ROTJSON*/',open('kay/rota.json').read().strip()))
t=t.replace('/*ARA*/',open('kay/ara.js').read()).replace('/*HELPERS*/',helpers).replace('/*M*/',M).replace('<!--BIB-->',''.join('<p>%s</p>'%x for x in bib))
t=t.replace('/*V*/',open('veri.json').read()).replace('/*EBOOK*/',__import__('json').dumps(_eb))
open('model.html','w').write(t)

# narration player (files live next to the pages in audio/)
import os
_man='worker/public/audio/manifest.json'
import sys;sys.path.insert(0,'kay')
from graf import kur
import json as _J
_g=_J.dumps(kur('veri.json'),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def _sira():  # natural reading order of the narrated cards
    v=_J.load(open('veri.json'));k=['I|%s|%s'%(v[i]['en']['t'],h) for i in ('GN','BC','AV','TC','FC','HG','CN') for h,_ in v[i]['en']['s']]
    return k+['B|'+n for n in v['BAN'].values()]+['B|'+d['aE'] for d in v['D']]+['E|'+e['en']['t'] for e in v['E'].values()]
from yer import yer
_man_=_J.load(open(_man)) if os.path.exists(_man) else {}
_manes=_man.replace('manifest.json','manifest-es.json')
_mes_=_J.load(open(_manes)) if os.path.exists(_manes) and _J.load(open('veri.json')).get('ES')==1 else {}
_yer={k:v for k,v in yer('veri.json').items() if k in _man_ or k in _mes_}
_ses='<script>'+open('kay/ses.js').read()+'('+(open(_man).read() if os.path.exists(_man) else '{}')+','+_J.dumps(_sira(),ensure_ascii=False).replace('</','<\\/')+','+_J.dumps(_yer,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+','+_J.dumps(_mes_,ensure_ascii=False,separators=(',',':'))+')</script>'
_ses+='<script>'+open('kay/ansik.js').read()+'('+_g+')</script>'
_ses+='<script>'+open('kay/okuma.js').read()+'</script>'
# comfort settings and offline mode (both pages); the settings card only on the 3D page
_aud=sorted(set(_man_.values())|set(_mes_.values())) if _man_ else []
_mb=round(sum(os.path.getsize('worker/public/audio/'+f) for f in _aud if os.path.exists('worker/public/audio/'+f))/1048576)
_ses+='<script>window.TPAUD='+_J.dumps({'files':_aud,'mb':_mb})+'</script>'
_ses+='<script>'+open('kay/erisim.js').read()+'</script><script>'+open('kay/cevrimdisi.js').read()+'</script>'
t+=_ses+'<script>'+open('kay/ayar.js').read()+'</script>'
open('model.html','w').write(t)
_d=open('dizin.html').read()+_ses
open('dizin.html','w').write(_d)

# ---- public mirror (PIN-gated Worker) and admin build -------------------------------------------------
import os,json as _j
SKEL='<!doctype html><html lang="en"><head><meta charset="utf-8"><link rel="manifest" href="/manifest.webmanifest"><meta name="theme-color" content="#9c4a2f"><link rel="apple-touch-icon" href="/icon-192.png"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><style>html,body{margin:0}</style></head><body>%s</body></html>'
os.makedirs('worker/public',exist_ok=True)
CDN='https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js'  # the public mirror serves the library itself so it also works offline
open('worker/public/model.html','w').write(SKEL%t.replace(CDN,'/three.min.js'))
open('worker/public/dizin.html','w').write(SKEL%open('dizin.html').read().replace(CDN,'/three.min.js'))
if os.path.exists('.admin_secret'):
    sec=open('.admin_secret').read().strip()
    url=open('.admin_url').read().strip() if os.path.exists('.admin_url') else ''
    lj=open('worker/src/link.js').read().replace('export ','')
    js=r"""
const S=%s,U0=%s;let U=U0;try{U=localStorage.getItem('tpU')||U0}catch(e){}
document.getElementById('bLink').onclick=()=>{
 const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:99;display:grid;place-items:center;background:rgba(0,0,0,.55)';
 d.innerHTML='<div style="background:#fff;color:#222;border-radius:14px;padding:18px;width:min(360px,calc(100vw - 32px));font:15px system-ui;box-sizing:border-box"><b>Ziyaretçi bağlantısı</b><div style="opacity:.7;margin:4px 0 10px">Her yeni bağlantı oluşturulduğu andan itibaren 3 gün geçerlidir.</div><label style="display:block;font-size:13px">Site adresi (Cloudflare Worker)</label><input id="lU" placeholder="https://….workers.dev" style="width:100%%;box-sizing:border-box;padding:8px;margin:2px 0 8px;border:1px solid #bbb;border-radius:8px"><label style="display:block;font-size:13px">Kişi / not (isteğe bağlı)</label><input id="lL" placeholder="ör. ahmet" style="width:100%%;box-sizing:border-box;padding:8px;margin:2px 0 10px;border:1px solid #bbb;border-radius:8px"><button id="lG" style="padding:10px 16px;border:0;border-radius:10px;background:#9c4a2f;color:#fff">Yeni bağlantı oluştur</button> <button id="lC" style="padding:10px 16px;border:1px solid #bbb;border-radius:10px;background:#fff;color:#222">Kapat</button><div id="lO" style="margin-top:12px;word-break:break-all"></div></div>';
 document.body.appendChild(d);const $=i=>d.querySelector('#'+i);$('lU').value=U;
 d.onclick=e=>{if(e.target===d)d.remove()};$('lC').onclick=()=>d.remove();
 $('lG').onclick=async()=>{let u=$('lU').value.trim().replace(/\/+$/,'');if(!/^https:\/\//.test(u)){$('lO').textContent='Önce https:// ile başlayan site adresini yazın.';return}
  U=u;try{localStorage.setItem('tpU',u)}catch(e){}
  const {token,exp}=await makeToken(S,$('lL').value),link=u+'/?k='+token,e=new Date(exp*1000).toLocaleString('tr-TR',{dateStyle:'medium',timeStyle:'short'});
  $('lO').innerHTML='<div style="background:#f3efe6;border-radius:8px;padding:8px;font:13px monospace;user-select:all"></div><div style="opacity:.7;margin:6px 0">'+e+' tarihine kadar geçerli</div><button id="lK" style="padding:8px 14px;border:0;border-radius:8px;background:#2b6a4a;color:#fff">Kopyala</button>';
  $('lO').firstChild.textContent=link;
  $('lK').onclick=async()=>{try{await navigator.clipboard.writeText(link);$('lK').textContent='Kopyalandı'}catch(e){const r=document.createRange();r.selectNodeContents($('lO').firstChild);getSelection().removeAllRanges();getSelection().addRange(r);$('lK').textContent='Metni seçtim, kopyalayın'}}}}
""" % (_j.dumps(sec),_j.dumps(url))
    js2=r"""
document.getElementById('bStat').onclick=()=>{
 const d=document.createElement('div');d.style.cssText='position:fixed;inset:0;z-index:99;display:grid;place-items:center;background:rgba(0,0,0,.55)';
 d.innerHTML='<div style="background:#fff;color:#222;border-radius:14px;padding:18px;width:min(420px,calc(100vw - 32px));max-height:86vh;overflow:auto;font:14px system-ui;box-sizing:border-box"><b>Toplu link ve istatistik</b><div style="opacity:.7;margin:4px 0 8px">Her satıra bir isim yazın; her isim için 3 gün geçerli ayrı bir link üretilir.</div><textarea id="sN" rows="4" style="width:100%;box-sizing:border-box" placeholder="ayse&#10;mehmet&#10;grup-1"></textarea><button id="sG" style="margin:6px 0;padding:8px 12px">Linkleri üret</button><button id="sK" style="margin:6px 6px;padding:8px 12px" hidden>Hepsini kopyala</button><pre id="sO" style="white-space:pre-wrap;word-break:break-all;background:#f3efe6;border-radius:8px;padding:8px;font-size:12px" hidden></pre><hr><button id="sS" style="padding:8px 12px">İstatistikleri getir</button><div id="sT" style="margin-top:8px"></div><div style="margin-top:10px"><button id="sC" style="padding:8px 12px">Kapat</button></div></div>';
 document.body.appendChild(d);const $=i=>d.querySelector('#'+i);d.onclick=e=>{if(e.target===d)d.remove()};$('sC').onclick=()=>d.remove();
 const site=()=>{const u=(U||'').replace(/\/+$/,'');return /^https:\/\//.test(u)?u:null};
 $('sG').onclick=async()=>{const u=site();if(!u){$('sO').hidden=false;$('sO').textContent='Önce "Link" ekranında site adresini bir kez yazın.';return}
  const names=[...new Set($('sN').value.split(/\n+/).map(x=>x.trim()).filter(Boolean))].slice(0,60),out=[];
  for(const n of names){const {token}=await makeToken(S,n);out.push(n+'\n'+u+'/?k='+token+'\n')}
  $('sO').hidden=false;$('sO').textContent=out.join('\n')||'İsim yazın.';$('sK').hidden=!out.length;
  $('sK').onclick=async()=>{try{await navigator.clipboard.writeText($('sO').textContent);$('sK').textContent='Kopyalandı'}catch(e){$('sK').textContent='Metni seçip kopyalayın'}}};
 $('sS').onclick=async()=>{const u=site(),T=$('sT');if(!u){T.textContent='Önce "Link" ekranında site adresini bir kez yazın.';return}
  T.textContent='Getiriliyor…';try{const r=await fetch(u+'/__stats',{headers:{'X-Tp-Admin':await adminProof(S)}});if(!r.ok)throw 0;const j=await r.json();
   if(!j.ok){T.textContent='Sayaç henüz bağlı değil (KV).';return}
   const f=t=>t?new Date(t*1000).toLocaleString('tr-TR',{dateStyle:'short',timeStyle:'short'}):'-',L=Object.entries(j.links).sort((a,b)=>(b[1].t||0)-(a[1].t||0)),C=Object.entries(j.cards).sort((a,b)=>b[1]-a[1]).slice(0,12);
   T.innerHTML='<b>Linkler</b><table id="sT1" style="width:100%;font-size:13px;border-collapse:collapse"><tr><th align=left>İsim</th><th>Açılış</th><th>Okunan kart</th><th align=left>Son</th></tr>'+L.map(([n,v])=>'<tr><td></td><td align=center>'+(v.o||0)+'</td><td align=center>'+(v.u||0)+'</td><td>'+f(v.t)+'</td></tr>').join('')+'</table><b style="display:block;margin-top:8px">En çok okunan bölümler</b><table id="sT2" style="width:100%;font-size:13px">'+C.map(([n,v])=>'<tr><td></td><td align=right>'+v+'</td></tr>').join('')+'</table>';
   [...T.querySelectorAll('#sT1 tr')].slice(1).forEach((tr,i)=>tr.firstChild.textContent=L[i][0]);[...T.querySelectorAll('#sT2 tr')].forEach((tr,i)=>tr.firstChild.textContent=C[i][0])
  }catch(e){T.textContent='İstatistik alınamadı (adres veya bağlantı).'}}};
"""
    adm="<script>(()=>{"+lj+js+js2+"})()</script>"
    a=t.replace('<button id="bSol"','<button id="bLink">Link</button><button id="bStat">İstatistik</button><button id="bSol"',1)
    assert 'id="bLink"' in a
    open('model.admin.html','w').write(a+adm)
    print('admin build written')
