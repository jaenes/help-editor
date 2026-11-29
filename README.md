# HeLP-Editor

Arbeitsblätter im HeLP-Stil anpassen und druckfertig als A4-PDF ausgeben – offline, im Browser oder als installierte App. Dazu ein Skill, mit dem Claude HeLP-Arbeitsblätter für den Editor erstellt.

## Für Kolleginnen und Kollegen

**Editor öffnen:** **https://jaenes.github.io/help-editor/**

1. Link in **Chrome** oder **Edge** öffnen → oben rechts **„⤓ Als App installieren“**.
   iPad/iPhone: Safari → **Teilen** → **Zum Home-Bildschirm**. Mac mit Safari: **Ablage** → **Zum Dock hinzufügen**.
2. Der Editor läuft danach auch ohne Internet und aktualisiert sich selbst.
3. **Claude-Skill:** Auf der Startseite des Editors **„✦ Claude-Skill herunterladen“** und die ZIP-Datei in Claude unter *Einstellungen → Fähigkeiten → Skills* hochladen. Danach Claude z. B. bitten: „Erstelle ein HeLP-Arbeitsblatt zu Prozentrechnung, LA 2, mit Lösung“ – die Antwort im Editor über *Datei öffnen* bzw. *Aus Claude einfügen* laden.

**Wünsche und Fehler:** im Editor auf **💡** (bzw. „💡 Wunsch / Fehler“ auf der Startseite) klicken. Die Meldung landet hier unter [Issues](https://github.com/jaenes/help-editor/issues) – mit GitHub-Konto direkt, sonst per *Text kopieren* (bzw. E-Mail, falls eingerichtet).

Arbeitsblätter werden als `.helpblatt`-Dateien gespeichert und lassen sich weitergeben. Alles bleibt auf dem eigenen Gerät; die Seite liefert nur das Programm aus.

Ausführliche Bedienung: [LIESMICH.md](LIESMICH.md)

## Für die Pflege

| Ordner / Datei | Inhalt |
|---|---|
| `HeLP-Editor.html` | der Editor (eine Datei, funktioniert auch per Doppelklick) |
| `web-app/` | die veröffentlichte App – wird bei jeder Änderung automatisch auf GitHub Pages ausgeliefert |
| `help-arbeitsblatt/`, `help-arbeitsblatt.zip` | der Claude-Skill |
| `werkzeuge/` | Bauskripte, Logo, App-Symbole, KaTeX |

E-Mail-Adresse für Meldungen ohne GitHub-Konto festlegen (steht danach öffentlich in der App):

```bash
python3 werkzeuge/feedback-adresse.py name@beispiel.de
```

Neue Version veröffentlichen:

```bash
python3 werkzeuge/web-app-bauen.py
git add -A && git commit -m "Neue Version" && git push
```

Formelsatz: [KaTeX](https://katex.org) (MIT-Lizenz), eingebettet in `HeLP-Editor.html`.
