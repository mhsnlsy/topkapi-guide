#!/usr/bin/env python3
"""One-off narration generator (Google Chirp 3 HD, male voices).
  python3 tts/uret.py sample   -> same paragraph in several voices (tts/out/)
  python3 tts/uret.py sample es -> Spanish paragraph in es-ES (Spain) and es-US (Latin American) voices (tts/out/)
  python3 tts/uret.py all      -> every long card into worker/public/audio/ (only new/changed texts are generated);
                                  English always, Spanish too once veri.json says every text is translated (ES = 1)
  python3 tts/uret.py list     -> show what would be generated, no key needed
Needs env GOOGLE_TTS_API_KEY. Audio is generated once and served as static files."""
import base64, hashlib, json, os, re, sys, urllib.request

VOICES = ['en-GB-Chirp3-HD-Charon', 'en-GB-Chirp3-HD-Orus', 'en-US-Chirp3-HD-Iapetus']
SAMPLE = ("Beyond the Gate of Felicity, known as Bâbüssaâde, lay the Enderun, the inner palace. "
          "Nearby, the Harem was home to the Valide Sultan, the mother of the sultan, "
          "and to figures such as Hürrem and Kösem.")

# Spanish: Google offers es-ES (Spain) and es-US (Latin American) for Chirp 3 HD. The owner picks one accent, then the cards are translated.
VOICES_ES = [f'{loc}-Chirp3-HD-{v}' for loc in ('es-ES', 'es-US') for v in ('Iapetus', 'Charon', 'Orus')]
SAMPLE_ES = ("Más allá de la Puerta de la Felicidad, conocida como Bâbüssaâde, se encontraba el Enderun, el palacio interior. "
             "Cerca, el Harén era la residencia de la Valide Sultán, la madre del sultán, "
             "y de figuras como Roxelana y Kösem. El Palacio de Topkapı fue la sede del poder otomano durante casi cuatro siglos.")

ROM = {'IV': 'cuatro', 'V': 'cinco', 'VI': 'seis', 'VII': 'siete', 'VIII': 'ocho', 'IX': 'nueve', 'X': 'diez', 'XI': 'once', 'XII': 'doce', 'XIII': 'trece',
       'XIV': 'catorce', 'XV': 'quince', 'XVI': 'dieciséis', 'XVII': 'diecisiete', 'XVIII': 'dieciocho', 'XIX': 'diecinueve', 'XX': 'veinte', 'XXI': 'veintiuno'}
UNI = ['', 'primero', 'segundo', 'tercero', 'cuarto', 'quinto', 'sexto', 'séptimo', 'octavo', 'noveno']
TEEN = {13: 'decimotercero', 14: 'decimocuarto', 15: 'decimoquinto', 16: 'decimosexto', 17: 'decimoséptimo', 18: 'decimoctavo', 19: 'decimonoveno'}
def ordinal(n, apocope=False):
    """Masculine Spanish ordinal 1-39 ("7.º" -> séptimo); "1.er"/"3.er" before a noun -> primer/tercer."""
    if n == 10: w = 'décimo'
    elif n == 11: w = 'undécimo'
    elif n == 12: w = 'duodécimo'
    elif n < 10: w = UNI[n]
    elif n in TEEN: w = TEEN[n]
    else:
        d, u = divmod(n, 10); w = {2: 'vigésimo', 3: 'trigésimo'}[d] + (' ' + UNI[u] if u else '')
    return re.sub(r'(primer|tercer)o$', r'\1', w) if apocope else w

def spoken_es(text):
    """Spanish narration form (abbreviations, ordinals, Roman numerals and number ranges written out)."""
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?\s*\(Roxelana\)|Roxelana\s*\(H[üu]rrem(?: Sultan)?\)', 'Roxelana', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?', 'Roxelana', text)
    text = re.sub(r'\bn\.º ', 'número ', text)
    text = re.sub(r'\b(\d+)\.(º|er)(?!\w)', lambda m: ordinal(int(m.group(1)), m.group(2) == 'er') if int(m.group(1)) < 40 else m.group(0), text)
    text = re.sub(r'\bs\. ([IVX]+)\b', lambda m: 'siglo ' + ROM.get(m.group(1), m.group(1)), text)
    text = re.sub(r'\bsiglos? ([IVX]+)\b', lambda m: m.group(0).split(' ')[0] + ' ' + ROM.get(m.group(1), m.group(1)), text)
    text = re.sub(r'\bh\. (?=\d)', 'hacia ', text)
    text = re.sub(r'\bm\. (?=\d)', 'muerto en ', text)
    text = re.sub(r'(\d)[–-](\d)', r'\1 a \2', text)
    text = text.replace('·', '.').replace('→', ' ').replace('←', ' ')
    return re.sub(r'\s+', ' ', text).strip()

def spoken(text, lang='en'):
    """Narration form of a text. The written guide is not changed."""
    if lang == 'es': return spoken_es(text)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\br\. (?=\d)', 'reigned ', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?\s*\(Roxelana\)|Roxelana\s*\(H[üu]rrem(?: Sultan)?\)', 'Roxelana', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?', 'Roxelana', text)
    text = re.sub(r'(\d(?:st|nd|rd|th)) c\.', r'\1 century', text)
    text = re.sub(r'\bc\. (?=\d)', 'around ', text)
    return re.sub(r'\s+', ' ', text).strip()

def synth(text, voice, key, lang='en'):
    body = {'input': {'text': spoken(text, lang)},
            'voice': {'languageCode': voice[:5], 'name': voice},
            'audioConfig': {'audioEncoding': 'MP3', 'speakingRate': RATE}}
    req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize',
        data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'X-Goog-Api-Key': key})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return base64.b64decode(json.load(r)['audioContent'])
    except urllib.error.HTTPError as e:
        sys.exit(f'Google TTS error {e.code}: {e.read().decode()[:400]}')

