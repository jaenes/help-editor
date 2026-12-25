# HeLP Desk + Claude-Skill

## Was ist drin

| Datei | Zweck |
|---|---|
| `HeLP-Editor.html` | Der Editor. Eine einzige Datei, läuft offline im Browser (Chrome/Edge empfohlen). Doppelklick genügt. |
| `help-arbeitsblatt.zip` | Der Claude-Skill zum Hochladen in Claude. |
| `help-arbeitsblatt/` | Derselbe Skill entpackt (für Claude Code: nach `~/.claude/skills/` kopieren). |

## Arbeitsablauf

1. **In Claude:** „Erstelle ein HeLP-Arbeitsblatt zu … (LA 2, Klasse 7, mit Lösung)“.
   Claude liefert eine `.helpblatt`-Datei oder einen JSON-Block.
2. **Im Editor:** *Datei öffnen* bzw. *Aus Claude einfügen*. Das Blatt wird automatisch gesetzt.
3. **Anpassen:** Boxen ziehen und skalieren, Doppelklick zum Bearbeiten von Text, Bilder per Drag & Drop oder ⌘V.
4. **Speichern** (⌘S) als `.helpblatt`. Die Datei enthält alles und lässt sich weitergeben.
5. **PDF / Drucken:** mit oder ohne Lösung. Im Druckdialog: Ränder *Keine*, Skalierung *100 %*, Hintergrundgrafiken *an*.

Zum Überarbeiten durch Claude: im Editor unter **?** auf *Aktuelles Blatt für Claude kopieren* klicken, in den Chat einfügen und dazuschreiben, was sich ändern soll. Danach die Antwort wieder über *Aus Claude einfügen* laden. Bilder bleiben erhalten.

Ohne installierten Skill: unter **?** auf *Format für Claude kopieren* klicken und den Text in einen beliebigen Claude-Chat einfügen.

## Schreibtisch: Stapel, Pläne, Blätter

Die Startseite heißt **Schreibtisch** (oben im Editor: „🗂 Schreibtisch“).

- **Stapel** links, z. B. ein Fach oder eine Schulform: „+ Neuer Stapel“, ✎ umbenennen, ✕ auflösen (die Blätter kommen dann nach „Unsortiert“, gelöscht wird nichts).
- **Pläne:** Im Stapel sind die Blätter automatisch nach ihrem HeLP-Plan gruppiert. Pro Plan: „+ Blatt“ legt ein neues Blatt mit diesem Plan an, „✎ Umbenennen“ benennt den Plan bei allen Blättern um.
- **Einsortieren:** Blatt-Karte links auf einen Stapel ziehen oder unten auf der Karte den Stapel auswählen. Neue Blätter landen automatisch im gerade geöffneten Stapel.
- **Suchen:** Suchfeld über den Plänen durchsucht Titel, Plan, LA, Fach und Lernaufgabe.
- Stapel und Zuordnung gelten für dich persönlich in diesem Browser; in den .helpblatt-Dateien stehen sie nicht.

## Bilder und Bildplatzhalter

Bilder, die du im Editor einfügst, stecken in der `.helpblatt`-Datei mit drin – beim Weitergeben gehen sie nicht verloren.

Blätter aus Claude (oder einer anderen KI) können keine echten Fotos enthalten. Stattdessen reserviert die KI einen **Bildplatzhalter**: einen gestrichelten Rahmen in passender Größe mit der Beschreibung, was hingehört, und oft einem Tipp, wo es ein frei nutzbares Bild gibt. Füllen:

- **Doppelklick** auf den Rahmen → Bild auswählen, oder
- Bilddatei auf den Rahmen **ziehen**, oder
- Rahmen anklicken und ein kopiertes Bild mit **⌘V / Strg+V** einfügen.

