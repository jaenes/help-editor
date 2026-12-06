#!/usr/bin/env python3
"""Prüft eine .helpblatt-Datei auf Formatfehler und schätzt das Seitenbudget.

Aufruf:  python3 pruefen.py blatt.helpblatt
Exit-Code 0 = keine Fehler (Warnungen möglich), 1 = Fehler.
"""
import json
import re
import sys

TYPEN = {
    'ueberschrift', 'text', 'auftrag', 'merke', 'karo', 'rechenkasten', 'notiz', 'infobox',
    'tabelle', 'linien', 'bruch', 'raster', 'kreis', 'balken', 'zahlenstrahl', 'bild', 'reihe', 'postit',
    'formel', 'pfeil', 'qr', 'koordinaten', 'auswahl', 'luecke', 'aufgabe', 'punktetabelle', 'notenschluessel', 'meme', 'email', 'chat',
}
HEX = re.compile(r'^#[0-9a-fA-F]{6}$')
FARBFELDER = {('karo', 'rahmen'), ('karo', 'linien'), ('merke', 'farbe'), ('notiz', 'farbe'), ('infobox', 'farbe'), ('pfeil', 'farbe'), ('raster', 'farbe')}
WERTE = {
    ('karo', 'rahmen'): {'tuerkis', 'pink', 'gruen', 'grau', 'keiner'},
    ('karo', 'linien'): {'grau', 'tuerkis', 'pink', 'gruen'},
    ('merke', 'variante'): {'rahmen', 'postit'},
    ('merke', 'farbe'): {'pink', 'gelb', 'tuerkis', 'gruen'},
    ('notiz', 'farbe'): {'pink', 'gelb', 'tuerkis', 'gruen'},
    ('infobox', 'farbe'): {'pink', 'tuerkis', 'gruen'},
    ('bruch', 'farbe'): {'schwarz', 'gruen', 'pink'},
    ('text', 'ausrichtung'): {'left', 'center', 'right'},
    ('linien', 'stil'): {'punktiert', 'durchgezogen'},
    ('bild', 'rahmen'): {'keiner', 'duenn', 'rund', 'farbe', 'foto', 'polaroid', 'klebeband', 'kreis'},
    ('bild', 'schatten'): {'keiner', 'weich', 'stark', 'kontur', True, False},
    ('text', 'rahmen'): {'keiner', 'grau', 'tuerkis', 'pink', 'flaeche'},
    ('pfeil', 'richtung'): {'rechts', 'links', 'hoch', 'runter', 'rechts-runter', 'rechts-hoch', 'links-runter', 'links-hoch'},
    ('pfeil', 'farbe'): {'schwarz', 'pink', 'tuerkis', 'gruen', 'blau', 'grau'},
    ('pfeil', 'spitzen'): {'ende', 'beide', 'keine'},
    ('formel', 'farbe'): {'schwarz', 'gruen', 'pink'},
}
ARTEN = {'arbeitsblatt', 'infotext', 'klassenarbeit'}
ICONS = {'mathe', 'deutsch', 'sprachen', 'wirtschaft', 'natur', 'geschichte', 'informatik', 'kunst', 'allgemein', 'help', 'keins'}
TOP = {'voll': 46, 'schmal': 24, 'keiner': 12}
UNTEN = 272
ANTWORT_EXTRA = [0]  # wird in main() aus meta.antwortHoehe gesetzt
BREITE = 176
ERLAUBTE_TAGS = {'b', 'strong', 'i', 'em', 'u', 'br', 'p', 'div', 'ul', 'ol', 'li', 'span', 'sub', 'sup'}

fehler, warn = [], []


