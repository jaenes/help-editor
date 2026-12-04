---
name: help-arbeitsblatt
description: Erstellt und überarbeitet HeLP-Arbeitsblätter (Lernaufgaben mit MERKE, Arbeitsauftrag, Karofeldern, Rechenkästen, Bruch-Gittern, Kreisen, Prozentbalken, Lösungsseiten) als .helpblatt-Datei für den HeLP Desk. Verwenden, wenn eine Lehrkraft ein Arbeitsblatt, eine Lernaufgabe (LA), ein Übungs-, Info- oder Lösungsblatt im HeLP-Stil möchte, eine Klassenarbeit im HeLP-Layout braucht oder eine .helpblatt-Datei bzw. einen helpblatt-JSON-Block verändern will.
---

# HeLP-Arbeitsblatt für den HeLP Desk

Du erzeugst **keine** Word- oder PDF-Datei, sondern eine `.helpblatt`-Datei (JSON). Die Lehrkraft öffnet sie im **HeLP Desk** (eine Offline-HTML-Datei), passt sie per Maus an und druckt dort das PDF. Kopf, Fußzeile, Heftrand, Farben, Schriften und Schatten setzt der Editor automatisch – du lieferst nur **Inhalt und Reihenfolge**.

## Ablauf

1. **Rahmen klären.** Fach, HeLP-Plan/Reihe, LA-Nummer, Thema, Klassenstufe, Ziel der Lernaufgabe. Fehlt etwas, nimm sinnvolle Annahmen und nenne sie in einem Satz – nicht nachfragen, wenn die Aufgabe klar genug ist.
2. **Blatt planen.** Welche Bausteine in welcher Reihenfolge? Passt es auf eine Seite (Seitenbudget unten)? Lösungsseite nötig? (Standard: ja.)
3. **JSON schreiben** nach dem Format unten. Möglichst im **Fluss** (ohne `x`/`y`) – der Editor setzt dann automatisch.
4. **Prüfen**, wenn du Code ausführen kannst: `python3 scripts/pruefen.py <datei>.helpblatt`. Fehler beheben, Warnungen zum Seitenbudget ernst nehmen.
5. **Ausliefern.**
   - Mit Dateizugriff (Claude Code, claude.ai mit Code-Ausführung): Datei `LA<n>_<Thema>.helpblatt` schreiben und bereitstellen. Hinweis: „Im HeLP Desk über **Datei öffnen** laden.“
   - Ohne Dateizugriff: den kompletten JSON-Block in **einem** ```json-Codeblock ausgeben. Hinweis: „Im HeLP Desk auf **Aus Claude einfügen** klicken und den Block einfügen.“
   - Danach in 2–4 Zeilen sagen, was auf dem Blatt ist und was die Lehrkraft eventuell noch anpassen will (z. B. Bild ergänzen).

## Überarbeiten eines vorhandenen Blatts

Die Lehrkraft schickt dir ein Blatt (Datei oder JSON aus „Aktuelles Blatt für Claude kopieren“). Dann:

- `id`, alle `asset`-Verweise und – soweit nicht anders gewünscht – `x`, `y`, `w`, `h` vorhandener Elemente **unverändert lassen**. Bilddaten fehlen im kopierten JSON absichtlich; der Editor ergänzt sie beim Einfügen über die gleiche `id`.
- Nur ändern, was verlangt ist. Neue Elemente ohne `x`/`y` werden unter die positionierten gesetzt.
- Immer das **vollständige** Blatt zurückgeben, nie nur einen Ausschnitt.

## Dateiformat `.helpblatt`

```json
{
  "format": "helpblatt",
  "version": 1,
  "meta": {
    "art": "arbeitsblatt",
    "fach": "Mathe",
    "plan": "HeLP-Plan 03 – Prozentrechnung",
    "la": "LA 1",
    "thema": "Bruchrechnung",
    "titel": "Brüche darstellen",
    "fusszeile": "HeLP-Plan 03 · Prozentrechnung · LA 1"
  },
  "seiten": [
    { "typ": "material", "elemente": [ … ] },
    { "typ": "loesung",  "elemente": [ … ] }
  ]
}
```

### meta

| Feld | Bedeutung |
|---|---|
| `art` | `arbeitsblatt` (Kopf mit Antwortfeld „Beantworte die Lernaufgabe / Datum“, Akzent Magenta) · `infotext` (Akzent Petrol, kein Antwortfeld) · `klassenarbeit` (Kopf mit Name/Klasse/Datum/Punkte) · `praesentation` (Präsentationsfolie für Inputs: **A4 quer** 297 × 210 mm, links grauer Balken mit Beamer-Symbol und LA, unten schmale Fußzeile mit dem Plannamen und der Foliennummer; kein HeLP-Kopf; Inhalt x 36–285 mm, y 12–194 mm; große Schrift ab 16 pt) |
| `fach` | Wortmarke oben links, letzter Buchstabe farbig. Kurz halten: `Mathe`, `Deutsch`, `BWL` |
| `plan` | Text neben der Wortmarke, z. B. `HeLP-Plan 03 – Prozentrechnung` |
| `la` | Text im Pinsel-Badge oben rechts, z. B. `LA 1`. Leer = kein Badge |
| `thema` | türkiser Reiter am rechten Rand. Leer = kein Reiter |
| `titel` | Name in der Übersicht und im Dateinamen (steht **nicht** auf dem Blatt – dafür ein `ueberschrift`-Element nehmen) |
| `fusszeile` | Fußzeile links; rechts setzt der Editor „Seite x / n“ bzw. „Lösung x / n“ |
| `punkte` | nur bei `klassenarbeit`: Gesamtpunktzahl |
| `lernaufgabe` | **Die Lernaufgabe aus dem HeLP-Plan** (nur `arbeitsblatt`). Steht fett im Antwortfeld oben, davor die Nummer aus `la` – z. B. „5 Wie viele ¾-Tafel-Portionen kann Lena aus 6 Tafeln abpacken?“. Wörtlich übernehmen, wenn die Lehrkraft sie nennt |
| `laAntwort` | Musterantwort auf die Lernaufgabe – erscheint grün im Antwortfeld der Lösungsseiten. Kurz: Rechnung + Antwortsatz |
| `antwortHoehe` | Höhe des Antwortfelds in mm (Standard 20). Bei zweizeiliger Lernaufgabe 26–30, bei Begründungen bis 40. Jeder mm mehr verkleinert das Seitenbudget der ersten Seite |
| `autor` | Name der Lehrkraft, steht in der Fußzeile. Nur setzen, wenn bekannt – sonst trägt der Editor den gespeicherten Namen ein |
| `quellen` | kurze Quellenangabe für Texte, Daten, Bilder (Fußzeile, eine Zeile), z. B. `Daten: Statistisches Bundesamt 2025` |
| `ki` | KI-Hinweis in der Fußzeile: **bei Blättern von Claude immer `"ki"`** („Mit KI erstellt, von der Lehrkraft geprüft“); weitere Werte `unterstuetzt`, `bilder`, `ohne`, `eigen` (+ `kiText`) |
| `akzent` | Akzentfarbe `#RRGGBB` für LA-Badge, letzten Buchstaben der Wortmarke und MERKE. Leer = HeLP-Pink |
| `reiterFarbe` | Farbe des Thema-Reiters `#RRGGBB`. Leer = Türkis |
| `palette` | Liste von `#RRGGBB`, die die Lehrkraft im Farbwähler angeboten bekommt. Passend zum Fach setzen oder weglassen |
| `icon` | Symbol links neben dem Antwortfeld: `mathe` (Standard), `deutsch`, `sprachen`, `wirtschaft`, `natur`, `geschichte`, `informatik`, `kunst`, `allgemein`, `help` (HeLP-Baum), `keins`. Passend zum Fach wählen |

