"""Baut die Web-App aus HeLP-Editor.html.

Aufruf (im Projektordner):
    python3 werkzeuge/web-app-bauen.py                    # Live-Version nach web-app/
    python3 werkzeuge/web-app-bauen.py --beta             # Beta-Version nach web-app/beta/
    python3 werkzeuge/web-app-bauen.py --ziel _site       # anderer Zielordner (so baut GitHub)

- kopiert HeLP-Editor.html als index.html und setzt dabei Web-App-Kennung, Kanal (live/beta),
  Versionsnummer und die Feedback-Angaben aus werkzeuge/feedback.json ein
- kopiert Manifest und Symbole aus werkzeuge/web/ (Beta: eigener Name und Symbole mit BETA-Band)
- kopiert die Claude-Skills (help-arbeitsblatt.zip, help-plan-json.zip) dazu
- schreibt neuigkeiten.json aus den Commit-Nachrichten, die HeLP-Editor.html betreffen
  (die Liste steckt auch in index.html; so zeigt die App vor dem Update, was neu ist;
  Commits, deren Nachricht mit „intern:“ beginnt, erscheinen dort nicht)
- schreibt sw.js mit einer Version, die sich aus dem Inhalt ergibt
  (geänderter Editor → neue Version → installierte Apps aktualisieren sich)

Veröffentlicht wird automatisch: GitHub baut bei jedem Push auf main (Live) oder beta (Beta)
beide Versionen neu – Live unter …/help-editor/, Beta unter …/help-editor/beta/.
"""
import argparse
import hashlib
import html as htmlmod
import json
import re
import os
import shutil
import subprocess

basis = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
web = os.path.join(basis, 'werkzeuge', 'web')

ap = argparse.ArgumentParser()
ap.add_argument('--beta', action='store_true', help='Beta-Version bauen')
ap.add_argument('--ziel', help='Zielordner (Standard: web-app bzw. web-app/beta)')
arg = ap.parse_args()
kanal = 'beta' if arg.beta else 'live'
ziel = os.path.abspath(arg.ziel) if arg.ziel else os.path.join(basis, 'web-app', *(['beta'] if arg.beta else []))
os.makedirs(os.path.join(ziel, 'icons'), exist_ok=True)

feedback = {}
pfad_fb = os.path.join(basis, 'werkzeuge', 'feedback.json')
if os.path.exists(pfad_fb):
    with open(pfad_fb, encoding='utf-8') as f:
        feedback = json.load(f)

with open(os.path.join(basis, 'HeLP-Editor.html'), encoding='utf-8') as f:
    seite = f.read()
titel = '<title>HeLP Desk</title>'
assert titel in seite
metas = ['<meta name="help-webapp" content="1">', f'<meta name="help-kanal" content="{kanal}">']
for schluessel, name in (('github', 'help-feedback-github'), ('mail', 'help-feedback-mail')):
    if feedback.get(schluessel):
        metas.append(f'<meta name="{name}" content="{htmlmod.escape(feedback[schluessel])}">')

# Skills zum Herunterladen
for zip_name in ('help-arbeitsblatt.zip', 'help-plan-json.zip'):
    q = os.path.join(basis, zip_name)
    if os.path.exists(q):
        shutil.copyfile(q, os.path.join(ziel, zip_name))

# Manifest und Symbole
with open(os.path.join(web, 'manifest.webmanifest'), encoding='utf-8') as f:
    manifest = json.load(f)
if arg.beta:
    manifest['name'] = 'HeLP Desk Beta'
    manifest['short_name'] = 'HeLP Beta'
    manifest['description'] = 'Beta-Version von HeLP Desk zum Testen neuer Funktionen.'
manifest_txt = json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
with open(os.path.join(ziel, 'manifest.webmanifest'), 'w', encoding='utf-8') as f:
    f.write(manifest_txt)
icon_quelle = os.path.join(web, 'icons-beta' if arg.beta else 'icons')
icons = sorted(os.listdir(icon_quelle))
for n in icons:
    shutil.copyfile(os.path.join(icon_quelle, n), os.path.join(ziel, 'icons', n))

# Microsoft-Anmeldung (nur für Schulen mit Teams-Schlüssel; wird erst dann nachgeladen)
msal_quelle = os.path.join(basis, 'werkzeuge', 'msal')
msal_dateien = sorted(n for n in os.listdir(msal_quelle) if n.endswith('.js') or n == 'LICENSE')
os.makedirs(os.path.join(ziel, 'msal'), exist_ok=True)
for n in msal_dateien:
    shutil.copyfile(os.path.join(msal_quelle, n), os.path.join(ziel, 'msal', n))
shutil.copyfile(os.path.join(web, 'anmelden.html'), os.path.join(ziel, 'anmelden.html'))

