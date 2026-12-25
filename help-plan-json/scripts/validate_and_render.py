#!/usr/bin/env python3
"""
Validiert eine help-plan/1-JSON-Datei und rendert sie so, wie die HeLP-App sie darstellt.

Nutzung:
    python3 validate_and_render.py plan.json            # prüfen + Textvorschau
    python3 validate_and_render.py plan.json --html out.html   # zusätzlich HTML-Vorschau

Prüft:
  1. JSON-Syntax (inkl. Entfernen von ```json-Fences)
  2. JSON-Schema (schema/help-plan-1.schema.json), falls `jsonschema` installiert ist
  3. Fachliche Regeln, die das Schema nicht ausdrücken kann (identisch zur App-Prüfung)

Die Render-Logik ist die Referenz für jede Neuimplementierung (Power Fx, Web, …).
"""
import json
import sys
import html
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parents[1] / "references" / "help-plan-1.schema.json"

FAECHER = ["BWL", "Päda", "Ethik", "Psychologie", "Mathe", "Englisch", "SAP4Schools",
           "Gesu", "Reli", "Fachübergreifend", "Auswahl 11"]
SOZIALFORMEN = ["frei", "Einzelarbeit", "Partnerarbeit", "Gruppenarbeit", "Plenum"]
EMOJI = {"Arbeitsblatt": "📝", "Infotext": "📄", "Video": "🎬",
         "Podcast": "🎙", "Online-Recherche": "📶", "Übungs-App": "📱"}
STUFE_KUERZEL = {0: "B", 1: "V1", 2: "V2"}
STUFE_AUFGABENTYP = {0: "Basis", 1: "Vertiefung 1", 2: "Vertiefung 2"}
STUFE_FARBE = {0: "rgb(0,200,0)", 1: "rgb(0,120,255)", 2: "#FE0176"}


def load(path):
    raw = Path(path).read_text(encoding="utf-8").strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------- Transformation (= btnPruefen / colImportLA) ----------

def anzeige_nummer(la):
    r, s = la["reihenfolge"], la["vertiefungsstufe"]
    return f"{r}.{s}" if s > 0 else f"{r}."


def beschreibung_html(la):
    teile = []
    if la.get("input"):
        teile.append(f"🖊 INPUT: {la['input']}<br><br>")
    auftraege = []
    for a in la["auftraege"]:
        t = f"<b>{a['operator']}</b> {esc(a['text'])}"
        if a.get("sozialform"):
            t += f" ({a['sozialform']})"
        auftraege.append(t)
    teile.append("<br><br>".join(auftraege))
    if la.get("profivariante"):
        teile.append(f"<br><br><i>Profi-Variante: {la['profivariante']}</i>")
    return "".join(teile)


def ressourcen_html(la):
    out = []
    for r in la["ressourcen"]:
        s = f"{EMOJI.get(r['typ'], '❓')} {r['typ']}"
        if r.get("titel"):
            s += f" „{r['titel']}“"
        ort = r.get("ort") or ("" if r["typ"] == "Übungs-App" else "Teams Ordner")
        s += f" {ort}" if ort else ""
        out.append(s)
    return "<br>".join(out)


def arbeitszeit(la):
    az = la["arbeitszeit"]
    pre = f"{az['input']}/" if (az.get("input") or 0) > 0 else ""
    return f"{pre}{az['erarbeitung']}/{az['konsolidierung']}"


def transform(plan):
    items = []
    for la in plan["lernaufgaben"]:
        items.append({
            "Titel": la["titel"],                       # OHNE Nummer – die App nummeriert selbst
            "Anzeige": f"{anzeige_nummer(la)} {la['titel']}",
            "Reihenfolge": la["reihenfolge"],
            "Vertiefungsstufe": la["vertiefungsstufe"],
            "Aufgabentyp": STUFE_AUFGABENTYP.get(la["vertiefungsstufe"], "?"),
            "Sozialform": la["sozialform"],
            "Beschreibung": beschreibung_html(la),
            "Ressourcen": ressourcen_html(la),
            "Arbeitszeit": arbeitszeit(la),
            "AnzahlAuftraege": len(la["auftraege"]),
        })
    items.sort(key=lambda x: (x["Reihenfolge"], x["Vertiefungsstufe"]))
    return items


# ---------- Fachliche Prüfung (= colImportFehler) ----------

