---
name: help-plan-json
description: Wandelt einen HeLP-Plan (Lernplan mit Lernaufgaben, Vertiefungen, Sozialform, Ressourcen, Arbeitszeit) in das Importformat help-plan/1 um und prüft ihn. Einziges Ergebnis ist das JSON, keine PDF- oder Word-Datei. Nutzen, wenn ein HeLP-Plan (auch ein alter Plan als PDF, Word oder Text) als JSON exportiert, aktualisiert, validiert oder in HeLP Desk importiert werden soll.
---

# HeLP-Plan → JSON (`help-plan/1`)

Dieser Skill macht aus einem HeLP-Plan eine importierbare JSON-Datei und prüft sie mit denselben Regeln wie die HeLP-App. Er erfindet keine Inhalte: Was fehlt, wird erfragt.

**Einziges Ergebnis ist das JSON.** Keine PDF-, Word- oder HTML-Dateien, keine Arbeitsblätter, keine neu gestaltete Fassung des Plans erstellen, auch nicht zusätzlich oder als Service. Das gilt auch, wenn der Plan als PDF oder Word-Datei kommt: Die Datei ist nur die Quelle zum Auslesen. Das Layout und den PDF-Druck macht HeLP Desk. Ausnahme: Die Lehrkraft bittet ausdrücklich um eine andere Datei.

## Dateien

- `references/help-plan-1.schema.json` – verbindliches JSON-Schema
- `references/HeLP_JSON-Prompt.txt` – Ablauf Prüfen → Klären → Ausgeben (Quelle der Feldregeln)
- `references/HeLP_KI-Wording.txt` – HeLP-Begriffe und Aufbauregeln
- `scripts/validate_and_render.py` – Schema- und Fachprüfung, Textvorschau, optional HTML-Vorschau

## Ablauf

1. **Plan lesen.** Quelle ist der Plan im Gespräch, eine Datei (PDF, docx, Markdown, Tabelle) oder ein vorhandenes JSON.
2. **Prüfen** gegen die Checkliste in `references/HeLP_JSON-Prompt.txt` (Phase 1). Ergebnis als ✔ / ✖ / ⚠ ausgeben und immer mit diesem Hinweis abschließen:
   „ℹ Kompetenzcodes werden nicht exportiert. Setze sie nach dem Import in der App manuell gemäß Handlungskompetenzraster.“
3. **Klären** (Phase 2): höchstens 5 nummerierte Fragen auf einmal, jeweils mit konkretem Vorschlag. ⚠-Punkte zur HeLP-Qualität sind Hinweise, keine Blocker — die Lehrkraft entscheidet.
4. **JSON schreiben** nach den Feldregeln (Phase 3). Kernregeln:
   - Kein HTML, kein Markdown in Werten; keine Zeilenumbrüche; Anführungszeichen nur „ “; keine Emojis
   - `titel` ohne Nummer, höchstens 95 Zeichen (Teams-Aufgabentitel: max. 100 mit Nummer); `nummer` nur zur Orientierung; `reihenfolge` = Nummer der Hauptaufgabe
   - `vertiefungsstufe` 0/1/2, pro Lernaufgabe höchstens eine Vertiefung je Stufe
   - `operator` = nur das Operator-Wort, `text` = Rest des Auftrags
   - Übungs-Apps und Lernplattformen (Bettermarks, Duolingo, Anton, HeLP Yourself …) sind Ressourcen vom Typ `Übungs-App`, nicht `Online-Recherche`: `titel` = Name der App, `ort` = Thema in der App oder `null`
   - `kompetenzcodes` immer `[]`
   - leere optionale Felder als `null`
5. **Validieren:** `python3 scripts/validate_and_render.py plan.json`
   Bei ✖ korrigieren oder nachfragen, nie still ändern.
6. **Ausgeben:** nur das JSON (als .json-Datei oder Codeblock). Die HTML-Vorschau (`--html vorschau.html`) nur auf ausdrücklichen Wunsch.
7. **Weiter im HeLP Desk:** Die Lehrkraft fügt das JSON im HeLP Desk über „Plan aus KI einfügen“ ein (oder öffnet die .json-Datei). Der Editor prüft es mit denselben Regeln und legt den Plan als Entwurf auf den Schreibtisch. Ist der Plan dort schon geöffnet, aktualisiert „✦ Aus KI einfügen“ ihn; Arbeitsblätter, Links und Kompetenzcodes bleiben dabei erhalten. Weise am Ende darauf hin.

## Darstellungsregeln (für jede Vorschau / Neuimplementierung)

Die Render-Logik in `scripts/validate_and_render.py` (`transform`, `beschreibung_html`, `ressourcen_html`, `arbeitszeit`) ist die Referenz:

| Element | Regel |
|---|---|
| Anzeige-Nummer | `reihenfolge.` bei Basis, `reihenfolge.stufe` bei Vertiefung (1. / 1.1 / 1.2) |
| Beschreibung | optional `🖊 INPUT: …<br><br>`, dann Aufträge `<b>Operator</b> text (Sozialform)` getrennt durch `<br><br>`, optional `<br><br><i>Profi-Variante: …</i>`; `& < >` im Auftragstext escapen |
| Ressourcen | `Emoji Typ „Titel“ Ort`, getrennt durch `<br>`; 📝 Arbeitsblatt · 📄 Infotext · 🎬 Video · 🎙 Podcast · 📶 Online-Recherche · 📱 Übungs-App (ohne Standardort) |
| Arbeitszeit | `erarbeitung/konsolidierung`, mit Input `input/erarbeitung/konsolidierung` |
| Stufe | B / V1 / V2 · Aufgabentyp Basis / Vertiefung 1 / Vertiefung 2 · Farbe grün `rgb(0,200,0)` / blau `rgb(0,120,255)` / pink `#FE0176` |
| Sortierung | nach `reihenfolge`, dann `vertiefungsstufe` |

## Was dieser Skill nicht tut

- Keine PDFs, Word-Dateien, HTML-Seiten oder Arbeitsblätter erzeugen (siehe oben)
- Keine Kompetenzcodes vergeben
- Keine Fakten, Paragraphen oder Zahlen ergänzen; Unsicheres als [prüfen] markieren
- Keinen Plan didaktisch umbauen, ohne dass die Lehrkraft zustimmt
