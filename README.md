# HeLP Desk

Arbeitsblätter und tabellarische HeLP-Pläne im HeLP-Stil anpassen und druckfertig als PDF ausgeben – offline, im Browser oder als installierte App. Dazu Skills, mit denen Claude HeLP-Arbeitsblätter und HeLP-Pläne für den Editor erstellt.

## Für Kolleginnen und Kollegen

**Editor öffnen:** **https://jaenes.github.io/help-editor/**

**Beta (neue Funktionen zum Testen):** https://jaenes.github.io/help-editor/beta/ – eigenes App-Symbol mit BETA-Band, eigener Speicher. Blätter aus der normalen Version lassen sich dort mit einem Klick übernehmen.

1. Link in **Chrome** oder **Edge** öffnen → oben rechts **„⤓ Als App installieren“**.
   iPad/iPhone: Safari → **Teilen** → **Zum Home-Bildschirm**. Mac mit Safari: **Ablage** → **Zum Dock hinzufügen**.
2. Der Editor läuft danach auch ohne Internet und aktualisiert sich selbst.
3. **Claude-Skill:** Auf der Startseite des Editors **„✦ Claude-Skill herunterladen“** und die ZIP-Datei in Claude unter *Einstellungen → Fähigkeiten → Skills* hochladen. Danach Claude z. B. bitten: „Erstelle ein HeLP-Arbeitsblatt zu Prozentrechnung, LA 2, mit Lösung“ – die Antwort im Editor über *Datei öffnen* bzw. *Aus Claude einfügen* laden.

**Wünsche und Fehler:** im Editor auf **💡** (bzw. „💡 Wunsch / Fehler“ auf der Startseite) klicken. Die Meldung landet hier unter [Issues](https://github.com/jaenes/help-editor/issues) – mit GitHub-Konto direkt, sonst per *Text kopieren* (bzw. E-Mail, falls eingerichtet).

**HeLP-Pläne:** Auf dem Schreibtisch „Neuer HeLP-Plan“ oder „Plan aus KI einfügen“. Pläne aus Claude (Skill `help-plan-json`), ChatGPT oder Gemini kommen als JSON im Format `help-plan/1`; der Editor prüft sie, zeigt sie als HeLP-Tabelle und legt sie als Entwurf an. Zu jeder Lernaufgabe lässt sich direkt das passende Arbeitsblatt erstellen.

Arbeitsblätter werden als `.helpblatt`-Dateien, Pläne als `.helpplan`-Dateien gespeichert und lassen sich weitergeben. Alles bleibt auf dem eigenen Gerät; die Seite liefert nur das Programm aus.

Ausführliche Bedienung: [LIESMICH.md](LIESMICH.md)

## Für die Pflege

| Ordner / Datei | Inhalt |
|---|---|
| `HeLP-Editor.html` | der Editor (eine Datei, funktioniert auch per Doppelklick) |
| `HeLP-Manager.html` | HeLP Manager: Lernprofis erfassen, Ausweise drucken und ausgeben, Blacklist – siehe [MANAGER.md](MANAGER.md) |
| `help-arbeitsblatt/`, `help-arbeitsblatt.zip` | Claude-Skill für Arbeitsblätter |
| `help-plan-json/`, `help-plan-json.zip` | Claude-Skill für HeLP-Pläne (Format `help-plan/1`) |
| `werkzeuge/` | Bauskripte, Logo, App-Symbole, KaTeX |

E-Mail-Adresse für Meldungen ohne GitHub-Konto festlegen (steht danach öffentlich in der App):

```bash
python3 werkzeuge/feedback-adresse.py name@beispiel.de
```

Entwickelt wird auf dem Branch **`beta`**, die Live-Version kommt aus **`main`**. GitHub baut bei jedem Push beide Versionen und veröffentlicht sie (Live unter `/`, Beta unter `/beta/`). Ablauf siehe [WEB-APP.md](WEB-APP.md#beta-und-freigabe).

Formelsatz: [KaTeX](https://katex.org) (MIT-Lizenz), eingebettet in `HeLP-Editor.html`.