**Mit KI erstellen:** „✦ Mit KI erstellen“ im Platzhalter (oder rechts „Bild mit KI erstellen …“) öffnet einen fertigen Prompt für ChatGPT, Copilot oder Gemini – Stil wählbar (Foto, Illustration, Piktogramm, Skizze, Comic), Format passend zum Rahmen. Prompt kopieren, Bild erzeugen lassen, herunterladen und auf den Rahmen ziehen. Die Fußzeile zeigt dann „Bilder mit KI erzeugt“.

Das Bild wird in den Rahmen eingepasst. Beim Öffnen und vor dem Drucken erinnert der Editor an leere Platzhalter; im Ausdruck bleiben sie leer. Eigene Platzhalter (z. B. für Vorlagen) gibt es als Baustein „Bildplatzhalter“.

## Sicherung

Blätter, Pläne, PDFs und Stapel liegen **nur im Browser dieses Geräts**. „Browserdaten löschen“, ein neuer Rechner oder eine Deinstallation mit Datenlöschung lassen sie verschwinden.

- **💾 Sicherung** (oben auf dem Schreibtisch oder links unter den Stapeln): **Jetzt sichern** schreibt alles – Blätter, Pläne, PDFs, Stapel mit Farben, Vorgaben – in **eine** Datei `HeLP-Desk-Sicherung_<Datum>.helpdesk`. Am besten in OneDrive oder Teams ablegen.
- **Wiederherstellen:** im Sicherungs-Dialog, über „Datei öffnen“ oder Datei auf den Schreibtisch ziehen. *Zusammenführen* ergänzt Fehlendes (die neuere Fassung gewinnt, nichts wird gelöscht), *Ersetzen* setzt den Schreibtisch auf den Stand der Sicherung zurück. So kommt auch alles auf einen anderen Rechner.
- **Erinnerung:** Ist die letzte Sicherung 14 Tage her und hat sich seitdem etwas geändert, erscheint ein gelber Hinweis.
- Beim Start bittet HeLP Desk den Browser um **dauerhaften Speicher**, damit er die Daten nicht von selbst verwirft (z. B. bei vollem Speicher). Installierte Apps bekommen ihn in der Regel automatisch.

## Präsentationsfolien und PDFs

- **Präsentationsfolie:** Beim neuen Blatt als Materialart „Präsentationsfolie (quer, für Inputs)“ wählen. Die Folie ist A4 quer, links steht ein grauer Balken mit Beamer-Symbol und der LA, unten eine schmale Fußzeile mit dem Plannamen und der Foliennummer (beides per Doppelklick änderbar). Weitere Folien mit „+ Folie“ über der Folie oder im Reiter „Seiten“. Alle Bausteine funktionieren wie auf dem Arbeitsblatt; gedruckt bzw. als PDF quer.
- **PDFs:** Über „Datei öffnen“, durch Ziehen auf den Schreibtisch oder mit „+ PDF“ an einer Mappe. PDFs liegen wie Blätter auf Stapeln und in Plänen, lassen sich zuordnen, ansehen und herunterladen. Im Plan kann jede Ressource mit einer PDF verknüpft werden („📎 PDF verknüpfen …“); in der Plantabelle öffnet ein Klick darauf die PDF.

## HeLP-Pläne

Ein HeLP-Plan ist die tabellarische Übersicht einer Einheit: Plankopf (Planname · Fach · Kurs · Zeitraum · Schuljahr), übergeordnete Lernsituation und die Tabelle *Lernaufgabe | Beschreibung | Sozialform | Ressourcen | Arbeitszeit* mit Basis (grün), Vertiefung 1 (blau) und Vertiefung 2 (pink).

