"""Baut den Ordner web-app/ aus HeLP-Editor.html.

Aufruf (im Projektordner):  python3 werkzeuge/web-app-bauen.py

- kopiert HeLP-Editor.html nach web-app/index.html
- schreibt web-app/sw.js mit einer Version, die sich aus dem Editor-Inhalt ergibt
  (geänderter Editor → neue Version → installierte Apps aktualisieren sich)
Danach den kompletten Ordner web-app/ auf den Webserver hochladen.
"""
import hashlib
import os
import shutil

basis = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
quelle = os.path.join(basis, 'HeLP-Editor.html')
ziel = os.path.join(basis, 'web-app')
os.makedirs(ziel, exist_ok=True)

with open(quelle, encoding='utf-8') as f:
    html = f.read()
assert '<title>HeLP-Editor</title>' in html
# Markierung: nur die ausgelieferte Web-App bindet Manifest und Offline-Speicher ein
html = html.replace('<title>HeLP-Editor</title>', '<title>HeLP-Editor</title>\n<meta name="help-webapp" content="1">', 1)
with open(os.path.join(ziel, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html)
shutil.copyfile(os.path.join(basis, 'help-arbeitsblatt.zip'), os.path.join(ziel, 'help-arbeitsblatt.zip'))
inhalt = b''
for name in ['index.html', 'manifest.webmanifest'] + sorted('icons/' + f for f in os.listdir(os.path.join(ziel, 'icons'))):
    with open(os.path.join(ziel, name), 'rb') as f:
        inhalt += f.read()
with open(os.path.join(basis, 'werkzeuge', 'sw.vorlage.js'), 'rb') as f:
    inhalt += f.read()
version = hashlib.sha256(inhalt).hexdigest()[:12]

with open(os.path.join(basis, 'werkzeuge', 'sw.vorlage.js'), encoding='utf-8') as f:
    sw = f.read().replace('__VERSION__', version)
with open(os.path.join(ziel, 'sw.js'), 'w', encoding='utf-8') as f:
    f.write(sw)
print('web-app gebaut, Version', version)
