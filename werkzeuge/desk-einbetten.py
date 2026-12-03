"""Bettet den handgeschriebenen Schriftzug „Desk“ (werkzeuge/assets/desk-handschrift.png) in HeLP-Editor.html ein.

Die PNG ist schwarz mit Alphakanal; der Editor nutzt sie als CSS-Maske und färbt sie beliebig ein.
Neue Handschrift:  swift werkzeuge/handschrift-freistellen.swift <foto> werkzeuge/assets/desk-handschrift.png 240
danach:            python3 werkzeuge/desk-einbetten.py
"""
import base64
import os
import re

basis = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(basis, 'werkzeuge', 'assets', 'desk-handschrift.png'), 'rb') as f:
    url = 'data:image/png;base64,' + base64.b64encode(f.read()).decode('ascii')
pfad = os.path.join(basis, 'HeLP-Editor.html')
with open(pfad, encoding='utf-8') as f:
    seite = f.read()
neu, n = re.subn(r'/\*DESK-START\*/.*?/\*DESK-ENDE\*/', lambda m: f'/*DESK-START*/url({url})/*DESK-ENDE*/', seite, flags=re.S)
assert n == 1, 'Markierung DESK nicht gefunden'
with open(pfad, 'w', encoding='utf-8') as f:
    f.write(neu)
print('Schriftzug „Desk“ eingebettet,', len(url) // 1024, 'KB')
