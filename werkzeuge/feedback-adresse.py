"""Legt fest, an welche E-Mail-Adresse der Knopf „Per E-Mail“ im Melde-Formular schickt.

Aufruf (im Projektordner):
    python3 werkzeuge/feedback-adresse.py name@beispiel.de
Ohne Adresse wird der E-Mail-Knopf wieder ausgeblendet:
    python3 werkzeuge/feedback-adresse.py --aus

Achtung: Die Adresse steht danach öffentlich in der Web-App.
Anschließend neu bauen und veröffentlichen (web-app-bauen.py, commit, push).
"""
import json
import os
import re
import sys

pfad = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'feedback.json')
daten = {}
if os.path.exists(pfad):
    with open(pfad, encoding='utf-8') as f:
        daten = json.load(f)

if len(sys.argv) != 2:
    print(__doc__)
    sys.exit(2)
wert = sys.argv[1].strip()
if wert == '--aus':
    daten.pop('mail', None)
elif re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', wert):
    daten['mail'] = wert
else:
    print('Das sieht nicht nach einer E-Mail-Adresse aus.')
    sys.exit(1)
daten.setdefault('github', 'jaenes/help-editor')
with open(pfad, 'w', encoding='utf-8') as f:
    json.dump(daten, f, ensure_ascii=False, indent=2)
print('Gespeichert. E-Mail-Knopf:', 'an' if daten.get('mail') else 'aus')