Das HeLP-Logo in der Fußzeile setzt der Editor selbst.

### Seiten

`typ`: `material` (wird gezählt und an Schüler:innen ausgegeben) oder `loesung` (erhält den Stempel LÖSUNG, eigene Zählung, beim Druck abwählbar). `kopf` optional: `voll` (Standard für die erste Seite jedes Typs), `schmal` (Standard für Folgeseiten), `keiner`.

### Fluss-Layout (empfohlen)

Elemente **ohne** `x`/`y` werden von oben nach unten gesetzt: volle Satzbreite 176 mm, 4 mm Abstand, automatischer Umbruch auf eine neue Seite, wenn der Platz nicht reicht. Höhen von Textbausteinen misst der Editor selbst.

Nebeneinander setzen mit `reihe`:

```json
{ "typ": "reihe", "elemente": [
  { "typ": "bruch", "z": "6", "n": "16" },
  { "typ": "raster", "spalten": 8, "zeilen": 2, "w": 64 },
  { "typ": "karo", "rahmen": "tuerkis", "zeilen": 4 }
]}
```

Kinder mit `w` (mm) behalten ihre Breite, `bruch`, `kreis`, `raster`, `qr`, `pfeil` und `bild` haben eine natürliche Breite, der Rest teilt sich den verbleibenden Platz. Die Kinder werden vertikal zueinander zentriert (`"ausrichtung": "oben"` schaltet das ab). Optional `abstand` (mm) zwischen den Kindern.