- **Neuer HeLP-Plan** auf dem Schreibtisch legt einen leeren Plan an. Auf eine Zeile klicken → rechts bearbeiten (Titel, Sozialform, Input, Aufträge mit Operator, Profi-Variante, Ressourcen, Arbeitszeit, Konsolidierungsfrage). „+ Vertiefung“, ↑/↓ und Löschen ordnen die Lernaufgaben; die Nummern ergeben sich von selbst.
- **Plan aus KI einfügen:** JSON im Format `help-plan/1` einfügen → **Prüfen** → **Importieren**. Der Plan wird immer als *Entwurf* angelegt; Kompetenzcodes vergibt die KI nie – die setzt du danach selbst aus dem Raster.
  - Claude: Skill `help-plan-json` (Download im Import-Dialog) installieren.
  - ChatGPT/Gemini: im Import-Dialog „Begriffe & Regeln kopieren“ als erste Nachricht einfügen, am Ende „JSON-Prompt kopieren“.
- **Offenen Plan mit der KI überarbeiten:** Im Plan oben **✦ Aus KI einfügen** → *Aktuellen Plan für die KI kopieren*, in den Chat einfügen und die Änderungswünsche dazuschreiben. Die Antwort im selben Dialog einfügen → **Prüfen** → **Plan aktualisieren**. Die Vorschau zeigt je Lernaufgabe *unverändert*, *geändert* oder *neu* und welche bisherige Lernaufgabe sie aktualisiert (änderbar). Lernaufgaben, die in der neuen Fassung fehlen, bleiben stehen, solange „behalten“ angehakt ist. Arbeitsblätter, PDFs, Links, Teams-Aufgaben, Kompetenzcodes und Kopfgrafik bleiben erhalten; ⌘/Strg + Z macht die Aktualisierung rückgängig. *Als neuen Plan anlegen* geht weiterhin.
- **Formatierter Text:** Lernsituation, Input, Aufträge, Profi-Variante und Konsolidierungsfrage können fett, kursiv, unterstrichen, mit Aufzählungen und Links gestaltet werden (Leiste über dem Feld oder ⌘B/⌘I/⌘U). Text aus Word oder Teams lässt sich einfügen – nur diese Formatierungen werden übernommen. Für die HeLP-App (`help-plan/1`) wird reiner Text exportiert.
- **Kopfgrafik:** Links im Plankopf ist Platz für eine eigene quadratische Grafik (Kurs, Fach, Thema). Ideal **600 × 600 Pixel** (mind. 400 × 400), PNG mit transparentem oder weißem Hintergrund; gedruckt 3,2 × 3,2 cm. Auf den gestrichelten Platz klicken: Es gibt fertige Beispielgrafiken je Fach (kräftig, hell oder ohne Text, mit eigener Beschriftung wie „BWL 12“) – oder eine eigene Datei wählen bzw. daraufziehen. Größere Bilder werden automatisch auf 600 px verkleinert.
- **Kompetenzcodes:** Im Plankopf „▦ Handlungskompetenzraster öffnen“ und bis zu 8 Kompetenzen anklicken (Fach, Methoden, Personal, Sozial). Sie stehen im Plankopf und im Ausdruck. Nach einem KI-Import kommt der Knopf direkt im gelben Hinweis.
- **Übungs-Apps und Lernplattformen:** Der Ressourcentyp *Übungs-App* ist für Bettermarks, Duolingo, HeLP Yourself und Ähnliches: Name der App, Thema in der App und bei Bedarf Link oder QR-Code. Auch die KI kann ihn liefern. Beim Export für die HeLP-App wird daraus der Auftrag „Übe mit …“, weil sie den Typ nicht kennt.
- **Links als QR-Code:** Bei einer Ressource einen Link eintragen und „Link als QR-Code im Plan zeigen“ anhaken – bei YouTube/Vimeo mit Video-Symbol.
- **Arbeitsblatt erstellen:** bei einer Ressource vom Typ *Arbeitsblatt* – Plan, LA-Nummer, Fach und die Lernaufgabe als Frage im Antwortfeld sind schon eingetragen. Im Arbeitsblatt führt **📋 Plan** oben zurück zum Plan.
- **Exportieren:** als `.helpplan` (alles, zum Weitergeben – auf Wunsch als **Planpaket** mit allen Blättern und PDFs des Plans in einer Datei; wer sie öffnet, bekommt Plan und Material auf den Schreibtisch, liegt ein Blatt schon da, bleibt die neuere Fassung) oder streng für die HeLP-App (`help-plan/1`). Abweichungen (z. B. Zeitraum „1 HJ“ statt „12.1“, Links, Ressourcentypen wie GeoGebra) werden vorher aufgelistet. Kompetenzcodes lässt das Format `help-plan/1` nicht zu – sie müssen in der HeLP-App erneut gesetzt werden.
- **PDF / Drucken** gibt den Plan quer auf A4 aus, im gewohnten HeLP-Layout mit Logo.
- **Prozessnote:** Im Plan oben **Prozessnote** (oder im Plankopf rechts) → *Prozessnote einschalten*. Die Lernenden machen ihren Arbeitsprozess in der HeLP-App sichtbar: eine Zielvereinbarung (3 Kompetenzen aus dem Plan, 1–2 aus dem Raster, Methoden und Sozialformen mit Begründung), eine kurze Reflexion je Lernaufgabe (Antwort in 1–3 Sätzen, Methode, Sozialform, mit wem, warum) und eine Abschlussreflexion mit Selbsteinschätzung. Abgeschickt ist abgeschickt; zurückgeben kannst du jeden Teil. HeLP Desk rechnet den Arbeitsprozess (Reflexions-, Abgabequote, Pünktlichkeit, Bonus für Vertiefungen, Abzug bei zu wenig verschiedenen Methoden oder Sozialformen – alles einstellbar), du vergibst je 0–2 Punkte für Plausibilität, Begründung, Reflexionstiefe und Zielbezug, daraus wird über den MSS-Schlüssel die Note (Notenpunkte oder Noten 1–6). Für die KI-Auswertung kopiert *Für KI kopieren* Prompt und Daten ohne Namen; die Antwort der KI fügst du wieder ein. Gestartet wird je Kurs unter *Teams → Lernaufgaben in Teams*, getrennt für jede Klasse; in der HeLP-App heißt das Modul *Prozessreflexion*. Ohne Anbindung zeigt *Demo ansehen* ein Beispiel.
- **Gemeinsam an einem Plan arbeiten:** Im Plan oben **👥 Einladen** → Kolleg:innen per Namen suchen → *Einladen und teilen*. Die Eingeladenen finden den Plan auf ihrem Schreibtisch unter **„Mit mir geteilt“** und bearbeiten ihn mit. Änderungen kommen nach wenigen Sekunden bei allen an (abgeglichen wird je Lernaufgabe). In der Tabelle zeigt ein Kürzel, wer eine Lernaufgabe zuletzt geändert hat; **NEU** steht an allem, was andere seit deinem letzten Ansehen geändert haben, 💬 an offenen Kommentaren. In der Seitenleiste jeder Lernaufgabe (und im Plankopf) gibt es Kommentare mit Antworten und *erledigt* sowie den **Verlauf** mit allen früheren Fassungen zum Zurückholen. Haben zwei gleichzeitig dieselbe Lernaufgabe geändert, fragt HeLP Desk, welche Fassung gilt. Über **👥** lassen sich weitere einladen, der Entwurf verlassen oder das Teilen beenden; jede:r behält den Plan danach als eigene Fassung. Braucht die Teams-Anbindung und drei Listen auf der HeLP-SharePoint-Seite, siehe [PLANENTWUERFE-EINRICHTUNG.md](PLANENTWUERFE-EINRICHTUNG.md). Die **Arbeitsblätter und PDFs** des Plans (verknüpft oder in seiner Mappe) werden mitgeteilt: Wer ein Blatt ändert, dessen Fassung kommt bei allen an; Kürzel und **NEU** zeigen auch hier, wer zuletzt geändert hat. Ein Blatt, das aus dem Plan genommen wird, verschwindet bei allen (in SharePoint liegt es dann im Papierkorb).
- **Plandatenbank:** Einen fertigen Plan stellst du mit **📚 Veröffentlichen** (oben im Plan) allen Lehrkräften der Schule zur Verfügung – mit Erläuterung, Fach, Bildungsgang und Autor:innen; Arbeitsblätter und PDFs gehen als Planpaket mit. Auf dem Schreibtisch öffnet **Plandatenbank** die Sammlung: suchen, nach Fach und Bildungsgang filtern, ansehen (Lernaufgaben, Material, Kommentare) und **Übernehmen** – das legt eine eigene Kopie auf deinen Schreibtisch. Veröffentlichst du später eine neue Fassung (mit „Was ist neu?“), sehen alle, die den Plan übernommen haben, im Plankopf und in der Plandatenbank, dass es sie gibt, und holen sie sich bei Bedarf als weitere Kopie; ihre eigene Fassung bleibt unangetastet. **Zurückziehen** entfernt den Plan wieder aus der Sammlung, übernommene Kopien bleiben. Braucht die Teams-Anbindung und die Liste „HeLP Plandatenbank“ (siehe PLANENTWUERFE-EINRICHTUNG.md).
- **Punktekonto:** Im Plan oben **Punktekonto** (oder im Plankopf rechts) → *Mit Vorlage beginnen*. Die Lernenden sammeln Punkte für Challenges (Starter, Wildcards, eigene Idee), reichen sie in der HeLP-App ein, du bestätigst. Einstellbar sind Zeitraum, Unterrichtstage (nach Schulstunden; Ferien in Rheinland-Pfalz und freie Tage zählen nicht), Bewertung (Notenpunkte 0–15, Noten 1–6 oder nur Punkte), Wochenlimit, ob nur für Tage mit Anwesenheit eingereicht werden darf, die Challenges (Punkte, wie oft, Absprache, optional zu einer Lernaufgabe) und die Notentabelle. Die Einstellungen gehen mit dem Plan mit. Gestartet wird je Kursteam (Teams-Anbindung), siehe [TEAMS-ANBINDUNG.md](TEAMS-ANBINDUNG.md); ohne Anbindung zeigt *Demo ansehen*, wie es im Unterricht aussieht.