VOICE, RATE, MIN = 'en-US-Chirp3-HD-Iapetus', 1.05, 300
VOICE_ES = 'es-ES-Chirp3-HD-Iapetus'  # chosen by the owner from the samples
OUT = 'worker/public/audio'

def cards(lang='en'):
    """key -> text. Keys are the English headings in every language (the player maps them to what is shown); which cards exist is decided
    on the English text, so both languages narrate the same cards."""
    d = json.load(open('veri.json'))
    es = lang == 'es'
    KEV, ATT = ('Hecho clave', 'En Topkapı') if es else ('Key event', 'At Topkapı')
    plain = lambda x: re.sub(r'<[^>]+>', '', str(x))
    end = lambda t: t if t.rstrip().endswith(('.', '!', '?', ':')) else t + '.'
    c = {}
    for k in ('GN', 'BC', 'HG', 'AV', 'TC', 'FC', 'CN', 'DM'):
        g = d[k]['en']; ge = d[k]['es'] if es else g
        if len(plain(' '.join(p for _, p in g['s']))) >= MIN:
            for (h, p), (he, pe) in zip(g['s'], ge['s']):
                c[f"I|{g['t']}|{h}"] = end(he) + ' ' + pe
    for v in d['E'].values():
        e0 = v['en']; e = v['es'] if es else e0
        body0 = f"{end(e0['r'])} {end(e0['s'])} Key event: {end(e0['e'])} At Topkapı: {end(e0['p'])}"
        body = f"{end(e['r'])} {end(e['s'])} {KEV}: {end(e['e'])} {ATT}: {end(e['p'])}"
        if len(plain(body0)) >= MIN:
            c['E|' + e0['t']] = end(e['t']) + ' ' + body
    for x in d['D']:
        body0 = ' '.join(end(a[0]) for a in x['bE'] + x['cE'])
        body = ' '.join(end(a[0]) for a in x['bS'] + x['cS']) if es else body0
        if len(plain(body0)) >= MIN:
            key = 'B|' + x['aE']
            assert key not in c, 'two long buildings share a name: ' + key
            c[key] = end(x['aS'] if es else x['aE']) + ' ' + body
    for k, v in d['BAE'].items():
        body0 = ' '.join(end(a) for a in v[1])
        if len(plain(body0)) >= MIN:
            ve = d['BAS'][k] if es else v
            body = ' '.join(end(a) for a in ve[1])
            nm = d['BANS'][k] if es else d['BAN'][k]
            c['B|' + d['BAN'][k]] = end(nm) + ' ' + body
    # model-only objects (EKY: Wikimedia plan items) and the merged Halberdiers' Barracks (KISLA)
    for x in list(d.get('EKY', [])) + ([d['KISLA']] if d.get('KISLA') else []):
        body0 = ' '.join(end(a[0]) for a in x['bE'])
        body = ' '.join(end(a[0]) for a in x['bS']) if es else body0
        if len(plain(body0)) >= MIN:
            key = 'B|' + x['aE']
            assert key not in c, 'two long buildings share a name: ' + key
            c[key] = end(x['aS'] if es else x['aE']) + ' ' + body
    return c

def name(text, lang='en'):
    voice = VOICE_ES if lang == 'es' else VOICE
    return hashlib.sha1(f'{voice}|{RATE}|{spoken(text, lang)}'.encode()).hexdigest()[:16] + '.mp3'

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) in (2, 3) else ''
    es = len(sys.argv) == 3 and sys.argv[2] == 'es'
    if mode not in ('sample', 'all', 'list') or (len(sys.argv) == 3 and not (mode == 'sample' and es)):
        sys.exit(__doc__)
    ES_READY = json.load(open('veri.json')).get('ES') == 1
    LANGS = ['en'] + (['es'] if ES_READY else [])
    if mode == 'list':
        for lg in LANGS:
            c = cards(lg)
            print(lg, len(c), 'files,', sum(len(spoken(t, lg)) for t in c.values()), 'characters, longest', max(len(spoken(t, lg).encode()) for t in c.values()), 'bytes')
        sys.exit()
    key = os.environ.get('GOOGLE_TTS_API_KEY') or sys.exit('GOOGLE_TTS_API_KEY is not set')
    if mode == 'sample':
        os.makedirs('tts/out', exist_ok=True)
        for v in (VOICES_ES if es else VOICES):
            open(f'tts/out/sample-{v}.mp3', 'wb').write(synth(SAMPLE_ES if es else SAMPLE, v, key, 'es' if es else 'en'))
            print('ok', v)
        sys.exit()
    os.makedirs(OUT, exist_ok=True)
    mans = {}
    for lg in LANGS:
        man = mans[lg] = {}
        for k, t in cards(lg).items():
            f = man[k] = name(t, lg)
            if not os.path.exists(f'{OUT}/{f}'):
                data = synth(t, VOICE_ES if lg == 'es' else VOICE, key, lg)
                open(f'{OUT}/{f}', 'wb').write(data)
                print('generated', lg, k, len(data))
    keep = {f for m in mans.values() for f in m.values()}
    for f in os.listdir(OUT):
        if f.endswith('.mp3') and f not in keep:
            os.remove(f'{OUT}/{f}')
    for lg, man in mans.items():
        json.dump(man, open(f"{OUT}/manifest{'-es' if lg == 'es' else ''}.json", 'w'), ensure_ascii=False, indent=0, sort_keys=True)
        print(lg, len(man), 'files ready')
