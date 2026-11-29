"""Baut den Ordner web-app/ aus HeLP-Editor.html.

Aufruf (im Projektordner):  python3 werkzeuge/web-app-bauen.py

- kopiert HeLP-Editor.html nach web-app/index.html und setzt dabei
  Web-App-Kennung, Versionsnummer und die Feedback-Angaben aus werkzeuge/feedback.json ein
- kopiert den Claude-Skill (help-arbeitsblatt.zip) dazu
- schreibt web-app/sw.js mit einer Version, die sich aus dem Inhalt ergibt
  (geänderter Editor → neue Version → installierte Apps aktualisieren sich)
Danach committen und pushen; GitHub veröffentlicht web-app/ automatisch.
"""
import hashlib
import html as htmlmod
import json
import os
import shutil

basis = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
quelle = os.path.join(basis, 'HeLP-Editor.html')
ziel = os.path.join(basis, 'web-app')
os.makedirs(ziel, exist_ok=True)

feedback = {}
pfad_fb = os.path.join(basis, 'werkzeuge', 'feedback.json')
if os.path.exists(pfad_fb):
    with open(pfad_fb, encoding='utf-8') as f:
        feedback = json.load(f)

with open(quelle, encoding='utf-8') as f:
    seite = f.read()
titel = '<title>HeLP-Editor</title>'
assert titel in seite
metas = ['<meta name="help-webapp" content="1">']
for schluessel, name in (('github', 'help-feedback-github'), ('mail', 'help-feedback-mail')):
    if feedback.get(schluessel):
        metas.append(f'<meta name="{name}" content="{htmlmod.escape(feedback[schluessel])}">')

shutil.copyfile(os.path.join(basis, 'help-arbeitsblatt.zip'), os.path.join(ziel, 'help-arbeitsblatt.zip'))

# Version aus allem, was ausgeliefert wird
inhalt = (seite + ''.join(metas)).encode('utf-8')
for name in ['manifest.webmanifest'] + sorted('icons/' + f for f in os.listdir(os.path.join(ziel, 'icons'))):
    with open(os.path.join(ziel, name), 'rb') as f:
        inhalt += f.read()
with open(os.path.join(basis, 'werkzeuge', 'sw.vorlage.js'), 'rb') as f:
    inhalt += f.read()
version = hashlib.sha256(inhalt).hexdigest()[:12]
metas.append(f'<meta name="help-version" content="{version}">')

with open(os.path.join(ziel, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(seite.replace(titel, titel + '\n' + '\n'.join(metas), 1))
with open(os.path.join(basis, 'werkzeuge', 'sw.vorlage.js'), encoding='utf-8') as f:
    sw = f.read().replace('__VERSION__', version)
with open(os.path.join(ziel, 'sw.js'), 'w', encoding='utf-8') as f:
    f.write(sw)
print('web-app gebaut, Version', version, '| E-Mail-Knopf:', 'an' if feedback.get('mail') else 'aus')
