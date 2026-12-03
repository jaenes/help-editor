# Werkzeuge

| Datei | Zweck | Aufruf (im Projektordner) |
|---|---|---|
| `web-app-bauen.py` | baut die Web-App aus `HeLP-Editor.html` (Live oder Beta) | `python3 werkzeuge/web-app-bauen.py [--beta] [--ziel ORDNER]` |
| `editor-bauen.py` | bettet KaTeX (Formelsatz, Schriften), HeLP-Logo und Beispielblatt in `HeLP-Editor.html` ein – nur nötig, wenn sich Logo, KaTeX oder das Beispiel ändern | `python3 werkzeuge/editor-bauen.py HeLP-Editor.html help-arbeitsblatt/beispiel.helpblatt werkzeuge/katex werkzeuge/assets` |
| `icons-bauen.swift` | erzeugt die App-Symbole aus dem HeLP-Baum (macOS) | `swift werkzeuge/icons-bauen.swift werkzeuge/assets/baum-gross.png werkzeuge/web/icons` (Beta: `… werkzeuge/web/icons-beta beta`) |
| `sw.vorlage.js` | Vorlage für den Offline-Speicher der Web-App | wird von `web-app-bauen.py` benutzt |
| `katex/` | KaTeX 0.16.11 (MIT-Lizenz) mit Schriften | – |
| `assets/` | HeLP-Logo und Baum-Symbol | – |
