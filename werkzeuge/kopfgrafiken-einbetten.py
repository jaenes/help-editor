"""Bettet die fertigen Kopfgrafiken für HeLP-Pläne in HeLP-Editor.html ein.

Aufruf (im Projektordner):  python3 werkzeuge/kopfgrafiken-einbetten.py

Quelle: werkzeuge/assets/kopfgrafiken/ – jede PNG-, JPG-, WEBP- oder SVG-Datei wird eine Kachel
im Dialog „Kopfgrafik wählen“. Der Dateiname (ohne Endung) ist die Beschriftung unter der Kachel.
Format: quadratisch, ideal 600 × 600 Pixel. Danach wie gewohnt die Web-App bauen bzw. pushen.
"""
import base64
import json
import os
import re

basis = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ordner = os.path.join(basis, 'werkzeuge', 'assets', 'kopfgrafiken')
typen = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml'}

liste = []
for datei in sorted(os.listdir(ordner), key=str.lower):
    name, endung = os.path.splitext(datei)
    if endung.lower() not in typen:
        continue
    with open(os.path.join(ordner, datei), 'rb') as f:
        daten = base64.b64encode(f.read()).decode('ascii')
    liste.append({'name': name, 'url': f'data:{typen[endung.lower()]};base64,{daten}'})

pfad = os.path.join(basis, 'HeLP-Editor.html')
with open(pfad, encoding='utf-8') as f:
    seite = f.read()
neu, n = re.subn(r'/\*KOPFGRAFIKEN-START\*/.*?/\*KOPFGRAFIKEN-ENDE\*/',
                 lambda m: '/*KOPFGRAFIKEN-START*/' + json.dumps(liste, ensure_ascii=False) + '/*KOPFGRAFIKEN-ENDE*/',
                 seite, flags=re.S)
assert n == 1, 'Markierung KOPFGRAFIKEN nicht gefunden'
with open(pfad, 'w', encoding='utf-8') as f:
    f.write(neu)
print(f'{len(liste)} Kopfgrafiken eingebettet:', ', '.join(g['name'] for g in liste))