def zeilen_text(t, breite):
    """Grobe Schätzung gedruckter Zeilen für Mini-Markdown-Text."""
    if not t:
        return 0
    t = re.sub(r'<[^>]+>', '', t).replace('**', '').replace('==', '')
    zeichen_pro_zeile = max(10, int(breite / 176 * 95))
    n = 0
    for zeile in t.split('\n'):
        if zeile.strip():
            n += max(1, -(-len(zeile) // zeichen_pro_zeile))
    return n


def hoehe(e, breite):
    if e.get('h') is not None:
        return float(e['h'])
    typ = e.get('typ')
    z = e.get('zeilen') or 0
    txt = e.get('text') or e.get('html') or ''
    w = e.get('w') or breite
    if typ == 'ueberschrift':
        return 10
    if typ == 'text':
        return 2 + 6 * zeilen_text(txt, w) * (e.get('groesse', 11) / 11)
    if typ == 'auftrag':
        return 18 + 6 * zeilen_text(txt, w - 10)
    if typ == 'merke':
        return 15 + max(5 * z, 5 * zeilen_text(txt, w - 8)) + (7 if e.get('variante') == 'postit' else 0)
    if typ == 'karo':
        return 5 * (z or 6)
    if typ == 'rechenkasten':
        return 8 + max(5 * z, 5 * zeilen_text(txt, w - 8))
    if typ in ('notiz', 'postit'):
        return max(5 * z + 11, 12 + 6 * zeilen_text(txt, w - 10))
    if typ == 'infobox':
        return 6 + 6 * zeilen_text(txt, w - 10)
    if typ == 'tabelle':
        return 8 * len(e.get('zellen') or [[], []])
    if typ == 'linien':
        return (e.get('anzahl') or 4) * (e.get('abstand') or 9) + 1
    if typ == 'bruch':
        return 22
    if typ == 'raster':
        sp = e.get('spalten') or 8
        return (e.get('zeilen') or 2) * ((e.get('w') or min(BREITE, sp * 8)) / sp)
    if typ == 'kreis':
        return e.get('w') or 36
    if typ == 'balken':
        return 12 if e.get('skala') is False else 18
    if typ == 'zahlenstrahl':
        return 16
    if typ == 'bild':
        return 40
    if typ == 'formel':
        g = e.get('groesse', 14) / 14
        lat = e.get('latex', '')
        hoch = 1 + lat.count('\\\\') + (1 if '\\frac' in lat else 0)
        return 8 * g * hoch + 2
    if typ == 'pfeil':
        return 10
    if typ == 'koordinaten':
        return e.get('w') or 90
    if typ == 'luecke':
        return 8 + 9 * zeilen_text(txt, w) + (12 if e.get('wortkasten') in ('oben', 'unten') else 0)
    if typ == 'aufgabe':
        return 4 + 6 * zeilen_text(txt, w - 40)
    if typ == 'punktetabelle':
        return 30
    if typ == 'notenschluessel':
        return 90 if e.get('darstellung') == 'hoch' else 24
    if typ == 'chat':
        return 2 * (e.get('w') or 70)
    if typ == 'email':
        return 40 + 6 * zeilen_text(txt, w - 8)
    if typ == 'auswahl':
        opt = e.get('optionen') or ['', '', '', '']
        sp = max(1, int(e.get('spalten') or 1))
        zeilen = -(-len(opt) // sp)
        return (7 if e.get('frage') else 0) + zeilen * 6.5 + 1
    if typ == 'qr':
        return (e.get('w') or 28) + (5 if e.get('beschriftung') else 0)
    return 20


def pruefe_el(e, ort):
    if not isinstance(e, dict):
        fehler.append(f'{ort}: Element ist kein Objekt')
        return
    typ = e.get('typ')
    if typ not in TYPEN:
        fehler.append(f'{ort}: unbekannter typ {typ!r}')
        return
    if typ == 'reihe':
        kinder = e.get('elemente')
        if not isinstance(kinder, list) or not kinder:
            fehler.append(f'{ort}: reihe ohne elemente')
            return
        summe = sum(k.get('w') or 0 for k in kinder if isinstance(k, dict))
        if summe > BREITE:
            warn.append(f'{ort}: Breiten der reihe ergeben {summe} mm > {BREITE} mm')
        for i, k in enumerate(kinder):
            if isinstance(k, dict) and k.get('typ') == 'reihe':
                fehler.append(f'{ort}.{i}: reihe in reihe ist nicht erlaubt')
            else:
                pruefe_el(k, f'{ort}.{i}')
        return
    for (t, feld), erlaubt in WERTE.items():
        if t == typ and feld in e and e[feld] not in erlaubt and not ((t, feld) in FARBFELDER and HEX.match(str(e[feld]))):
            fehler.append(f'{ort}: {feld}={e[feld]!r} nicht erlaubt ({", ".join(sorted(erlaubt))})')
    if typ == 'formel' and not str(e.get('latex', '')).strip():
        fehler.append(f'{ort}: formel braucht latex')
    if typ == 'formel' and '$' in str(e.get('latex', '')):
        warn.append(f'{ort}: formel.latex ohne $-Zeichen schreiben')
    for feld in ('rahmenfarbe',) + (('farbe',) if typ in ('kreis', 'koordinaten') else ()):
        if e.get(feld) and not HEX.match(str(e[feld])) and e[feld] not in ('tuerkis', 'pink', 'gruen', 'grau', 'schwarz', 'blau', 'gelb', 'petrol'):
            fehler.append(f'{ort}: {feld}={e[feld]!r} – erlaubt sind #RRGGBB oder ein Farbname')
    if typ == 'koordinaten' and str(e.get('quadranten', 'alle')) not in ('alle', '1', '2', '3', '4', '12', '14', '23', '34'):
        fehler.append(f'{ort}: quadranten muss alle, 1, 2, 3, 4, 12, 14, 23 oder 34 sein')
    if typ == 'auswahl':
        opt = e.get('optionen')
        if not isinstance(opt, list) or len(opt) < 2:
            fehler.append(f'{ort}: auswahl braucht mindestens 2 optionen')
            opt = []
        if e.get('modus', 'multiple') not in ('multiple', 'single'):
            fehler.append(f'{ort}: modus muss multiple oder single sein')
        ri = e.get('richtig', [])
        ri = ri if isinstance(ri, list) else [ri]
        idx = [(ord(v.lower()) - 97) if isinstance(v, str) else v for v in ri]
        if any(not isinstance(i, int) or i < 0 or i >= len(opt) for i in idx):
            fehler.append(f'{ort}: richtig verweist auf nicht vorhandene Option')
        if e.get('modus') == 'single' and len(idx) > 1:
            warn.append(f'{ort}: single choice mit mehreren richtigen Antworten – nur die erste zählt')
        if not idx:
            warn.append(f'{ort}: keine richtige Antwort angegeben')
    if typ == 'luecke' and '[[' not in str(e.get('text', '')) + str(e.get('html', '')):
        fehler.append(f'{ort}: luecke ohne [[Lücke]]')
    if typ == 'aufgabe':
        if str(e.get('ebene', 1)) not in ('1', '2'):
            fehler.append(f'{ort}: ebene muss 1 (Aufgabe) oder 2 (Teilaufgabe) sein')
        if not isinstance(e.get('punkte', 0), (int, float)) or e.get('punkte', 0) < 0:
            fehler.append(f'{ort}: punkte muss eine Zahl >= 0 sein')
    if typ == 'chat':
        ns = e.get('nachrichten')
        if not (isinstance(ns, list) and ns) and not e.get('verlauf'):
            fehler.append(f'{ort}: chat braucht nachrichten (Liste) oder verlauf (Text)')
        for i, m in enumerate(ns or []):
            if isinstance(m, dict) and m.get('von', 'andere') not in ('ich', 'andere'):
                fehler.append(f'{ort}.nachrichten[{i}]: von muss ich oder andere sein')
    if typ == 'qr' and not str(e.get('url', '')).strip():
        fehler.append(f'{ort}: qr braucht url')
    if typ == 'bruch' and ('z' not in e or 'n' not in e):
        fehler.append(f'{ort}: bruch braucht z und n')
    if typ == 'raster' and (e.get('gefuellt') or 0) > (e.get('spalten') or 8) * (e.get('zeilen') or 2):
        warn.append(f'{ort}: gefuellt größer als Anzahl Felder')
    if typ == 'kreis' and (e.get('gefuellt') or 0) > (e.get('teile') or 4):
        warn.append(f'{ort}: gefuellt größer als teile')
    if typ == 'tabelle':
        z = e.get('zellen')
        if not isinstance(z, list) or not all(isinstance(r, list) for r in z):
            fehler.append(f'{ort}: tabelle.zellen muss eine Liste von Zeilen sein')
    if typ == 'bild' and not (e.get('src') or e.get('asset') or e.get('platzhalter')):
        fehler.append(f'{ort}: bild braucht src (Data-URL), asset oder platzhalter (Beschreibung, was hingehört)')
    if typ == 'bild' and e.get('platzhalter') and not (e.get('src') or e.get('asset')):
        warn.append(f'{ort}: Bildplatzhalter „{e["platzhalter"]}“ – die Lehrkraft muss das Bild im Editor einsetzen')
    if typ == 'bild' and e.get('src') and not str(e['src']).startswith('data:image/'):
        fehler.append(f'{ort}: bild.src muss eine Data-URL sein (keine externen Links – Editor ist offline)')
    html = e.get('html') or ''
    for tag in re.findall(r'</?\s*([a-zA-Z0-9]+)', html):
        if tag.lower() not in ERLAUBTE_TAGS:
            warn.append(f'{ort}: HTML-Tag <{tag}> wird entfernt')
    for k in ('x', 'y', 'w', 'h'):
        if k in e and not isinstance(e[k], (int, float)):
            fehler.append(f'{ort}: {k} muss eine Zahl (mm) sein')
    if 'x' in e and isinstance(e['x'], (int, float)) and e['x'] < 20:
        warn.append(f'{ort}: x={e["x"]} liegt im Heftrand (0–20 mm)')


def budget(seite, nr):
    kopf = seite.get('kopf') or ('voll' if nr == 0 else 'schmal')
    y = TOP.get(kopf, 46) + (max(0, ANTWORT_EXTRA[0]) if kopf == 'voll' else 0)
    for e in seite.get('elemente') or []:
        if not isinstance(e, dict):
            continue
        if e.get('typ') != 'reihe' and 'x' in e and 'y' in e:
            continue
        if e.get('typ') == 'reihe':
            h = max((hoehe(k, k.get('w') or BREITE / max(1, len(e['elemente']))) for k in e.get('elemente') or [] if isinstance(k, dict)), default=0)
        else:
            h = hoehe(e, e.get('w') or BREITE)
        y += h + (e.get('abstandNach', 4))
    return y - 4


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        with open(sys.argv[1], encoding='utf-8') as f:
            d = json.load(f)
    except Exception as ex:
        print(f'FEHLER: Datei ist kein gültiges JSON: {ex}')
        sys.exit(1)
    if d.get('format') != 'helpblatt':
        fehler.append('format muss "helpblatt" sein')
    m = d.get('meta')
    if not isinstance(m, dict):
        fehler.append('meta fehlt')
        m = {}
    if m.get('art', 'arbeitsblatt') not in ARTEN:
        fehler.append(f'meta.art={m.get("art")!r} nicht erlaubt ({", ".join(sorted(ARTEN))})')
    for k in ('fach', 'plan', 'la', 'titel'):
        if not m.get(k):
            warn.append(f'meta.{k} ist leer')
    if m.get('ki', '') not in ('', 'ohne', 'unterstuetzt', 'ki', 'bilder', 'eigen'):
        fehler.append('meta.ki muss "ki", "unterstuetzt", "bilder", "ohne" oder "eigen" sein')
    if not m.get('ki'):
        warn.append('meta.ki fehlt – bei mit Claude erstellten Blättern "ki" setzen')
    if m.get('antwortHoehe') is not None and not (isinstance(m['antwortHoehe'], (int, float)) and 14 <= m['antwortHoehe'] <= 140):
        fehler.append('meta.antwortHoehe muss eine Zahl zwischen 14 und 140 (mm) sein')
    if m.get('art', 'arbeitsblatt') == 'arbeitsblatt' and not m.get('lernaufgabe'):
        warn.append('meta.lernaufgabe fehlt – das Antwortfeld zeigt dann nur „Beantworte die Lernaufgabe“')
    if m.get('lernaufgabe') and not m.get('laAntwort'):
        warn.append('meta.laAntwort fehlt – auf der Lösungsseite steht keine Antwort auf die Lernaufgabe')
    for k in ('akzent', 'reiterFarbe'):
        if m.get(k) and not HEX.match(str(m[k])):
            fehler.append(f'meta.{k} muss #RRGGBB sein')
    if m.get('palette') and not all(HEX.match(str(c)) for c in m['palette']):
        fehler.append('meta.palette: nur #RRGGBB-Werte')
    if m.get('icon') and m['icon'] not in ICONS:
        fehler.append(f'meta.icon={m["icon"]!r} nicht erlaubt ({", ".join(sorted(ICONS))})')
    if len(str(m.get('fach', ''))) > 14:
        warn.append('meta.fach ist lang – die Wortmarke wird breit')
    if m.get('art', 'arbeitsblatt') == 'arbeitsblatt' and isinstance(m.get('antwortHoehe'), (int, float)):
        ANTWORT_EXTRA[0] = m['antwortHoehe'] - 20
    seiten = d.get('seiten')
    if not isinstance(seiten, list) or not seiten:
        fehler.append('seiten fehlt oder ist leer')
        seiten = []
    zaehler = {}
    anzahl = {'material': 0, 'loesung': 0}
    for i, s in enumerate(seiten):
        typ = s.get('typ', 'material')
        if typ not in anzahl:
            fehler.append(f'seiten[{i}].typ={typ!r} – erlaubt: material, loesung')
            continue
        anzahl[typ] += 1
        for j, e in enumerate(s.get('elemente') or []):
            pruefe_el(e, f'seiten[{i}].elemente[{j}]')
        nr = zaehler.get(typ, 0)
        zaehler[typ] = nr + 1
        ende = budget(s, nr)
        if ende > UNTEN + 0.5:
            warn.append(f'seiten[{i}] ({typ}): geschätzt bis y={ende:.0f} mm, nutzbar bis {UNTEN} – der Editor bricht auf eine neue Seite um (ca. {ende - UNTEN:.0f} mm zu viel)')
    if anzahl['loesung'] and anzahl['loesung'] != anzahl['material']:
        warn.append(f'{anzahl["material"]} Materialseiten, aber {anzahl["loesung"]} Lösungsseiten')
    if not anzahl['loesung'] and m.get('art', 'arbeitsblatt') == 'arbeitsblatt':
        warn.append('keine Lösungsseite')

    for f_ in fehler:
        print('FEHLER: ' + f_)
    for w_ in warn:
        print('Warnung: ' + w_)
    if not fehler:
        print(f'OK – {anzahl["material"]} Materialseite(n), {anzahl["loesung"]} Lösungsseite(n).')
    sys.exit(1 if fehler else 0)


if __name__ == '__main__':
    main()
