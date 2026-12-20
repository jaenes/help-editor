# HeLP Desk mit Microsoft Teams verbinden – App-Registrierung

**Die Teams-Anbindung ist optional.** Ohne sie arbeitet HeLP Desk wie gewohnt nur auf dem Gerät der Lehrkraft. Erst mit dem **Schlüssel der Schule** (Schritt 5) erscheinen Anmeldung, OneDrive-Sicherung und Teams-Funktionen. Jede Schule registriert dafür ihre eigene App in ihrem Microsoft 365.

Damit HeLP Desk Teams, Kanäle, Ordner und Aufgaben im Microsoft 365 der Schule nutzen darf, wird die App **einmalig** im Mandanten registriert. Dafür braucht es eine Person mit der Rolle **Globaler Administrator** (oder Anwendungsadministrator + Privilegierter Rollenadministrator für die Zustimmung). Dauer: ca. 10 Minuten.

## Was die App darf – und was nicht

- HeLP Desk arbeitet **im Namen der angemeldeten Lehrkraft** („delegierte Berechtigungen“). Die App sieht und ändert nur, was diese Person ohnehin in Teams sehen und ändern darf.
- Es gibt **keinen Server und kein App-Geheimnis**. Die Anmeldung läuft direkt zwischen Browser und Microsoft; Zugangstoken bleiben im Browser.
- Die beiden Kennungen unten (Anwendungs-ID, Verzeichnis-ID) sind **nicht geheim** und dürfen in der App stehen.

## Schritt 1 – App registrieren

1. **https://entra.microsoft.com** öffnen und mit dem Admin-Konto anmelden.
2. Links: **Identität › Anwendungen › App-Registrierungen** → **Neue Registrierung**.
3. Ausfüllen:
   - **Name:** `HeLP Desk`
   - **Unterstützte Kontotypen:** *Nur Konten in diesem Organisationsverzeichnis (einzelner Mandant)*
   - **Umleitungs-URI:** Plattform **Single-Page-Anwendung (SPA)**, Adresse `https://jaenes.github.io/help-editor/anmelden.html`
4. **Registrieren**.

## Schritt 2 – Weitere Adressen eintragen

In der neuen App: **Authentifizierung** → bei *Single-Page-Anwendung* **URI hinzufügen**:

- `https://jaenes.github.io/help-editor/beta/anmelden.html`
- `http://localhost:8780/web-app/anmelden.html` und `http://localhost:8780/web-app/beta/anmelden.html` (nur zum Testen beim Entwickeln)

`anmelden.html` ist die kleine Rückkehrseite der Anmeldung. Wer die Registrierung schon mit den Adressen ohne `anmelden.html` angelegt hat: die drei Adressen oben ergänzen.

**Speichern.** (Keine Häkchen bei „Zugriffstoken“ oder „ID-Token“ unter *Implizite Genehmigung* setzen – sie werden nicht gebraucht.)

## Schritt 3 – Berechtigungen hinzufügen

**API-Berechtigungen** → **Berechtigung hinzufügen** → **Microsoft Graph** → **Delegierte Berechtigungen**, diese anhaken:

| Berechtigung | Wofür |
|---|---|
| `User.Read` | Wer ist angemeldet? (Name, Konto) |
| `Files.ReadWrite.AppFolder` | Sicherung des Schreibtischs im OneDrive der Lehrkraft – nur im eigenen Ordner `Apps/HeLP Desk`, der Rest des OneDrive bleibt unsichtbar |
| `EduRoster.ReadBasic` | Liste der Kursteams, in denen die Lehrkraft unterrichtet |
| `Team.ReadBasic.All` | Liste der eigenen Teams (nur, wenn es keine Kursteams gibt) |
| `Channel.ReadBasic.All` | Kanäle eines Teams |
| `Files.ReadWrite.All` | Ordner im Kanal anlegen, PDFs hochladen; außerdem Ersatzweg für die Sicherung (Ordner `Apps/HeLP Desk` im OneDrive), falls der Mandant den App-Ordner nicht zulässt |
| `EduAssignments.ReadWrite` | Lernaufgaben als Teams-Aufgabe anlegen und veröffentlichen |
| `Sites.ReadWrite.All` | **Lernprofis:** die SharePoint-Listen „HeLP Lernprofis“ und „HeLP CheckIns“ lesen und schreiben (nur auf Seiten, auf die die Lehrkraft ohnehin Zugriff hat) |
| `Sites.Manage.All` | **Punktekonto:** Einreichungen in der Liste „HeLP Punkte“ lesen und bestätigen. Die Liste zeigt Lernenden nur ihre eigenen Einträge; diese Sperre übergeht SharePoint für Lehrkräfte nur, wenn auch die App Listen verwalten darf. Wirkt nur so weit, wie die Lehrkraft selbst auf der Seite darf |
| `User.ReadBasic.All` | **Lernprofis:** Profilfotos der Lernenden anzeigen |