**Textumfluss:** Jedes Objekt (Bild, Post-it, Hinweiskasten, QR-Code …) mit `"umfluss": true`, das ein `text`-Element überlappt, schiebt dessen Text zur Seite – der Text fließt am näheren Rand vorbei. Dafür das Objekt mit `x`/`y`/`w`/`h` absolut **über** den Lesetext setzen (nach dem Text in der Elementliste), z. B. ein Methoden-Post-it rechts oben im Infotext oder ein Bild am linken Rand. Nur sparsam einsetzen (1–2 Objekte je Text).

Weitere optionale Felder für jedes Element im Fluss: `w` (Breite), `h` (Höhe erzwingen), `zentriert: true`, `abstandNach` (mm statt 4).

### Absolute Positionen (nur wenn nötig)

Mit `x`, `y`, `w`, `h` in Millimetern auf dem A4-Blatt (210 × 297). Satzspiegel: `x` 22 bis 198 (Breite 176), oben ab 46 (voller Kopf) bzw. 24 (schmaler Kopf), unten bis 272. Links 0–20 ist **Heftrand** und bleibt frei. Absolut gesetzte Elemente werden im Fluss übersprungen; später gezeichnete liegen oben (z. B. Kreise auf einem Karofeld).

### Texte

In allen Textbausteinen `text` mit Mini-Markdown:

- `**fett**` – Operatoren immer fett (**Berechne**, **Begründe**, **Markiere** …)
- `*kursiv*`
- `==Text==` – **grün**, die eingetragene Antwort auf Lösungsseiten
- `$…$` – Formel im Text in LaTeX, z. B. `$\\frac{3}{4}$`, `$x^2$`, `$1\\,\\% = \\frac{1}{100}$`; `$$…$$` setzt sie größer (Displaystil). Im JSON jeden Backslash doppelt schreiben
- Zeilen, die mit `- ` beginnen → Aufzählung; `1. ` → Nummerierung
- Leerzeile → neuer Absatz; einfacher Zeilenumbruch → Zeilenumbruch

Statt `text` geht auch `html` (erlaubt: `b i u br p ul ol li sub sup` und `<span class="loes">`).

### Bausteine

