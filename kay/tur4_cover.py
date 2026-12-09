"""Localised covers for the Four-Hour Tour e-book: python3 kay/tur4_cover.py  (writes kay/tur4/cover_tr.jpg, cover_es.jpg from cover.jpg)"""
import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, 'tur4')
F = '/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-%s.ttf'
T = {'tr': ('Dört Saatlik Tur', ['Avlular ve Harem boyunca yedi blok,', 'dakika dakika'], 'Sultanların Sarayı  ·  İstanbul'),
     'es': ('El recorrido de cuatro horas', ['Siete bloques por los patios', 'y el Harén, minuto a minuto'], 'Palacio de los Sultanes  ·  Estambul')}
def wipe(im, box):
    x0, y0, x1, y1 = box; px = im.load()
    for y in range(y0, y1):
        l = px[x0 - 6, y]; r = px[x1 + 6, y]
        for x in range(x0, x1):
            t = (x - x0) / max(1, x1 - x0)
            px[x, y] = tuple(int(l[i] * (1 - t) + r[i] * t) for i in range(3))
def fit(d, text, font_file, size, maxw):
    while True:
        f = ImageFont.truetype(font_file, size)
        if d.textlength(text, font=f) <= maxw: return f
        size -= 4
def put(d, text, y, f, fill, sp=0):
    w = d.textlength(text, font=f) + sp * (len(text) - 1); x = (1600 - w) / 2
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp
for L, (title, sub, foot) in T.items():
    im = Image.open(os.path.join(D, 'cover.jpg')).convert('RGB')
    wipe(im, (110, 720, 1490, 900)); wipe(im, (110, 900, 1490, 1060)); wipe(im, (150, 2300, 1450, 2420))
    d = ImageDraw.Draw(im); cream = (243, 234, 214)
    f = fit(d, title, F % 'Italic', 104, 1250); put(d, title, 740, f, cream)
    f = ImageFont.truetype(F % 'Italic', 46)
    for i, s in enumerate(sub): put(d, s, 925 + i * 72, f, cream)
    f = fit(d, foot, F % 'Regular', 52, 1250); put(d, foot, 2330, f, cream, 4)
    im.save(os.path.join(D, 'cover_%s.jpg' % L), quality=90)
