# Plan images for the Four-Hour Tour e-book, drawn from the guide's plan data (veri.json):
# one picture per block (whole-palace locator "you are here" on the left, the block's sights numbered on the right)
# and one overview with the eight blocks. Needs Pillow.
import io, json, os, re
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(os.path.dirname(HERE), 'veri.json'), encoding='utf-8'))
G = V['G']
DD = {int(d['n']): d for d in V['D']}
EK = {x['id']: x for x in V['EKY']}
# First Courtyard buildings (drawn as rectangles in the 3D model; the gate stands on the road axis)
KR = {'k29': (651, 3248, 781, 3318), 'k30': (358, 2903, 538, 3047), 'k31': (100, 2520, 300, 2700),
      'k32': (40, 2250, 190, 2400), 'k33': (790, 2385, 880, 2545), 'k34': (1270, 2500, 1310, 2540)}
COURT = {'First Courtyard': (80, 2400, 1340, 3340), 'Second Courtyard': tuple(G['av'][0] + G['av'][2]) if False else (430, 1320, 1140, 2165),
         'Third Courtyard': (600, 556, 1335, 1180), 'Fourth Courtyard': (440, 60, 1335, 555)}
PALETTE = ['#8b2a22', '#a6762c', '#2b4268', '#4a7a52', '#7b4a8c', '#c0612b', '#3a7f8c', '#8a7d2a']
W_, H_ = 1400, 3380  # plan extent


def font(Z, name, size): return ImageFont.truetype(io.BytesIO(Z.read('OEBPS/fonts/CrimsonText-%s.ttf' % name)), size)


def polys(tok):
    """polygons (list of point lists) of a token: plan number, 'k29' or 'x:<EKY id>'"""
    if tok.startswith('k'):
        a, b, c, d = KR[tok]; return [[(a, b), (c, b), (c, d), (a, d)]]
    if tok.startswith('x:'): return [[tuple(p) for p in r] for r in EK[tok[2:]]['r']]
    return [[tuple(p) for p in r] for r in DD[int(tok)]['r']]


def centre(toks):
    pts = [p for t in toks for q in polys(t) for p in q]
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def draw_base(d, T, hl, lab=True, Z=None, fs=1.0):
    """T: world -> pixel; hl: {token: colour} highlighted buildings"""
    P = lambda pl: [T(*p) for p in pl]
    for name, (a, b, c, e) in COURT.items():
        d.rectangle([T(a, b), T(c, e)], fill='#ece4d0')
    for pl in G['g']: d.polygon(P(pl), fill='#d3dfc4')
    for pl in G['t']: d.polygon(P(pl), fill='#e4dcc6')
    for pl in G['s']: d.polygon(P(pl), fill='#bcd5e0')
    for c in G['c']:
        x, y = T(c[0], c[1]); r = c[2] * T.k
        d.ellipse([x - r, y - r, x + r, y + r], fill='#c3d2b0')
    for pl in G['x']: d.polygon(P(pl), fill='#d9bfae', outline='#b49a88')
    for n, e in DD.items():
        for r in e['r']: d.polygon(P(r), fill='#d9bfae', outline='#b49a88')
    for x in V['EKY']:
        for r in x['r']: d.polygon(P(r), fill='#d9bfae', outline='#b49a88')
    for k, (a, b, c, e) in KR.items(): d.polygon(P([(a, b), (c, b), (c, e), (a, e)]), fill='#d9bfae', outline='#b49a88')
    for s in G['w']: d.line(P(s), fill='#8a7a68', width=max(1, int(2 * T.k * 2)))
    d.line(P(G['z'] + [G['z'][0]]), fill='#8a7a68', width=max(1, int(3 * T.k * 2)))
    for t, col in hl.items():
        for pl in polys(t): d.polygon(P(pl), fill=col, outline='#ffffff')


class Tr:
    def __init__(s, x0, y0, k): s.x0, s.y0, s.k = x0, y0, k
    def __call__(s, x, y): return ((x - s.x0) * s.k, (y - s.y0) * s.k)


def marker(d, xy, n, col, f, r):
    x, y = xy; t = str(n); w = d.textlength(t, font=f); hw = max(r, w / 2 + r * 0.45)
    d.rounded_rectangle([x - hw - 3, y - r - 3, x + hw + 3, y + r + 3], radius=r + 3, fill='#ffffff')
    d.rounded_rectangle([x - hw, y - r, x + hw, y + r], radius=r, fill=col)
    d.text((x - w / 2, y - f.size * 0.62), t, font=f, fill='#ffffff')


def label(d, xy, text, f, col='#6d5f50'):
    w = d.textlength(text, font=f); d.text((xy[0] - w / 2, xy[1]), text, font=f, fill=col)