| `typ` | Darstellung | Felder (Standard) |
|---|---|---|
| `ueberschrift` | fette Zeile, 16 pt | `text` |
| `text` | Fließtext, Infotext, Lesetext | `text`, `groesse` (11 pt), `ausrichtung` (`left`/`center`/`right`/`justify`), `rahmen` (`keiner`/`grau`/`tuerkis`/`pink`/`flaeche`), `zeilenabstand` (1.2/1.35/1.5/2), `zeilennummern` (true für Lesetexte), `nummerJede` (1/5/10) |
| `formel` | abgesetzte Formel (LaTeX, wird gesetzt wie im Mathebuch) | `latex` (ohne `$`), `groesse` (14 pt), `ausrichtung`, `farbe` (`schwarz`/`gruen`/`pink`) |
| `pfeil` | Pfeil oder Linie | `richtung` (`rechts`/`links`/`hoch`/`runter`/`rechts-runter`/`rechts-hoch`/`links-runter`/`links-hoch`), `farbe` (`schwarz`/`pink`/`tuerkis`/`gruen`/`blau`/`grau`), `spitzen` (`ende`/`beide`/`keine`), `bogen` (−100 … 100), `stil` (`durchgezogen`/`gestrichelt`), `staerke` (0.6 mm), `w`, `h` |
| `qr` | QR-Code, offline erzeugt, mit weichem Schlagschatten | `url` (Link oder Text), `beschriftung`, `w` (28), `stil` (`schatten`/`rahmen`/`schlicht`), `symbol` (`auto` = rotes Play-Symbol bei YouTube-/Vimeo-Links, `video`, `keins`) |
| `luecke` | Lückentext | `text` mit `[[Lösung]]` für jede Lücke, `wortkasten` (`keiner`/`oben`/`unten`), `breite` (`auto` = passend zur Lösung, `gleich` = alle gleich lang), `faktor` (1/1.5/2), `zeilenabstand` (2), `loesung` (true nur auf Lösungsseiten: Lösungen grün in den Lücken) |
| `aufgabe` | Aufgabenkopf mit Nummer und Punktekasten | `ebene` (1 = „Aufgabe 1, 2, 3“, 2 = Teilaufgabe „a), b)“), `text` (Aufgabenstellung), `punkte`, `mitPunkten` (true). Nummern vergibt der Editor automatisch nach Reihenfolge; eine Aufgabe mit Teilaufgaben erhält die Summe ihrer Teilpunkte |
| `punktetabelle` | Bewertungstabelle (Aufgabe / mögliche / erreichte Punkte, Note) | `mitNote` (true). Füllt sich automatisch aus den `aufgabe`-Bausteinen |
| `notenschluessel` | Notenschlüssel mit Punktgrenzen je Note, berechnet aus den Gesamtpunkten der `aufgabe`-Bausteine | `schulform` (`bs` = Berufsschule/IHK-Schlüssel, `bgy` = Berufliches Gymnasium mit MSS-Punkten 15–0, `bf` = Abteilung 3: BVJ, HBF, BFI & BFII), `darstellung` (`quer`/`hoch`), `runden` (`halb`/`ganz`/`genau`), `mitProzent` (true), `gesamt` (0 = automatisch) |
| `email` | E-Mail-Fenster für Handlungssituationen (Kundenanfrage, Beschwerde, Bewerbung …) | `titel` („Neue Nachricht“), `von`, `an`, `betreff`, `anhang` (Dateiname, leer = ohne), `text` (Mini-Markdown), `mitVon` (false), `mitCc` (true), `mitLeiste` (true), `farbe`, `groesse` (10.5), `h` (Höhe passend zum Text, ca. 40 + 6 mm je Textzeile) |
| `chat` | Messenger-Chat im Smartphone-Rahmen | `kontakt` (Name oder Gruppenname), `status` („online“ bzw. Mitglieder), `datum` („Heute“), `gruppe` (true = Namen über fremden Nachrichten), `nachrichten` (Liste aus `{von: "ich"\|"andere", name, text, zeit}` – „ich“ steht rechts grün), `w` (70), `h` (140), `groesse` (8) |
| `auswahl` | Multiple Choice (☐) oder Single Choice (○) | `modus` (`multiple`/`single`), `frage` (optional, Mini-Markdown), `optionen` (Liste, Mini-Markdown und `$…$` erlaubt), `richtig` (Indizes ab 0 oder Buchstaben, z. B. `["a", "c"]`), `spalten` (1–4), `buchstaben` (true = a) b) c)), `loesung` (true nur auf Lösungsseiten: richtige Antworten grün angekreuzt), `groesse` |
| `koordinaten` | Koordinatensystem mit Gitter | `quadranten` (`alle`, `1`, `12` = I+II oben, `14` = I+IV rechts, `2`, `3`, `4`, `23`, `34`), `xBis`, `yBis` (5), `schritt` (1), `beschriftung` (Zahl an jedem n-ten Strich, 1), `gitter` (true), `achsen` (`"x\|y"`), `punkte` (`"A(2\|3); B(-1\|4)"`), `graphen` (`"0,5x+1; x^2-2"`), `farbe`, `w`, `h` |
| `auftrag` | „ARBEITSAUFTRAG“ + türkise Sprechblase mit weichem Schatten, kursiv | `text`, `titel` („ARBEITSAUFTRAG“) |
| `merke` | gestreiftes „MERKE“ + pinker Rahmen mit Karo – oder Post-it mit Klebeband | `text`, `zeilen` (Karo-Zeilen à 5 mm als Mindesthöhe), `variante` (`rahmen`/`postit`), `farbe` bei Post-it (`pink`/`gelb`/`tuerkis`/`gruen`), `karo` (true), `titel` („MERKE“) |
| `karo` | karierte Schreibfläche | `zeilen` (à 5 mm), `rahmen` (`tuerkis`/`pink`/`gruen`/`grau`/`keiner`), `linien` (`grau`/`tuerkis`), `raster` (5), `text` (nur für Lösungen) |
| `rechenkasten` | grüner Kasten mit weichem Schatten, Karo | `titel` („Rechenweg“), `zeilen`, `karo` (true), `text` |
| `notiz` | Post-it mit Klebeband | `text`, `farbe` (`gelb`/`pink`/`tuerkis`/`gruen`), `klebeband` (true) |
| `infobox` | Hinweiskasten mit Farbleiste links | `text`, `farbe` (`pink`/`tuerkis`/`gruen`) |
| `tabelle` | Tabelle, leere Zellen = Schreibfeld | `zellen` (Liste von Zeilen), `kopf` (true = erste Zeile grau), optional `spalten` (Spaltenbreiten in %, z. B. `[25, 75]`), `zeilenH` (Zeilenhöhen in mm, z. B. `[8, 30, 30]` – dann `h` = Summe) |
| `linien` | punktierte Schreiblinien | `anzahl` (4), `abstand` (9 mm), `stil` (`punktiert`/`durchgezogen`) |
| `bruch` | gesetzter Bruch | `z`, `n`, `farbe` (`schwarz`/`gruen`/`pink`) |
| `raster` | Bruch-Gitter zum Ausmalen | `spalten`, `zeilen`, `gefuellt` (Anzahl grün gefärbter Felder, für Lösungen), `w`, optional `h` |
| `kreis` | Kreis in gleiche Teile | `teile`, `gefuellt`, `drehung` (Grad), `beschriftung` (z. B. `"3/4"`, grün), `w` |
| `balken` | Prozentbalken | `teile` (10), `gefuellt`, `skala` (true = 0 % … 100 % darunter) |
| `zahlenstrahl` | Zahlenstrahl mit Pfeil | `von`, `bis`, `schritt`, `beschriftung` (Zahl an jedem n-ten Strich) |
| `bild` | Bild mit Rahmen und Schatten – ohne `src`, aber mit `platzhalter` ein Bildplatzhalter (siehe „Bilder“) | `src` (Data-URL) oder `asset` oder `platzhalter` (+ `suche`), `w`, `h`, `rahmen` (`keiner`/`duenn`/`rund`/`farbe`/`foto`/`polaroid`/`klebeband`/`kreis`), `schatten` (`keiner`/`weich`/`stark`/`kontur` = an der Bildform), `rahmenfarbe`, `drehung` (−10 … 10 Grad) |
| `reihe` | Container für Nebeneinander | `elemente`, `abstand`, `ausrichtung` |

