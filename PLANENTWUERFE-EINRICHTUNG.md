# Gemeinsame Entwürfe einrichten (SharePoint-Listen)

Mit **👥 Einladen** arbeiten Lehrkräfte gemeinsam an einem HeLP-Plan, samt seinen Arbeitsblättern und PDFs. HeLP Desk speichert den geteilten Plan auf der HeLP-SharePoint-Seite (dieselbe wie Lernprofis, Punktekonto und Prozessnote, einstellbar unter *Lernprofis → ⚙*). Es gibt keinen eigenen Server. Wer zuletzt geändert hat und frühere Fassungen liefert SharePoint selbst („Geändert von“, Versionsverlauf).

| Liste | Inhalt |
|---|---|
| **HeLP Planentwürfe** | ein Eintrag je geteiltem Plan: wer eingeladen ist |
| **HeLP Planzeilen** | ein Eintrag je Lernaufgabe und einer für den Plankopf, Inhalt als JSON |
| **HeLP Plankommentare** | Kommentare und Antworten je Lernaufgabe |
| **HeLP Planmaterial** (Dokumentbibliothek) | Arbeitsblätter (`.helpblatt`) und PDFs der Pläne, ein Ordner je Plan; im Ordner `Plandatenbank` die veröffentlichten Planpakete |
| **HeLP Plandatenbank** | ein Eintrag je veröffentlichtem Plan (Erläuterung, Fach, Bildungsgang, Autor:innen, Fassung) |

Nur Lehrkräfte brauchen Zugriff. Schüler:innen dürfen diese Listen **nicht** sehen.

## Variante A: HeLP Desk legt die Listen an

Wer die HeLP-Seite verwalten darf (Besitzer), lädt in HeLP Desk zum ersten Mal jemanden zu einem Plan ein. HeLP Desk meldet, dass die Listen fehlen, und legt sie (und die Bibliothek) nach Rückfrage an. Dafür braucht die App das Recht `Sites.Manage.All`, das auch das Punktekonto nutzt.

Danach **unbedingt die Rechte prüfen** (Schritt „Rechte“ unten). Neue Listen übernehmen die Rechte der Seite. Hat die Schülergruppe Zugriff auf die Seite, sieht sie sonst die Entwürfe.

## Variante B: von Hand

Auf der HeLP-Seite **Neu → Liste → Leere Liste**. Spaltennamen **genau so** schreiben (daraus entsteht der interne Name).

**HeLP Planentwürfe**

| Spalte | Typ | Hinweis |
|---|---|---|
| Titel (vorhanden) | | Name des Plans |
| `EntwurfId` | Eine Textzeile | **indiziert** |
| `BesitzerEmail` | Eine Textzeile | |
| `Mitglieder` | Mehrere Textzeilen, **Nur-Text** | JSON: `[{"mail": "…", "name": "…"}]` |

**HeLP Planzeilen**

| Spalte | Typ | Hinweis |
|---|---|---|
| Titel (vorhanden) | | z. B. „2.1 Wie …?“ oder „Plankopf · …“ |
| `EntwurfId` | Eine Textzeile | **indiziert** |
| `ZeileId` | Eine Textzeile | Id der Lernaufgabe oder `kopf` |
| `Daten` | Mehrere Textzeilen, **Nur-Text** | JSON der Lernaufgabe bzw. des Plankopfs |

**Versionsverwaltung** eingeschaltet lassen, darauf beruht der Verlauf.

**HeLP Plankommentare**

| Spalte | Typ | Hinweis |
|---|---|---|
| Titel (vorhanden) | | Anfang des Kommentars |
| `EntwurfId` | Eine Textzeile | **indiziert** |
| `ZeileId` | Eine Textzeile | |
| `Text` | Mehrere Textzeilen, **Nur-Text** | |
| `AntwortAuf` | Eine Textzeile | Id des Kommentars, auf den geantwortet wird |
| `Erledigt` | Ja/Nein | Standard *Nein* |

**HeLP Planmaterial**: **Neu → Dokumentbibliothek**, Name `HeLP Planmaterial`. Keine eigenen Spalten nötig. **Versionsverwaltung** eingeschaltet lassen. HeLP Desk legt darin je Plan einen Ordner an.

**HeLP Plandatenbank**: Liste mit den Spalten `PlanId` (Text, indiziert), `Fach`, `Kurs`, `Fassung`, `Umfang`, `DateiId` (je Text) und `Beschreibung`, `Autoren`, `Neu` (je mehrere Textzeilen, nur Text). Kommentare zu veröffentlichten Plänen landen in „HeLP Plankommentare“ (EntwurfId `pdb:<PlanId>`).

## Rechte

Für alle Listen und die Bibliothek: **Einstellungen → Berechtigungen für diese Liste → Vererbung beenden** → alles außer *Besitzer* entfernen → `HeLP Lehrkräfte` → **Bearbeiten**. Keine Schülergruppe. E-Mail-Einladung abwählen.

## Was HeLP Desk braucht

- Teams-Anbindung mit dem Schlüssel der Schule ([TEAMS-ANBINDUNG.md](TEAMS-ANBINDUNG.md))
- `Sites.ReadWrite.All` (Lesen und Schreiben der Listen, wie Lernprofis)
- `User.ReadBasic.All` (Kolleg:innen beim Einladen per Namen finden, wie die Fotos in Lernprofis)
- nur für Variante A: `Sites.Manage.All`

## Gut zu wissen

- Einladen schickt keine E-Mail. Die Einladung erscheint in HeLP Desk auf dem Schreibtisch unter „Mit mir geteilt“.
- Wer eingeladen ist, entscheidet HeLP Desk. Wer die Listen direkt in SharePoint öffnet, sieht alle Entwürfe der Seite. Für Unterrichtspläne im Kollegium ist das so gewollt.
- Frühere Fassungen von Blättern und PDFs stehen im Versionsverlauf der Bibliothek, gelöschte im Papierkorb der Seite.
- Eine sehr große Kopfgrafik (über ca. 300 KB) bleibt auf dem eigenen Gerät.