def fachliche_fehler(plan, items):
    f = []
    p = plan["plan"]
    if plan.get("schema") != "help-plan/1":
        f.append("Unbekannte Schema-Version")
    if not p.get("planname"):
        f.append("Planname fehlt")
    if not items:
        f.append("Keine Lernaufgaben")
    keys = [(i["Reihenfolge"], i["Vertiefungsstufe"]) for i in items]
    if len(keys) != len(set(keys)):
        f.append("Reihenfolge doppelt (pro LA höchstens eine Vertiefung je Stufe)")
    if any(i["Sozialform"] not in SOZIALFORMEN for i in items):
        f.append("Ungültige Sozialform")
    if any("❓" in i["Ressourcen"] for i in items):
        f.append("Unbekannter Ressourcentyp")
    if any(i["AnzahlAuftraege"] == 0 for i in items):
        f.append("Lernaufgabe ohne Aufträge")
    if p.get("fach") not in FAECHER:
        f.append(f"Fach „{p.get('fach')}“ gibt es nicht")
    if any(i["Vertiefungsstufe"] > 2 for i in items):
        f.append("Vertiefungsstufe max. 2")
    if p.get("kompetenzcodes"):
        f.append("Kompetenzcodes müssen leer sein (werden in der App gesetzt)")
    # Vertiefung ohne zugehörige Pflichtaufgabe
    basis = {i["Reihenfolge"] for i in items if i["Vertiefungsstufe"] == 0}
    if any(i["Reihenfolge"] not in basis for i in items if i["Vertiefungsstufe"] > 0):
        f.append("Vertiefung ohne zugehörige Pflichtaufgabe")
    return f


def schema_fehler(plan):
    try:
        import jsonschema
    except ImportError:
        return ["(Hinweis: `pip install jsonschema` für die Schema-Prüfung)"]
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    v = jsonschema.Draft202012Validator(schema)
    return [f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}" for e in v.iter_errors(plan)]


# ---------- Ausgabe ----------

def render_html(plan, items):
    p = plan["plan"]
    rows = []
    for i in items:
        s = i["Vertiefungsstufe"]
        rows.append(f"""
<tr>
  <td style="border-left:6px solid {STUFE_FARBE.get(s, '#ccc')}">
    <span class="badge" style="background:{STUFE_FARBE.get(s, '#ccc')}">{STUFE_KUERZEL.get(s, '?')}</span>
    <b>{html.escape(i['Anzeige'])}</b></td>
  <td>{i['Beschreibung']}</td>
  <td>{i['Sozialform']}</td>
  <td>{i['Ressourcen']}</td>
  <td>{i['Arbeitszeit']}</td>
</tr>""")
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<title>{html.escape(p['planname'])}</title>
<style>
body{{font-family:Calibri,Arial,sans-serif;margin:2rem;color:#222}}
table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #ddd;padding:.5rem;vertical-align:top}}
th{{background:#f0f0f0;text-align:left}}
.badge{{color:#fff;font-weight:bold;font-size:.75rem;padding:1px 6px;border-radius:4px;margin-right:.4rem}}
.meta{{color:#666}}
</style></head><body>
<h1>{html.escape(p['planname'])}</h1>
<p class="meta">{p['fach']} · {p['kurs']} · {p['zeitraum']} · {p['schuljahr']}</p>
<p>{html.escape(p['lernsituation'])}</p>
<table><tr><th>Lernaufgabe</th><th>Beschreibung</th><th>Sozialform</th><th>Ressourcen</th><th>Arbeitszeit</th></tr>
{''.join(rows)}
</table>
<p class="meta">Arbeitszeit: 45/20 = Erarbeitung/Konsolidierung · 15/55/25 = Input/Erarbeitung/Konsolidierung</p>
</body></html>"""


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    try:
        plan = load(sys.argv[1])
    except json.JSONDecodeError as e:
        print(f"✖ Kein gültiges JSON: {e}")
        sys.exit(1)

    s_err = schema_fehler(plan)
    items = transform(plan) if "lernaufgaben" in plan else []
    f_err = fachliche_fehler(plan, items) if "plan" in plan else ["Block „plan“ fehlt"]

    hard = [e for e in s_err if not e.startswith("(Hinweis")]
    for e in s_err:
        print(("ℹ " if e.startswith("(Hinweis") else "✖ Schema: ") + e)
    for e in f_err:
        print(f"✖ {e}")
    # Hinweis, kein Fehler: Teams-Aufgabentitel dürfen höchstens 100 Zeichen haben (mit Nummer)
    for la in plan.get("lernaufgaben", []) or []:
        t = str(la.get("titel") or "").strip()
        if len(t) > 95:
            print(f"⚠ LA {la.get('nummer', '?')}: Titel hat {len(t)} Zeichen – höchstens 95 (Teams-Aufgabentitel max. 100 mit Nummer); kürzen, Rest in den Input")

    print()
    for i in items:
        print(f"[{STUFE_KUERZEL.get(i['Vertiefungsstufe'], '?'):>2}] {i['Anzeige']}")
        print(f"     {i['Sozialform']} · {i['Arbeitszeit']} · {i['AnzahlAuftraege']} Aufträge")

    if "--html" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--html") + 1])
        out.write_text(render_html(plan, items), encoding="utf-8")
        print(f"\nHTML-Vorschau: {out}")

    ok = not hard and not f_err
    print("\n✔ Importbereit" if ok else "\n✖ Nicht importierbar")
    print("ℹ Kompetenzcodes nach dem Import manuell gemäß Handlungskompetenzraster setzen.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