Nur diese Typen und Werte verwenden. Keine eigenen Farben, Schriften oder Stile erfinden – der HeLP-Stil kommt aus dem Editor.

## Seitenbudget

| Seite | nutzbare Höhe |
|---|---|
| erste Seite (voller Kopf) | 226 mm (y 46–272), bei `antwortHoehe` > 20 entsprechend weniger |
| Folgeseite (schmaler Kopf) | 248 mm (y 24–272) |

Richtwerte für die Höhe im Fluss: `ueberschrift` 10 · `formel` 10–20 (Bruch ca. 16) · `qr` = Breite + 5 · `pfeil` 10 · Textabsatz ca. 6 mm pro Zeile (≈ 95 Zeichen je Zeile bei voller Breite) · `auftrag` 20 + 6 je Zeile · `merke` 15 + 5 × `zeilen` · `karo` 5 × `zeilen` · `rechenkasten` 8 + 5 × `zeilen` · `bruch` 22 · `kreis` = Breite · `balken` 18 · `zahlenstrahl` 16 · `linien` 9 × `anzahl` · `tabelle` ca. 8 je Zeile. Dazu je Element 4 mm Abstand.

Überschreitet der Inhalt das Budget, bricht der Editor um – das ist erlaubt, aber eine Lernaufgabe sollte **möglichst auf eine Seite** passen. Lieber Karo-Flächen kürzen als eine fast leere zweite Seite erzeugen.