# Neuigkeiten aus den Commit-Nachrichten (nur Änderungen am Editor, ohne Merges und „intern:“)
def neuigkeiten_lesen(anzahl=60):
    # GitHub holt oft nur den letzten Commit (flache Kopie) – dann stünde dort jede beliebige letzte Änderung
    # als „neu“ in HeLP Desk. Deshalb vorher die ganze Geschichte nachladen.
    try:
        flach = subprocess.run(['git', '-C', basis, 'rev-parse', '--is-shallow-repository'], capture_output=True, text=True).stdout.strip()
        if flach == 'true':
            subprocess.run(['git', '-C', basis, 'fetch', '--unshallow', '--quiet'], capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        aus = subprocess.run(['git', '-C', basis, 'log', '--no-merges', f'-n{anzahl * 2}', '--format=%H%x1f%cs%x1f%s', '--', 'HeLP-Editor.html'],
                             capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return []
    liste = []
    for zeile in aus.splitlines():
        teile = zeile.split('\x1f')
        if len(teile) != 3 or re.match(r'\s*\[?intern\b', teile[2], re.I):
            continue
        liste.append({'id': teile[0][:10], 'datum': teile[1], 'text': teile[2].strip()})
    return liste[:anzahl]
neuigkeiten = neuigkeiten_lesen()
neu_txt = json.dumps(neuigkeiten, ensure_ascii=False, indent=1) + '\n'
with open(os.path.join(ziel, 'neuigkeiten.json'), 'w', encoding='utf-8') as f:
    f.write(neu_txt)
metas.append('<script type="application/json" id="help-neuigkeiten">' + json.dumps(neuigkeiten, ensure_ascii=False).replace('</', '<\\/') + '</script>')

# Version aus allem, was ausgeliefert wird
inhalt = (seite + ''.join(metas) + manifest_txt).encode('utf-8')
for n in icons:
    with open(os.path.join(icon_quelle, n), 'rb') as f:
        inhalt += f.read()
with open(os.path.join(basis, 'werkzeuge', 'sw.vorlage.js'), 'rb') as f:
    inhalt += f.read()
for p in [os.path.join(msal_quelle, n) for n in msal_dateien] + [os.path.join(web, 'anmelden.html')]:
    with open(p, 'rb') as f:
        inhalt += f.read()
version = hashlib.sha256(inhalt).hexdigest()[:12]
metas.append(f'<meta name="help-version" content="{version}">')

with open(os.path.join(ziel, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(seite.replace(titel, titel + '\n' + '\n'.join(metas), 1))
with open(os.path.join(basis, 'werkzeuge', 'sw.vorlage.js'), encoding='utf-8') as f:
    sw = f.read().replace('__VERSION__', version).replace('__KANAL__', kanal)
with open(os.path.join(ziel, 'sw.js'), 'w', encoding='utf-8') as f:
    f.write(sw)
# HeLP Manager (eigene App im Unterordner manager/, gleiche Anmeldung wie HeLP Desk: ../msal, ../anmelden.html)
mziel = os.path.join(ziel, 'manager')
os.makedirs(os.path.join(mziel, 'icons'), exist_ok=True)
mquelle = os.path.join(basis, 'werkzeuge', 'manager')
with open(os.path.join(basis, 'HeLP-Manager.html'), encoding='utf-8') as f:
    mseite = f.read()
mtitel = '<title>HeLP Manager</title>'
assert mtitel in mseite
with open(os.path.join(mquelle, 'manifest.webmanifest'), encoding='utf-8') as f:
    mmanifest = json.load(f)
if arg.beta:
    mmanifest['name'] = 'HeLP Manager Beta'
    mmanifest['short_name'] = 'Manager Beta'
mmanifest_txt = json.dumps(mmanifest, ensure_ascii=False, indent=2) + '\n'
with open(os.path.join(mziel, 'manifest.webmanifest'), 'w', encoding='utf-8') as f:
    f.write(mmanifest_txt)
for n in icons:
    shutil.copyfile(os.path.join(icon_quelle, n), os.path.join(mziel, 'icons', n))
shutil.copyfile(os.path.join(basis, 'werkzeuge', 'assets', 'logo.png'), os.path.join(mziel, 'logo.png'))
for n in ('karte-hintergrund.jpg', 'schullogo.png'):
    shutil.copyfile(os.path.join(mquelle, n), os.path.join(mziel, n))
mmetas = ['<meta name="help-webapp" content="1">', f'<meta name="help-kanal" content="{kanal}">']
mversion = hashlib.sha256((mseite + mmanifest_txt).encode('utf-8')).hexdigest()[:12]
mmetas.append(f'<meta name="help-version" content="{mversion}">')
with open(os.path.join(mziel, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(mseite.replace(mtitel, mtitel + '\n' + '\n'.join(mmetas), 1))
with open(os.path.join(mquelle, 'sw.js'), encoding='utf-8') as f:
    msw = f.read().replace('__VERSION__', mversion).replace('__KANAL__', kanal)
with open(os.path.join(mziel, 'sw.js'), 'w', encoding='utf-8') as f:
    f.write(msw)

print(f'web-app ({kanal}) gebaut nach {os.path.relpath(ziel, basis)}, Version {version}, {len(neuigkeiten)} Neuigkeiten | E-Mail-Knopf:', 'an' if feedback.get('mail') else 'aus')