`openid`, `profile` und `offline_access` ergänzt Microsoft beim Anmelden selbst; falls sie in der Liste auftauchen, dürfen sie mit rein.

## Schritt 4 – Zustimmung für die Schule erteilen

Auf derselben Seite: **Administratorzustimmung für „[Schule]“ erteilen** → **Ja**.
In der Spalte *Status* steht danach bei allen Einträgen ein grüner Haken.

So muss nicht jede Lehrkraft einzeln zustimmen.

## Schritt 5 – Schlüssel erzeugen und verteilen

Unter **Übersicht** stehen zwei Werte: **Anwendungs-ID (Client)** und **Verzeichnis-ID (Mandant)**. Beide sind nicht geheim.

1. HeLP Desk öffnen → **Hilfe & KI-Schnittstelle** → *Microsoft 365 & Teams* → **Schlüssel eingeben …** → **Schlüssel für die Schule erzeugen …**
2. Schulname und die beiden Kennungen eintragen. HeLP Desk zeigt den **Schlüssel** (`HELP-T1-…`) und einen **Aktivierungslink**.
3. Den Aktivierungslink an die Lehrkräfte geben (Mail, Teams-Beitrag, Intranet). Einmal anklicken genügt, danach ist die Anbindung in deren HeLP Desk aktiv. Alternativ fügen sie den Schlüssel unter *Hilfe › Microsoft 365* ein.

Der Schlüssel ist **kein Passwort**: Er sagt HeLP Desk nur, bei welcher Schule die Anmeldung läuft. Anmelden kann sich trotzdem nur, wer ein Konto dieser Schule hat. Eine Lehrkraft kann die Anbindung jederzeit unter *☁ Microsoft 365 › Anbindung entfernen* wieder abschalten; ihre Blätter bleiben dabei erhalten.

## Was Lehrkräfte danach tun können

- **☁ Microsoft 365** (Startseite): mit dem Schulkonto anmelden. Danach sichert HeLP Desk den Schreibtisch automatisch im eigenen OneDrive (`Apps/HeLP Desk`); wiederherstellen unter *💾 Sicherung › Aus OneDrive wiederherstellen*.
- **☁ Teams** (im geöffneten Plan): den Plan einem Kursteam und einem Kanal zuordnen (auch mehreren, z. B. Parallelklassen). Dann je Lernaufgabe:
  - **Ordner im Kanal anlegen** – im Kanal unter *Dateien › Planname › Nr. Titel* je Lernaufgabe ein Ordner mit ihrem Material (Links in `Links.html`) und einem leeren Unterordner *Handlungsprodukte*. Bestehende Ordner bleiben erhalten, gleichnamige Dateien werden ersetzt. Ganz oben im Planordner liegt der Plan selbst als `HeLP-Plan <Planname>.pdf` (A4 quer, Seitenumbruch zwischen den Zeilen); sie wird neu hochgeladen, sobald sich der Plan geändert hat.
  - **Als Aufgabe …** – Teams-Aufgabe mit dem Text der Lernaufgabe und Fälligkeit, als Entwurf (in Teams prüfen und selbst veröffentlichen) oder sofort. Wählbar sind **Bewertung** (keine Punkte oder 100 Punkte – wird in Teams gesetzt) und die **KI-Richtlinie für Lernende** (Stufen wie in Teams). Die KI-Richtlinie kann die Graph-Schnittstelle nicht setzen; sie steht deshalb im Aufgabentext – wer sie zusätzlich als Teams-Einstellung will, legt die Aufgabe als Entwurf an und wählt sie dort. Die letzte Wahl merkt sich HeLP Desk. Die Fälligkeit lässt sich neben dem Kalender auch über die **Schulstunde** wählen (1.–8. Stunde, fällig zu Beginn der Stunde; das Raster steht in `SCHULSTUNDEN`). Der Aufgabentext trennt **Abgabe** (in der Teams-Aufgabe, für alle verpflichtend) und den Ordner *Handlungsprodukte* (erst nach der Konsolidierung, für die gemeinsam abgesprochenen Handlungsprodukte). **Ohne Anhänge:** der Aufgabentext verweist mit Link auf den Ordner der Lernaufgabe im Kanal (fehlt er noch, wird er dabei angelegt; hat sich ein Blatt oder das Material seit dem letzten Hochladen geändert, wird der Ordner vorher erneuert).
  - Geänderte Lernaufgaben zeigt die Übersicht mit **⟳ geändert**; „Ordner im Kanal anlegen …“ wählt sie automatisch vor.
