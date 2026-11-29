# Werkzeuge

| Datei | Zweck | Aufruf (im Projektordner) |
|---|---|---|
| `web-app-bauen.py` | erzeugt `web-app/index.html` und `web-app/sw.js` aus `HeLP-Editor.html` | `python3 werkzeuge/web-app-bauen.py` |
| `editor-bauen.py` | bettet KaTeX (Formelsatz, Schriften), HeLP-Logo und Beispielblatt in `HeLP-Editor.html` ein – nur nötig, wenn sich Logo, KaTeX oder das Beispiel ändern | `python3 werkzeuge/editor-bauen.py HeLP-Editor.html help-arbeitsblatt/beispiel.helpblatt werkzeuge/katex werkzeuge/assets` |
| `icons-bauen.swift` | erzeugt die App-Symbole aus dem HeLP-Baum (macOS) | `swift werkzeuge/icons-bauen.swift werkzeuge/assets/baum-gross.png web-app/icons`, danach Symbole mit `sips -z` auf 192/512/180/64 px bringen |
| `sw.vorlage.js` | Vorlage für den Offline-Speicher der Web-App | wird von `web-app-bauen.py` benutzt |
| `katex/` | KaTeX 0.16.11 (MIT-Lizenz) mit Schriften | – |
| `assets/` | HeLP-Logo und Baum-Symbol | – |
