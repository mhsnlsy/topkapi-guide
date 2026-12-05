#!/usr/bin/env python3
"""One-off narration generator (Google Chirp 3 HD, male voices).
  python3 tts/uret.py sample   -> same paragraph in several voices (tts/out/)
Needs env GOOGLE_TTS_API_KEY. Audio is generated once and served as static files."""
import base64, json, os, re, sys, urllib.request

VOICES = ['en-GB-Chirp3-HD-Charon', 'en-GB-Chirp3-HD-Orus', 'en-US-Chirp3-HD-Iapetus']
SAMPLE = ("Beyond the Gate of Felicity, known as Bâbüssaâde, lay the Enderun, the inner palace. "
          "Nearby, the Harem was home to the Valide Sultan, the mother of the sultan, "
          "and to figures such as Hürrem and Kösem.")

def spoken(text):
    """Narration form of a text. The written guide is not changed."""
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?\s*\(Roxelana\)|Roxelana\s*\(H[üu]rrem(?: Sultan)?\)', 'Roxelana', text)
    text = re.sub(r'H[üu]rrem(?: Sultan)?', 'Roxelana', text)
    return re.sub(r'\s+', ' ', text).strip()

def synth(text, voice, key):
    body = {'input': {'text': spoken(text)},
            'voice': {'languageCode': voice[:5], 'name': voice},
            'audioConfig': {'audioEncoding': 'MP3'}}
    req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize',
        data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'X-Goog-Api-Key': key})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return base64.b64decode(json.load(r)['audioContent'])
    except urllib.error.HTTPError as e:
        sys.exit(f'Google TTS error {e.code}: {e.read().decode()[:400]}')

if __name__ == '__main__':
    if sys.argv[1:] != ['sample']:
        sys.exit(__doc__)
    key = os.environ.get('GOOGLE_TTS_API_KEY') or sys.exit('GOOGLE_TTS_API_KEY is not set')
    os.makedirs('tts/out', exist_ok=True)
    for v in VOICES:
        open(f'tts/out/sample-{v}.mp3', 'wb').write(synth(SAMPLE, v, key))
        print('ok', v)
