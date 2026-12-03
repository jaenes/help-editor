# HeLP Desk mit Microsoft Teams verbinden – App-Registrierung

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
   - **Umleitungs-URI:** Plattform **Single-Page-Anwendung (SPA)**, Adresse `https://jaenes.github.io/help-editor/`
4. **Registrieren**.

## Schritt 2 – Weitere Adressen eintragen

In der neuen App: **Authentifizierung** → bei *Single-Page-Anwendung* **URI hinzufügen**:

- `https://jaenes.github.io/help-editor/beta/`
- `http://localhost:8780/` (nur zum Testen beim Entwickeln)

**Speichern.** (Keine Häkchen bei „Zugriffstoken“ oder „ID-Token“ unter *Implizite Genehmigung* setzen – sie werden nicht gebraucht.)

## Schritt 3 – Berechtigungen hinzufügen

**API-Berechtigungen** → **Berechtigung hinzufügen** → **Microsoft Graph** → **Delegierte Berechtigungen**, diese anhaken:

| Berechtigung | Wofür |
|---|---|
| `User.Read` | Wer ist angemeldet? (Name, Konto) |
| `Team.ReadBasic.All` | Liste der eigenen Teams |
| `Channel.ReadBasic.All` | Kanäle eines Teams |
| `Files.ReadWrite.All` | Ordner im Kanal anlegen, PDFs hochladen |
| `EduAssignments.ReadWrite` | Lernaufgaben als Teams-Aufgabe anlegen und veröffentlichen (Stufe 2) |

`openid`, `profile` und `offline_access` ergänzt Microsoft beim Anmelden selbst; falls sie in der Liste auftauchen, dürfen sie mit rein.

## Schritt 4 – Zustimmung für die Schule erteilen

Auf derselben Seite: **Administratorzustimmung für „[Schule]“ erteilen** → **Ja**.
In der Spalte *Status* steht danach bei allen Einträgen ein grüner Haken.

So muss nicht jede Lehrkraft einzeln zustimmen.

## Schritt 5 – Kennungen weitergeben

Unter **Übersicht** stehen zwei Werte – bitte beide weitergeben:

- **Anwendungs-ID (Client)** – z. B. `1a2b3c4d-…`
- **Verzeichnis-ID (Mandant)** – z. B. `9f8e7d6c-…`

## Optional – nur Lehrkräfte zulassen

Wer HeLP Desk mit Teams verbinden darf, lässt sich einschränken: **Identität › Anwendungen › Unternehmensanwendungen › HeLP Desk › Eigenschaften** → *Zuweisung erforderlich* = **Ja**, dann unter **Benutzer und Gruppen** die Lehrkräfte-Gruppe zuweisen. Schüler:innen können sich dann nicht anmelden (sie könnten ohnehin nur ihre eigenen Teams sehen).

## Rückgängig machen

Die App-Registrierung löschen – damit ist jeder Zugriff sofort beendet. HeLP Desk funktioniert danach weiter, nur ohne Teams-Anbindung.