- **HeLP-Week** (Startseite, sobald die Teams-Anbindung aktiv ist): Wochenübersicht über alle Pläne und Kurse – welche Lernaufgabe ist als Teams-Aufgabe an welchem Tag fällig. Je Kurs lässt sich eine Lernaufgabe als **konsolidiert** abhaken (Handlungsprodukte präsentiert, Ergebnis fachlich und methodisch mit der Klasse geklärt). Fällige, noch nicht konsolidierte Lernaufgaben bleiben rechts unter *Noch zu konsolidieren* stehen. Beim Öffnen holt HeLP-Week Status und Fälligkeit aus Teams nach (auch in Teams verschobene Termine). Termine verschieben: **⏱ Abgabe** ändert die Fälligkeit direkt in Teams (verlängern oder vorziehen; die Lernenden sehen sie sofort). **📅 Konsolidierung** gibt der Konsolidierung einen eigenen Termin (Tag und Schulstunde) – nur als Planung in HeLP Desk, in Teams ändert sich nichts. Ohne eigenen Termin gilt die Fälligkeit, und die Konsolidierung wandert beim Verschieben der Abgabe mit; mit eigenem Termin zeigt HeLP-Week zwei Karten (Abgabe und Konsolidierung). Die Markierungen liegen im Browser bei der Kurszuordnung und kommen mit in die Sicherung. **🎤 Anmeldungen:** Bei Plänen mit Prozessnote zeigt jede Karte, wer sich in der HeLP-App zur Konsolidierung angemeldet hat (Teams, Methode, Sozialform, Wunschtermin – aufklappbar, mit Sprung in die Prozessnote). Wunschtermine erscheinen als gestrichelte Notiz am jeweiligen Tag; **📅 Übernehmen** legt die Konsolidierung auf diesen Tag (Uhrzeit wie bisher).
- **Lernprofis** (Startseite, sobald die Teams-Anbindung aktiv ist): dieselben Daten wie die HeLP-Power-App – die SharePoint-Listen *HeLP Lernprofis* und *HeLP CheckIns* auf der Seite `https://bbsiiklde.sharepoint.com/sites/HeLP` (andere Seite: ⚙ oben rechts). Links die Lernprofis mit Suche, Klassenfilter und **Meine** (wo ich *HeLP Lehrkraft* bin) / **Alle**; die Bänder zeigen Ordnungsdienste im laufenden Halbjahr, der farbige Ring den Strike. Rechts Kopf mit HeLP-Level, Check-Ins dieses Halbjahr und letztem Check-In, darunter **Info** (HeLP-Lehrkraft, Strike, Ordnungsdienst 1 und 2 – nur Termine im laufenden Halbjahr –, Bemerkungen für Kolleg:innen, aktueller Kompetenzstand), **Verlauf** (Kompetenzentwicklung über alle Check-Ins) und **Coaching** (Antworten je Check-In, Verortung im Detail). Änderungen werden sofort in SharePoint gespeichert und sind für alle sichtbar. **Check-In durchführen:** 16 Aussagen mit großen Tasten verorten (von *nicht erkennbar* in Rot über Gelb bis *sehr ausgeprägt* in Grün; gespeichert als 0–5 wie bisher), optional begründen, dann die sechs Coaching-Fragen; HeLP-Level = 0,3·Personal + 0,3·Methoden + 0,2·Sozial + 0,2·Fach. Gespeichert wird wie in der Power App (Schuljahr, Halbjahr, laufende Nummer im Halbjahr, Coach). Auf Tablet und Handy bedienbar.
- **Prozessnote** (Startseite, sobald die Teams-Anbindung aktiv ist): Reflexionen der Lernenden je Plan und Kurs bewerten. Eingeschaltet wird sie im Plan (*Prozessnote*), gestartet je Kurs unter **Teams → Lernaufgaben in Teams**: Die Kurskarte zeigt für den gewählten Kurs Prozessnote und Punktekonto mit *Starten* bzw. *Öffnen*. So kann derselbe Plan in einer Klasse mit, in einer anderen ohne laufen (alternativ weiterhin unter *Bereit zum Start*). In der HeLP-App heißt sie *Prozessreflexion*. Je Lernaufgabe zeigt **📄 Abgabe ansehen** die Dateien der Teams-Abgabe in der Vorschau von Microsoft 365. In die Kurslisten (Prozessnote und Punktekonto) kommen nur Lernende, keine Lehrkräfte; *Kursliste abgleichen* nimmt bereits eingetragene Lehrkräfte wieder heraus. **Klasse** zeigt je Person Zielvereinbarung, Reflexionen (Punkte je Lernaufgabe, Striche für späte oder fehlende Abgaben), Arbeitsprozess, Reflexionsqualität, Note und Hinweise. Ein Klick öffnet alle Einträge der Person: Abgabe je Lernaufgabe (aus Teams oder von Hand), *entschuldigt* bei Krankheit, *Zurückgeben*, K1–K4, Note von Hand festlegen, Notiz, KI-Auswertung. **⟳ Teams-Abgaben** liest Abgabe und Pünktlichkeit aus den Teams-Aufgaben, die HeLP Desk zum Plan angelegt hat (`EduAssignments.ReadWrite` ist schon da). Daten in den SharePoint-Listen *HeLP Prozessnoten*, *HeLP Reflexionen* und *HeLP Prozessnoten-Bewertung*; Einrichtung siehe `PROZESSNOTE-EINRICHTUNG.md` im Projekt der Schüler-App. `Sites.Manage.All` braucht HeLP Desk wie beim Punktekonto, damit Lehrkräfte alle Reflexionen sehen.
- **Punktekonto** (Startseite, sobald die Teams-Anbindung aktiv ist): Bonuspunkte je Plan und Kurs. Die Einstellungen stehen im Plan (*Punktekonto*). Links unter *Bereit zum Start* stehen Pläne mit eingeschaltetem Punktekonto, die einem Kursteam zugeordnet, aber noch nicht gestartet sind; **Starten** legt das Konto an und übernimmt die Lernenden aus dem Kursteam. Danach: **Einreichungen** aus der HeLP-App bestätigen (Punkte anpassbar) oder mit Grund ablehnen – Hinweise wie „an diesem Tag gefehlt“ oder „mehr als 2 in dieser Woche“ stehen oben, alle ohne Hinweis lassen sich gesammelt bestätigen. **Klasse** zeigt Punkte, Note und den Abstand zur nächsten Stufe; bei Fehlzeiten wird die Notentabelle anteilig gesenkt. **Anwesenheit** je Unterrichtstermin mit großen Kacheln (Tippen: anwesend → gefehlt → offen). **Konto**: Einstellungen aus dem Plan übernehmen, Kursliste abgleichen, als CSV exportieren, abschließen. Die Daten liegen in den SharePoint-Listen *HeLP Punktekonten*, *HeLP Punktekonto-Teilnahme* und *HeLP Punkte* auf derselben Seite wie die Lernprofis; Einrichtung siehe `PUNKTEKONTO-EINRICHTUNG.md` im Projekt der Schüler-App. Dafür braucht HeLP Desk zusätzlich `Sites.Manage.All` (siehe Tabelle oben); `Sites.ReadWrite.All` und `EduRoster.ReadBasic` sind schon da.
- Material sind die PDFs, Arbeitsblätter und Links, die im Plan in der Spalte *Ressourcen* an einer Lernaufgabe hängen. Arbeitsblätter aus HeLP Desk werden dabei automatisch zur PDF (nur Materialseiten, ohne Lösung; als Bild-PDF). Das klappt in Chrome und Edge – also auch in der Teams-App –, nicht in Safari.

## Optional – nur Lehrkräfte zulassen

Wer HeLP Desk mit Teams verbinden darf, lässt sich einschränken: **Identität › Anwendungen › Unternehmensanwendungen › HeLP Desk › Eigenschaften** → *Zuweisung erforderlich* = **Ja**, dann unter **Benutzer und Gruppen** die Lehrkräfte-Gruppe zuweisen. Schüler:innen können sich dann nicht anmelden (sie könnten ohnehin nur ihre eigenen Teams sehen).

## Rückgängig machen

Die App-Registrierung löschen – damit ist jeder Zugriff sofort beendet. HeLP Desk funktioniert danach weiter, nur ohne Teams-Anbindung.
