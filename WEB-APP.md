# HeLP Desk als Web-App

**Veröffentlicht unter: https://jaenes.github.io/help-editor/** (Projekt: https://github.com/jaenes/help-editor)

**Beta:** https://jaenes.github.io/help-editor/beta/

## Beta und Freigabe

| | Live | Beta |
|---|---|---|
| Adresse | `…/help-editor/` | `…/help-editor/beta/` |
| Branch | `main` | `beta` |
| App-Name / Symbol | HeLP Desk | HeLP Desk Beta, Symbol mit rosa BETA-Band |
| Speicher im Browser | eigener | eigener (Knopf „Blätter aus der normalen Version übernehmen“ kopiert einmalig) |

Bei jedem Push auf `main` **oder** `beta` baut GitHub beide Versionen neu (`.github/workflows/web-app.yml`) und veröffentlicht sie gemeinsam (ca. 1–2 Minuten). Der Ordner `web-app/` wird nicht mehr eingecheckt – er entsteht beim Bauen.

**Neue Funktion entwickeln und testen:**

```bash
git checkout beta
# … HeLP-Editor.html ändern, lokal prüfen …
git add -A && git commit -m "…" && git push
```

**Beta freigeben (geht an alle):**

```bash
git checkout main && git merge beta && git push && git checkout beta
```

Installierte Apps melden beim nächsten Start „Neue Version von HeLP Desk“. Mit „Was ist neu?“ sehen die Kolleg:innen vor dem Aktualisieren, was sich geändert hat.

**Was ist neu?** Die Liste entsteht beim Bauen automatisch aus den Commit-Nachrichten, die `HeLP-Editor.html` betreffen (`neuigkeiten.json`). Deshalb die erste Zeile der Commit-Nachricht für Kolleg:innen verständlich schreiben, am besten „Bereich: was sich ändert“ (z. B. „Notenschlüssel: …“). „Fix: …“ erscheint als „Behoben“. Commits, die nur intern sind, mit „intern:“ beginnen – die tauchen nicht auf. Die letzten Neuigkeiten stehen auch unter **Hilfe → Was ist neu?**.

Lokal bauen (zum Ausprobieren): `python3 werkzeuge/web-app-bauen.py` (Live nach `web-app/`) bzw. `python3 werkzeuge/web-app-bauen.py --beta` (nach `web-app/beta/`).

Der Ordner `web-app/` ist die fertige App. Einmal ins Netz hochladen – danach können alle Kolleg:innen den Editor über einen Link öffnen, mit einem Klick als App installieren und ohne Internet benutzen.

## Was die Web-App kann

- **Eigenes App-Symbol** (HeLP-Baum) im Dock, Startmenü oder auf dem iPad-Homebildschirm, eigenes Fenster ohne Browserleiste.
- **Offline**: Nach dem ersten Öffnen liegt der ganze Editor auf dem Gerät. Ohne Netz startet er trotzdem.
- **Automatische Updates**: Lädst du eine neue Version hoch, erscheint beim nächsten Öffnen „Eine neue Version des Editors ist da – Jetzt neu laden“.
- **Doppelklick auf `.helpblatt`- und `.helpplan`-Dateien** öffnet sie direkt im installierten Editor (Windows und Mac mit Chrome oder Edge).
- Daten bleiben auf dem Gerät. Der Server liefert nur die App aus; Arbeitsblätter werden nirgends hochgeladen.

## Veröffentlichen – Variante A: GitHub Pages (kostenlos, ca. 10 Minuten)

1. Kostenloses Konto auf github.com anlegen (z. B. als Schule oder Fachschaft).
2. **New repository** → Name z. B. `help-editor` → *Public* → *Create repository*.
3. *uploading an existing file* anklicken und den **Inhalt** des Ordners `web-app/` hineinziehen (`index.html`, `sw.js`, `manifest.webmanifest`, Ordner `icons`) → *Commit changes*.
4. *Settings* → *Pages* → *Branch: main*, Ordner */ (root)* → *Save*.
5. Nach 1–2 Minuten ist die App erreichbar unter `https://<kontoname>.github.io/help-editor/`. Diesen Link an die Kolleg:innen geben.

Hinweis: Bei GitHub Pages ist die App öffentlich erreichbar. Das ist unkritisch – sie enthält keine Schülerdaten, nur das Programm.

## Veröffentlichen – Variante B: Schul-Webserver

Den Inhalt von `web-app/` in ein Verzeichnis des Schul-Webservers kopieren, z. B. `https://www.unsere-schule.de/help-editor/`. Voraussetzung: **https** (ohne https lässt sich die App nicht installieren und arbeitet nicht offline). Weitere Einstellungen am Server sind nicht nötig.

## Installieren – Anleitung für Kolleg:innen

| Gerät | So geht's |
|---|---|
| Windows / Mac mit **Chrome** oder **Edge** | Link öffnen → auf der Startseite **„⤓ Als App installieren“** klicken (oder Symbol rechts in der Adresszeile). |
| **iPad / iPhone** (Safari) | Link öffnen → **Teilen** → **Zum Home-Bildschirm**. |
| **Mac mit Safari** (ab macOS 14) | Link öffnen → **Ablage** → **Zum Dock hinzufügen**. |
| Firefox | Kann Web-Apps nicht installieren; der Editor läuft dort aber normal im Browser-Tab. |

Auf iPad und in Safari/Firefox wird beim Speichern jedes Mal eine neue `.helpblatt`-Datei heruntergeladen (die Browser erlauben kein Überschreiben). Alles andere funktioniert gleich.

## Neue Version veröffentlichen

1. Änderungen am Editor wie bisher in `HeLP-Editor.html`.
2. Bei GitHub: committen und pushen (siehe „Beta und Freigabe“) – der Rest passiert automatisch.
3. Schul-Webserver: `python3 werkzeuge/web-app-bauen.py` ausführen und den Inhalt von `web-app/` erneut hochladen.

## Ordner im Überblick

| Pfad | Zweck |
|---|---|
| `HeLP-Editor.html` | der Editor als Einzeldatei (funktioniert auch ohne Web-App per Doppelklick) |
| `web-app/` | entsteht beim Bauen – bei eigenem Webserver **das wird hochgeladen** |
| `werkzeuge/` | Bauskripte, Manifest und App-Symbole (`werkzeuge/web/`), eingebettete Formelschrift (KaTeX) |
| `help-arbeitsblatt/`, `help-arbeitsblatt.zip` | Claude-Skill für Arbeitsblätter |
| `help-plan-json/`, `help-plan-json.zip` | Claude-Skill für HeLP-Pläne |
| `tests/` | Testblätter – nicht verteilen |
