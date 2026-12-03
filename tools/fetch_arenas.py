#!/usr/bin/env python3
"""Baja las fotos reales de las arenas desde Wikimedia Commons (prototipo2/arenas/*.jpg) y escribe CREDITOS.md."""
import json, urllib.request, urllib.parse, io, os, re, time
from PIL import Image
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'prototipo2', 'arenas')
T = {}
def get(u):
    for n in range(8):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'GameAssetFetcher/1.0'}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(8 + n * 6)
def main():
    os.makedirs(OUT, exist_ok=True); cred = ['# Créditos de las fotos de arenas\n', 'Fotos de Wikimedia Commons, redimensionadas.\n']
    for k, title in TITLES.items():
        u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'format': 'json', 'titles': 'File:' + title, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata', 'iiurlwidth': 1600})
        pg = list(json.loads(get(u))['query']['pages'].values())[0]; ii = pg['imageinfo'][0]; m = ii['extmetadata']
        im = Image.open(io.BytesIO(get(ii['thumburl']))).convert('RGB'); im.thumbnail((1600, 1600))
        im.save(os.path.join(OUT, k + '.jpg'), quality=78); time.sleep(2)
        art = re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '?'))[:80]
        cred.append(f"- **{k}**: {title} — {art} — {m.get('LicenseShortName', {}).get('value', '?')} — {ii['descriptionurl']}")
        print(k, 'ok')
    open(os.path.join(OUT, 'CREDITOS.md'), 'w', encoding='utf8').write('\n'.join(cred) + '\n')
TITLES = {
 "ciudad": "A bird's eye view of the town of Pripyat (02710022).jpg",
 "castillo": "SchlossNeuSchwanSteinInMist.JPG",
 "espacio": "Carina Nebula Details (heic0707d).jpg",
 "autopista": "Light Trails On The Highway (60829112).jpeg",
 "callejon": "DFC 6248 Nighttime alley in Pattaya Thailand with colorful lights from a distant bar reflecting on wet pavement.jpg",
 "volcan": "Etna Volcano Paroxysmal Eruption July 30 2011 - Creative Commons by gnuckx (6).jpg",
 "laboratorio": "Equipment and glassware.jpg",
 "ring": "Boxing ring at the 2012 Summer Olympics.jpg"
}
if __name__ == '__main__':
    main()
