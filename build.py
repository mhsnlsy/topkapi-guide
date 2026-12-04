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