Auf dem Schreibtisch liegt der Plan als quer liegendes Deckblatt vorne in seiner Mappe.

## Kopf, Formeln, QR-Codes

- **Kopf ändern:** Doppelklick direkt auf Fach, HeLP-Plan, LA-Badge, Thema-Reiter oder Fußzeile. Ein einfacher Klick auf den Kopf öffnet rechts alle Kopf-Einstellungen inklusive Symbol (Mathe, Deutsch, Sprachen, Wirtschaft, Naturwiss., Geschichte, Informatik, Kunst/Musik, Allgemein, HeLP-Baum, ohne oder eigenes Bild).
- **Neues Blatt** fragt Fach, Plan, LA und Symbol ab und merkt sich die Werte fürs nächste Mal.
- **Formeln:** Baustein „Formel (LaTeX)“, Doppelklick öffnet den Formeleditor (Knöpfe für Bruch, Wurzel, Potenz, Gleichungssysteme … plus LaTeX-Eingabe mit Vorschau). Im Fließtext: `$\frac{1}{2}$` schreiben oder in der Textleiste auf **√x** klicken.
- **Lesetext mit Zeilennummern:** Baustein „Lesetext“ oder bei jedem Textfeld rechts „Zeilennummern“ anhaken; Nummer an jeder, jeder 5. oder 10. Zeile.
- **Pfeile:** Richtung, Bogen, Farbe, Spitzen und gestrichelt rechts einstellbar.
- **QR-Code:** Link eintragen – wird offline erzeugt, optional mit Beschriftung, mit weichem Schlagschatten (oder Rahmen/schlicht). Bei YouTube- und Vimeo-Links erscheint automatisch ein rotes Play-Symbol in der Mitte; der Code bekommt dann eine stärkere Fehlerkorrektur und bleibt scannbar.
- **Koordinatensystem:** Quadranten wählen (alle, nur I, I+II, I+IV …), Achsenlänge, Einheit, Gitter, Punkte wie `A(2|3)` und Funktionsgraphen wie `0,5x+1` eintragen.
- **Farben:** Bei Arbeitsauftrag, MERKE, Rechenkasten, Karofeld, Hinweiskasten, Post-it, Textfeld, Pfeil, Gitter und Kreis rechts die Farbe wählen. Angeboten wird die Palette des Blatts; ↺ = HeLP-Standard, der Regenbogen-Knopf öffnet den Farbwähler (die Farbe wandert in die Palette). Unter „Blatt“ oder per Klick auf den Kopf: Palette nach Fach laden, Farben hinzufügen/entfernen, als Standard merken – dort auch Akzentfarbe (Badge, MERKE) und Farbe des Thema-Reiters.
- **Multiple / Single Choice:** Kästchen (☐, mehrere richtig) oder Kreise (○, genau eine richtig), 1–4 Spalten, a) b) c), optional Frage darüber. Antworttexte per Doppelklick ändern (Formeln mit `$…$` möglich), richtige Antworten rechts ankreuzen. Auf Lösungsseiten (und automatisch bei „Lösungskopie“) werden sie grün angekreuzt.
- **E-Mail-Fenster:** Mail-Fenster mit Titelleiste, Von/An/Betreff, Anhang, Text und Senden-Knopf – alle Felder per Doppelklick änderbar, Zeilen und Farbe rechts einstellbar.
- **Messenger-Chat:** Chatverlauf im Smartphone-Rahmen (eigene Nachrichten rechts grün, andere links weiß, Gruppenchat mit Namen). Chat anklicken: Rechts stehen alle Nachrichten als Liste. Einfach hineintippen – die Nachricht erscheint sofort im Handy. **◀ / ▶** legt fest, ob sie links (andere) oder rechts (du) steht; **+ links** / **+ rechts (Ich)** fügt eine neue an (Uhrzeit zählt automatisch weiter), ▲▼ sortiert, ✕ löscht. Profis können den ganzen Verlauf auch als Text bearbeiten.
- **Lückentext:** Beim Bearbeiten jede Lücke als `[[Lösung]]` schreiben. Gedruckt wird eine Linie; Länge passend zur Lösung oder alle gleich, optional verlängert. Wörterkasten (gemischt) über oder unter dem Text. „Lösungen grün eintragen“ (automatisch bei der Lösungskopie) zeigt die Lösungen in den Lücken.
- **Aufgabe mit Punkten / Teilaufgabe:** Kopf mit „Aufgabe 1“ bzw. „a)“, Aufgabenstellung und Punktekasten „□ / 4 P.“. Nummern vergibt der Editor nach der Reihenfolge auf dem Blatt; Teilaufgaben gehören zur Aufgabe darüber, deren Punkte werden automatisch addiert. Die Gesamtpunktzahl erscheint im Kopf der Klassenarbeit („Punkte von 12“).
- **Punktetabelle:** Bewertungstabelle mit möglichen und erreichten Punkten je Aufgabe, Summe sowie Zeile für Note und Unterschrift – füllt sich automatisch.
- **Klassenarbeit:** Materialart „Klassenarbeit“ zeigt Name/Klasse/Datum/Punkte; das LA-Badge entfällt oben und die LA steht in der Fußzeile.
- **Lange Texte über mehrere Seiten:** Passt ein Text nicht in seine Box, rechts „Auf Folgeseiten fortsetzen“ klicken. Der Rest läuft in einer verknüpften Box auf der nächsten Seite weiter (bei Bedarf entstehen neue Seiten). Wird eine Box bearbeitet, vergrößert oder verkleinert, verteilt sich der Text automatisch neu; Zeilennummern zählen über alle Seiten durch. „Fortsetzung aufheben“ holt den Text zurück in die erste Box. Von Claude erzeugte lange Texte werden beim Öffnen automatisch so verteilt.
- **Lernaufgabe im Antwortfeld:** Kopf anklicken → rechts „Lernaufgabe“ eintragen (steht fett mit LA-Nummer im grauen Feld oben) und „Antwort auf die Lernaufgabe“ (erscheint grün auf den Lösungsseiten). Das Feld lässt sich am Griff unter dem Feld größer oder kleiner ziehen – die Inhalte darunter rutschen mit.
- **Text um Objekte fließen lassen:** Ein Bild, Post-it oder anderes Objekt über ein Textfeld schieben, Objekt anklicken und rechts **„Text fließt um dieses Objekt herum“** anhaken. Der Text weicht dann zum näheren Rand aus – auch beim Verschieben sofort. Ohne Haken liegt das Objekt wie bisher einfach über dem Text.
- **Meine Bausteine:** Im Reiter „Bausteine“ auf **⚙ Anpassen** klicken und antippen, was du oben sehen willst. Alles andere steht eingeklappt unter „Weitere Bausteine“ und bleibt nutzbar. Die Auswahl merkt sich der Browser.
- **Autor, Quellen, KI-Hinweis:** Klick auf Kopf oder Fußzeile → rechts „Angaben in der Fußzeile“. Sie erscheinen in einer zweiten, kleinen Fußzeile auf jeder Seite. Der Autorname wird bei „Neues Blatt“ abgefragt und gemerkt; Blätter aus Claude bekommen automatisch „Mit KI erstellt, von der Lehrkraft geprüft“ und deinen Namen.
- **Bilder mit Rahmen und Schatten:** Rahmen (feine Linie, abgerundet, farbig, Fotoabzug, Sofortbild, mit Klebeband, Kreis), Schatten (weich, kräftig oder an der Bildform für freigestellte PNGs) und leichte Schräglage – rechts beim ausgewählten Bild.
- **Lösungsseite:** „+ Lösungsseite“ fragt, ob eine Materialseite (vorausgewählt die führende) kopiert oder eine leere Seite angelegt werden soll.