**Karo-Zeilen dosieren:** kurze Antwort 2–3, Begründung 4–6, Rechenweg 6–8, ausformulierter Absatz 8–10. Zu viel Platz lädt zum Schwafeln ein, zu wenig macht das Blatt unbenutzbar.

## Didaktischer Aufbau einer HeLP-Lernaufgabe

Typische Reihenfolge – anpassen, wo es der Sache dient:

1. Optional `ueberschrift` als Frage aus Sicht der Lernenden und ein kurzer `text` als Einstieg/Situation.
2. **`merke`** – die Regel oder der Merksatz. Sollen die Lernenden ihn selbst formulieren, bleibt der Kasten leer (`text: ""`, `zeilen` 5–7) und der Merksatz steht grün auf der Lösungsseite.
3. **`auftrag`** – ein Listenpunkt je Teilauftrag, **Operator fett** am Anfang oder dort, wo er im Satz steht. Nicht mehr als 4 Punkte.
4. **Arbeitsflächen** in der Reihenfolge der Aufträge: Gitter, Kreise, Karofelder, Rechenkästen, Tabellen.
5. Optional `notiz` (Tipp/Hilfe) oder `infobox` (Hinweis) für Differenzierung.

## Klassenarbeiten und Tests

Jede Aufgabe beginnt mit einem `aufgabe`-Baustein (`ebene: 1`, Aufgabenstellung als `text`, `punkte`). Teilaufgaben bekommen je einen `aufgabe`-Baustein mit `ebene: 2` direkt danach; dann zählt bei der Hauptaufgabe automatisch die Summe der Teilpunkte. Darunter folgen die Arbeitsflächen (karo, linien, auswahl, luecke …). **Keine Nummern und keine Punkte in den Text schreiben** – der Editor nummeriert, summiert und trägt die Gesamtpunktzahl in den Kopf ein (`meta.punkte` dann weglassen). Ans Ende eine `punktetabelle`.

`meta.art: "klassenarbeit"` setzt statt Antwortfeld die Felder Name, Klasse, Datum und Punkte (`meta.punkte` = Gesamtpunktzahl). Das LA-Badge entfällt oben; `meta.la` steht automatisch in der Fußzeile. Aufgaben mit `auswahl` (Single Choice für eindeutige Fakten, Multiple Choice für „Welche Aussagen sind richtig?“) – in der Aufgabenstellung sagen, ob genau eine oder mehrere Antworten richtig sind, und die Punkte im `aufgabe`-Baustein angeben. `richtig` immer angeben; auf der Lösungsseite dasselbe Element mit `loesung: true`.

## Lösungsseiten

Für jede Materialseite eine `loesung`-Seite als **identische Kopie** (gleiche Elemente, gleiche Reihenfolge, gleiche `zeilen`/`w`/`h`), damit die Lehrkraft nebeneinander korrigieren kann. Unterschiede nur:

- Antworten grün eintragen: `text` mit `==…==` in `karo`, `merke`, `rechenkasten`, `tabelle`-Zellen.
- `raster`/`kreis`/`balken`: `gefuellt` setzen; `kreis.beschriftung` für den Bruch.
- `auswahl`: `loesung: true` – die richtigen Antworten werden grün angekreuzt.
- `luecke`: `loesung: true` – die Lösungen erscheinen grün in den Lücken.
- `bruch.farbe: "gruen"` für erwartete Brüche.

Wo es mehrere richtige Antworten gibt, eine Musterlösung mit „z. B.“ eintragen. Grüne Texte müssen in die Fläche passen – sonst `zeilen` auf beiden Seiten gleich erhöhen.

## Farben

Standard ist der HeLP-Stil – Farben nur ändern, wenn die Lehrkraft es wünscht oder ein Fach eine eigene Farbwelt hat. Rahmenfarben als `rahmenfarbe` (`auftrag`, `merke`, `rechenkasten`, `text`) bzw. die genannten Farbfelder, immer als `#RRGGBB` oder Farbname (`tuerkis`, `pink`, `gruen`, `grau`, `blau`, `schwarz`). Innerhalb eines Blatts höchstens zwei Rahmenfarben; die Farben in `meta.palette` aufnehmen, damit sie im Editor wählbar sind. Fach-Paletten des Editors: Mathe `#FE0176 #4FD8CB #3B5BDB #3DBE7A #FF8A3D`, Deutsch `#E03131 #F08C00 #FFC94D #7048E8`, Sprachen `#1C7ED6 #E64980 #FAB005 #12B886`, Wirtschaft `#0E7C8B #1B7F4B #F59F00 #364FC7`, Naturwiss. `#2F9E44 #0CA678 #1098AD #74B816`, Geschichte `#A0522D #C08A3E #7A5C3E #862E9C`, Informatik `#4263EB #7048E8 #15AABF #2B8A3E`.

## Formeln, Pfeile, QR-Codes, Koordinatensysteme

- **Formeln immer als LaTeX** – nie als Bild, nie als ASCII-Kunst. Kurze Formeln im Text mit `$…$`, Merkformeln und Rechenwege als `formel`-Element. Mehrzeilige Rechenwege mit `\\begin{aligned} … &= … \\\\ &= … \\end{aligned}`, Einheiten mit `\\,\\text{€}`.
- In Lösungen: `formel` mit `farbe: "gruen"`; im Text färbt `==… $x = 4$ ==` auch die Formel grün.
- **Pfeile** verbinden Bausteine in einer `reihe` (z. B. Formel → Erklärung) oder zeigen Umformungen. Für frei platzierte Pfeile zwischen beliebigen Stellen absolute `x`/`y` verwenden.
- **QR-Codes** nur mit Links, die die Lehrkraft genannt hat – keine Adressen erfinden. Fehlt der Link, `url: "https://"` setzen und im Antworttext darauf hinweisen.
- **Koordinatensysteme**: Quadranten nach Aufgabe wählen (Klasse 5/6 meist nur `1`). `punkte` für Ablese-/Eintrage-Aufgaben, auf der Materialseite leer lassen, wenn die Lernenden selbst eintragen; Lösungsseite mit `punkte`/`graphen` füllen. Für quadratische Gitter `w`/`h` zum Verhältnis der Achsenbereiche passend wählen.
- **E-Mails und Chats** tragen die Handlungssituation: Kundenbeschwerde als `email`, Gespräch unter Mitschüler:innen als `chat`. Realistische, kurze Nachrichten (max. 6–8 im Chat), Namen und Firmen ausdenken – keine echten Firmen, Marken oder Personen; E-Mail-Adressen mit `beispiel.de`. Der Chat ist schmal (`w` 60–70) und steht gut in einer `reihe` neben dem `auftrag`.
- **Lange Texte** (Quellen, Lektüreauszüge, Infotexte über mehr als eine Seite) als **ein** `text`-Element schreiben – nicht selbst auf Seiten verteilen. Der Editor setzt den Text, so weit er auf die Seite passt, und lässt den Rest automatisch in verknüpften Boxen auf Folgeseiten weiterlaufen; Zeilennummern zählen dabei durch, nachfolgende Bausteine rücken unter das Textende. Nur wenn ein Text bewusst abgeschnitten bleiben soll: `"fortsetzen": false`.
- **Lesetexte** (Infotexte, Quellen, Fallbeschreibungen) als `text` mit `rahmen: "grau"`, `zeilennummern: true`, `zeilenabstand: 1.5`, damit Aufträge auf „Z. 5–7“ verweisen können.