def block_map(Z, title, items, color, S=2, link=None, here='YOU ARE HERE'):
    """items: [(n, [tokens])] -> PIL image: locator (left) + numbered detail (right)"""
    HH, WL, WD = 900 * S, 390 * S, 700 * S
    img = Image.new('RGB', (WL + WD + 30 * S, HH), '#f6f0e1'); d = ImageDraw.Draw(img)
    toks = [t for _, ts in items for t in ts]
    # locator
    k = (HH - 20 * S) / H_
    TL = Tr(-(WL / k - W_) / 2, -10 * S / k, k)
    loc = Image.new('RGB', (WL, HH), '#f6f0e1'); dl = ImageDraw.Draw(loc)
    draw_base(dl, TL, {t: color for t in toks})
    pts = [p for t in toks for q in polys(t) for p in q]
    x0, x1, y0, y1 = min(p[0] for p in pts) - 70, max(p[0] for p in pts) + 70, min(p[1] for p in pts) - 70, max(p[1] for p in pts) + 70
    ov = Image.new('RGBA', loc.size, (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    a, b, c, e = TL(x0, y0) + TL(x1, y1)
    do.rectangle([a, b, c, e], fill=(160, 40, 30, 55), outline=(150, 30, 25, 255), width=4 * S)
    loc = Image.alpha_composite(loc.convert('RGBA'), ov).convert('RGB'); dl = ImageDraw.Draw(loc)
    fb = font(Z, 'SemiBold', 22 * S)
    hw = max(85 * S, dl.textlength(here, font=fb) / 2 + 16 * S)
    cx, cy = min(max((a + c) / 2, hw), WL - hw), e + 8 * S
    cy = cy if cy < HH - 70 * S else b - 64 * S
    dl.rounded_rectangle([cx - hw, cy, cx + hw, cy + 38 * S], radius=8 * S, fill='#8b2a22')
    label(dl, (cx, cy + 5 * S), here, fb, '#ffffff')
    img.paste(loc, (0, 0))
    d.line([(WL + 6 * S, 10 * S), (WL + 6 * S, HH - 10 * S)], fill='#d8c9a8', width=2 * S)
    # detail
    mw, mh = x1 - x0, y1 - y0
    kd = min((WD - 20 * S) / mw, (HH - 20 * S) / mh)
    ox = x0 - ((WD - 20 * S) / kd - mw) / 2; oy = y0 - ((HH - 20 * S) / kd - mh) / 2
    TD = Tr(ox - 10 * S / kd, oy - 10 * S / kd, kd)
    det = Image.new('RGB', (WD, HH), '#f6f0e1'); dd = ImageDraw.Draw(det)
    draw_base(dd, TD, {t: color for t in toks})
    fm = font(Z, 'Bold', 30 * S)
    for n, ts in items:
        cx_, cy_ = centre(ts); marker(dd, TD(cx_, cy_), n, color, fm, 22 * S)
    if link:
        (p, q, text) = link; A, B = TD(*centre([p])), TD(*centre([q]))
        steps = 24
        for i in range(0, steps, 2):
            u0, u1 = i / steps, (i + 1) / steps
            dd.line([(A[0] + (B[0] - A[0]) * u0, A[1] + (B[1] - A[1]) * u0), (A[0] + (B[0] - A[0]) * u1, A[1] + (B[1] - A[1]) * u1)], fill='#222222', width=3 * S)
        fl = font(Z, 'SemiBold', 24 * S); mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
        tw = dd.textlength(text, font=fl); dd.rounded_rectangle([mx - tw / 2 - 8 * S, my - 18 * S, mx + tw / 2 + 8 * S, my + 20 * S], radius=6 * S, fill='#ffffff', outline='#222222')
        dd.text((mx - tw / 2, my - 15 * S), text, font=fl, fill='#222222')
    img.paste(det, (WL + 12 * S, 0))
    return img.resize((img.width // 2 * 1, img.height // 2 * 1), Image.LANCZOS) if S == 2 else img


def overview(Z, blocks, S=2):
    """blocks: [(no, [tokens])]"""
    HH, WW = 1500 * S, 640 * S
    k = (HH - 20 * S) / H_
    T = Tr(-(WW / k - W_) / 2, -10 * S / k, k)
    img = Image.new('RGB', (WW, HH), '#f6f0e1'); d = ImageDraw.Draw(img)
    hl = {}
    for no, ts in blocks:
        for t in ts: hl.setdefault(t, PALETTE[no - 1])
    draw_base(d, T, hl)
    fm = font(Z, 'Bold', 34 * S)
    for no, ts in blocks:
        marker(d, T(*centre(ts)), no, PALETTE[no - 1], fm, 24 * S)
    return img.resize((WW // 2, HH // 2), Image.LANCZOS)