## Skill installieren

- **claude.ai / Claude Desktop:** Einstellungen → Fähigkeiten → Skills → *Skill hochladen* → `help-arbeitsblatt.zip`.
  Für das Team: Die ZIP-Datei weitergeben, jede Person lädt sie selbst hoch (oder ein Admin stellt den Skill für die Organisation bereit).
- **Claude Code:** Den Ordner `help-arbeitsblatt` nach `~/.claude/skills/` kopieren.

## Feste Geometrie (A4)

Heftrand links 20 mm (mit Lochmarken) · Satzspiegel x 22–198 mm · Kopf bis 46 mm (Folgeseiten bis 24 mm) · Inhalt bis 272 mm · Fußzeile 276–282 mm, also 15 mm über der Unterkante.

## Version und Updates

Links unten auf dem Schreibtisch (und oben in der **Hilfe**) steht, welche Version du hast: der Stand als Datum, dahinter die technische Version für Fehlermeldungen. **Nach Updates suchen** prüft sofort, ob es eine neuere Version gibt, und zeigt dann wie gewohnt *Was ist neu?* und *Jetzt aktualisieren*. Von selbst sucht die Web-App bei jedem Start.

## Wünsche und Fehler melden

Im Editor oben auf **💡** klicken (Startseite: „💡 Wunsch / Fehler“). Art wählen, Titel und Beschreibung eintragen.

- **An GitHub senden** öffnet die fertige Meldung im Projekt (kostenloses GitHub-Konto nötig).
- **Per E-Mail** (falls eingerichtet) öffnet das Mailprogramm mit fertiger Nachricht.
- **Text kopieren** für alle anderen Wege.

Angehängt werden auf Wunsch nur Version, Browser und Betriebssystem – nie Arbeitsblätter.
