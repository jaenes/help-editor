#!/usr/bin/env python3
"""Bettet ein PNG/JPG als bild-Element in eine .helpblatt-Datei ein.

Aufruf:
  python3 bild_einbetten.py blatt.helpblatt grafik.png [--seite 0] [--nach 3] [--breite 80] [--schatten]

--seite   Index der Seite (Standard 0)
--nach    Element-Index, hinter dem das Bild eingefügt wird (Standard: ans Ende)
--breite  Breite in mm (Standard 80); die Höhe setzt der Editor aus dem Seitenverhältnis
"""
import argparse
import base64
import json
import mimetypes
import uuid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('blatt')
    ap.add_argument('bild')
    ap.add_argument('--seite', type=int, default=0)
    ap.add_argument('--nach', type=int, default=None)
    ap.add_argument('--breite', type=float, default=80)
    ap.add_argument('--schatten', action='store_true')
    a = ap.parse_args()

    with open(a.blatt, encoding='utf-8') as f:
        d = json.load(f)
    mime = mimetypes.guess_type(a.bild)[0] or 'image/png'
    with open(a.bild, 'rb') as f:
        data = base64.b64encode(f.read()).decode('ascii')
    aid = 'a' + uuid.uuid4().hex[:10]
    d.setdefault('assets', {})[aid] = f'data:{mime};base64,{data}'
    el = {'typ': 'bild', 'asset': aid, 'w': a.breite, 'schatten': a.schatten, 'zentriert': True}
    elemente = d['seiten'][a.seite].setdefault('elemente', [])
    pos = len(elemente) if a.nach is None else a.nach + 1
    elemente.insert(pos, el)
    with open(a.blatt, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(f'Bild {a.bild} als {aid} auf Seite {a.seite}, Position {pos} eingefügt.')


if __name__ == '__main__':
    main()
