#!/usr/bin/env python3
"""One-off narration generator (Google Chirp 3 HD, male voices).
  python3 tts/uret.py sample   -> same paragraph in several voices (tts/out/)
  python3 tts/uret.py sample es -> Spanish paragraph in es-ES (Spain) and es-US (Latin American) voices (tts/out/)
  python3 tts/uret.py all      -> every long card into worker/public/audio/ (only new/changed texts are generated)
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

def spoken(text):
    """Narration form of a text. The written guide is not changed."""
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\br\. (?=\d)', 'reigned ', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?\s*\(Roxelana\)|Roxelana\s*\(H[üu]rrem(?: Sultan)?\)', 'Roxelana', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?', 'Roxelana', text)
    text = re.sub(r'(\d(?:st|nd|rd|th)) c\.', r'\1 century', text)
    text = re.sub(r'\bc\. (?=\d)', 'around ', text)
    return re.sub(r'\s+', ' ', text).strip()

def synth(text, voice, key):
    body = {'input': {'text': spoken(text)},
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
OUT = 'worker/public/audio'

def cards():
    """key -> text. Keys are the visible headings, so the player can find its card."""
    d = json.load(open('veri.json'))
    plain = lambda x: re.sub(r'<[^>]+>', '', str(x))
    end = lambda t: t if t.rstrip().endswith(('.', '!', '?', ':')) else t + '.'
    c = {}
    for k in ('GN', 'BC', 'HG', 'AV', 'TC', 'FC'):
        g = d[k]['en']
        if len(plain(' '.join(p for _, p in g['s']))) >= MIN:
            for h, p in g['s']:
                c[f"I|{g['t']}|{h}"] = end(h) + ' ' + p
    for v in d['E'].values():
        e = v['en']
        body = f"{end(e['r'])} {end(e['s'])} Key event: {end(e['e'])} At Topkapı: {end(e['p'])}"
        if len(plain(body)) >= MIN:
            c['E|' + e['t']] = end(e['t']) + ' ' + body
    for x in d['D']:
        body = ' '.join(end(a[0]) for a in x['bE'] + x['cE'])
        if len(plain(body)) >= MIN:
            key = 'B|' + x['aE']
            assert key not in c, 'two long buildings share a name: ' + key
            c[key] = end(x['aE']) + ' ' + body
    for k, v in d['BAE'].items():
        body = ' '.join(end(a) for a in v[1])
        if len(plain(body)) >= MIN:
            c['B|' + d['BAN'][k]] = end(d['BAN'][k]) + ' ' + body
    return c

def name(text):
    return hashlib.sha1(f'{VOICE}|{RATE}|{spoken(text)}'.encode()).hexdigest()[:16] + '.mp3'

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) in (2, 3) else ''
    es = len(sys.argv) == 3 and sys.argv[2] == 'es'
    if mode not in ('sample', 'all', 'list') or (len(sys.argv) == 3 and not (mode == 'sample' and es)):
        sys.exit(__doc__)
    if mode == 'list':
        c = cards()
        print(len(c), 'files,', sum(len(spoken(t)) for t in c.values()), 'characters, longest', max(len(spoken(t).encode()) for t in c.values()), 'bytes')
        sys.exit()
    key = os.environ.get('GOOGLE_TTS_API_KEY') or sys.exit('GOOGLE_TTS_API_KEY is not set')
    if mode == 'sample':
        os.makedirs('tts/out', exist_ok=True)
        for v in (VOICES_ES if es else VOICES):
            open(f'tts/out/sample-{v}.mp3', 'wb').write(synth(SAMPLE_ES if es else SAMPLE, v, key))
            print('ok', v)
        sys.exit()
    os.makedirs(OUT, exist_ok=True)
    man = {}
    for k, t in cards().items():
        f = man[k] = name(t)
        if not os.path.exists(f'{OUT}/{f}'):
            data = synth(t, VOICE, key)
            open(f'{OUT}/{f}', 'wb').write(data)
            print('generated', k, len(data))
    for f in os.listdir(OUT):
        if f.endswith('.mp3') and f not in man.values():
            os.remove(f'{OUT}/{f}')
    json.dump(man, open(f'{OUT}/manifest.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    print(len(man), 'files ready')