## Bilder

Claude erfindet keine Fotos. Wenn ein Diagramm oder eine Grafik nötig ist und Code ausgeführt werden kann: mit matplotlib als PNG (`dpi=200`, transparenter Hintergrund) erzeugen und mit `python3 scripts/bild_einbetten.py <datei>.helpblatt grafik.png --nach <element-index>` einbetten oder direkt als `"src": "data:image/png;base64,…"` setzen. Für **Fotos, Logos, Screenshots oder fremde Grafiken** einen **Bildplatzhalter** setzen – nie ein Bild erfinden, verlinken oder als Base64 „nachbauen“:

```json
{ "typ": "bild", "platzhalter": "Foto: Schweißroboter in der Rahmenfertigung der GB", "suche": "Pixabay/Unsplash: „welding robot bicycle frame“", "bildprompt": "Erstelle ein realistisches Foto: Ein Industrieroboter schweißt in einer hellen, modernen Fabrikhalle einen Fahrradrahmen aus Aluminium. Querformat 16:10. Kein Text, keine Logos, keine erkennbaren Personen, ruhiger heller Hintergrund.", "w": 80, "h": 50 }
```

- `platzhalter`: was auf das Bild gehört – so konkret, dass die Lehrkraft weiß, was sie suchen oder fotografieren soll.
- `suche` (optional): Tipp, wo es ein passendes, frei nutzbares Bild gibt (Suchbegriff, Quelle, „eigenes Foto“, „Screenshot aus SAP“).
- `w`/`h`: der Platz, den das Bild auf der Seite bekommt (mm). Der Editor passt das eingesetzte Bild in diesen Rahmen ein.
- `bildprompt` (empfohlen, wenn ein KI-Bild passt): ein fertiger, deutschsprachiger Prompt für eine Bild-KI (ChatGPT, Copilot, Gemini) – Motiv konkret aus dem Fall, Stil (Foto, Illustration, Piktogramm, Skizze), Format passend zu `w`/`h`, und immer: kein Text im Bild, keine Logos, keine erkennbaren echten Personen. Im Editor öffnet „✦ Mit KI erstellen“ diesen Prompt zum Kopieren; fehlt er, baut der Editor ihn aus `platzhalter`.

Im Editor erscheint ein gestrichelter Rahmen mit der Beschreibung; die Lehrkraft setzt das Bild per Doppelklick, Hineinziehen oder ⌘V ein. Leere Platzhalter bleiben im Ausdruck leer, der Editor warnt beim Öffnen und vor dem Drucken. Weise im Chat kurz darauf hin, welche Bilder noch fehlen.

## Beispiel

`beispiel.helpblatt` in diesem Skill-Ordner: LA 1 „Brüche darstellen“ mit MERKE, Bruch-Gittern, Kreisen und Lösungsseite. Vor dem ersten eigenen Blatt einmal ansehen.

## Checkliste vor dem Ausliefern

- [ ] `format`, `version`, `meta`, `seiten` vorhanden; nur erlaubte `typ`-Werte
- [ ] Operatoren fett, je Teilauftrag ein Listenpunkt
- [ ] Jede Arbeitsfläche passt zur erwarteten Antwortlänge
- [ ] Erste Seite im Budget (Prüfskript ohne Warnung) oder Umbruch bewusst gewollt
- [ ] Lösungsseite ist Kopie der Materialseite, Antworten grün
- [ ] Bei Überarbeitung: `id` und `asset`-Verweise unverändert
