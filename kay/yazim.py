# Last pass over the English strings: "c." is written out, and Hürrem carries the name the narration uses.
import re
CUMLE=r'(?=\s*$|\s+(?:The|It|Its|In|A|An|Under|Later|Today|At|From|After|Before|This|These|He|She|They|Most|Some|Beside|Inside|There)\b)'
def yaz(s):
    s=re.sub(r'(\d(?:st|nd|rd|th)) c\.'+CUMLE,r'\1 century.',s)
    s=re.sub(r'(\d(?:st|nd|rd|th)) c\.',r'\1 century',s)
    return re.sub(r'H[üu]rrem( Sultan)?(?!\s*(?:Sultan|\())',lambda m:m[0]+' (Roxelana)',s,count=1)
def hepsi(o):
    if isinstance(o,str): return yaz(o)
    if isinstance(o,dict): return {k:(v if k=='a' else hepsi(v)) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [hepsi(x) for x in o]
    return o
