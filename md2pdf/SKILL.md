---
name: md2pdf
description: >
  Rendert Markdown zu einem "schoenen" PDF (Typora-naher Look), auch mit
  PlantUML- und Mermaid-Bloecken. Nutze diesen Skill wenn der User aus einer .md-Datei ein PDF
  erzeugen will, Doku als PDF exportieren oder versenden moechte.
  Auch aktiv verwenden wenn der User sagt "mach ein PDF draus",
  "Markdown zu PDF", "Doku als PDF exportieren", o.ae.
  Trigger: /md2pdf.
---

# md2pdf -- Markdown zu "schoenem" PDF

Rendert eine Markdown-Datei ueber das gebundelte Shell-Script `md2pdf` (bash,
im Skill-Verzeichnis) zu einem PDF mit Typora-nahem Look.

**Pipeline:** Markdown -> HTML (CSS + SVG inline) -> PDF. Kein LaTeX noetig.
Laeuft unter macOS, Linux und FreeBSD. Je Schritt nimmt das Script, was da ist:

| Schritt | bevorzugt | sonst |
|---|---|---|
| Markdown -> HTML | `pandoc` | python-markdown (`import markdown`), ohne Mermaid |
| HTML -> PDF | headless Chrome `--print-to-pdf` | WeasyPrint |

Die Ausgabezeile nennt die verwendete Engine, z.B.
`PDF: doc.pdf (WeasyPrint, python-markdown)`. Auf
Servern ohne Chrome und pandoc laeuft so WeasyPrint mit python-markdown.

**Aufruf:** `"$SKILL_DIR/md2pdf" <input.md> [output.pdf] [--css <file>] [--no-mermaid] [--compact-tables] [--nowrap-first] [--engine auto|chrome|weasyprint]`

`$SKILL_DIR` ist das Base Directory dieses Skills (dort wo diese SKILL.md liegt).

```bash
# Standard: PDF neben die .md legen (gleicher Name, .pdf-Endung)
"$SKILL_DIR/md2pdf" docs/Datenmodell_Entwurf.md

# Expliziter Ausgabepfad
"$SKILL_DIR/md2pdf" docs/Review.md /home/mmuster/out/review.pdf

# Ohne Mermaid-Rendering (Bloecke bleiben als Code)
"$SKILL_DIR/md2pdf" docs/Review.md --no-mermaid

# Breite Tabellen (viele Spalten) auf eine Seite bringen
"$SKILL_DIR/md2pdf" docs/Prognose.md --compact-tables

# Eigenes CSS statt des eingebauten Stylesheets
"$SKILL_DIR/md2pdf" docs/Review.md --css my-style.css
```

**Wichtig:** Ohne `output.pdf` wird die neben der `.md` liegende `.pdf`
**ueberschrieben** (gleicher Basisname). Bei Bedarf expliziten Ausgabepfad angeben.

## Voraussetzungen

| Tool                | Pflicht | Paket / Installation                                  |
|---------------------|---------|-------------------------------------------------------|
| `pandoc` oder python-markdown | eins davon | pandoc: macOS `brew install pandoc`, FreeBSD `pkg install hs-pandoc`, Linux `apt/dnf install pandoc`; python-markdown: FreeBSD `pkg install py312-markdown` |
| Chrome / Chromium oder WeasyPrint | eins davon | Chrome: macOS Google Chrome, FreeBSD `pkg install chromium` (Binary heisst `chrome`), Linux `apt/dnf install chromium`; WeasyPrint: FreeBSD `pkg install py312-weasyprint dejavu`, Linux `apt install weasyprint` |
| `plantuml`          | nein    | macOS `brew install plantuml`, FreeBSD `pkg install plantuml graphviz`, Linux `apt install plantuml` (nur fuer ```plantuml-Bloecke) |
| `mmdc` (mermaid-cli)| nein    | `npm i -g @mermaid-js/mermaid-cli` (nur fuer ```mermaid-Bloecke) |
| `bash`              | ja      | FreeBSD `pkg install bash` (unter `/usr/local/bin/bash`) |

Fehlt `plantuml` oder `mmdc`, degradiert das Script sauber: Die Bloecke bleiben als
Code und es wird eine Warnung ausgegeben (kein Abbruch).

## Was funktioniert

- Tabellen, Code-Bloecke, Blockquotes gestylt (GitHub/Typora-artig)
- Inline-SVG (z.B. eingebettete ER-Diagramme) scharf im PDF
- PlantUML-Bloecke (```plantuml) via `plantuml` als SVG gerendert (wenn installiert),
  auch ohne pandoc
- Mermaid-Bloecke (```mermaid) via `mmdc` als SVG gerendert (wenn installiert)
- Plattformuebergreifender Font-Stack (macOS/Linux/BSD)

Links auf lokale Dateien (relativ, absoluter Pfad, `file:`) erscheinen im PDF als
normaler Text: anklickbar zeigten sie auf das temporäre Verzeichnis des Laufs bzw.
auf den Pfad der Quelle und führten ins Leere. Links mit anderem Schema (`http(s):`,
`mailto:`, `tel:`) und Anker im Dokument (`#…`) bleiben Links, Bilder sind nicht
betroffen. Ein Verweis auf ein anderes Dokument nennt deshalb dessen Titel oder
Dateinamen im Linktext, sonst bleibt im PDF nur ein Wort wie „hier“ stehen.

## Optionen

| Option         | Beschreibung                                        |
|----------------|-----------------------------------------------------|
| `--css <file>` | Eigenes Stylesheet statt des eingebauten            |
| `--no-mermaid` | Mermaid-Rendering ausschalten (Bloecke als Code)    |
| `--engine <e>` | `auto` (Default: Chrome, sonst WeasyPrint), `chrome` oder `weasyprint` erzwingen |
| `--compact-tables` | Tabellen mit 9.5pt-Schrift und engerem Padding, fuer breite Tabellen; wirkt auch zusammen mit `--css` |
| `--nowrap-first` | Erste Tabellenspalte nicht umbrechen, für kurze Kennungen (Gerät, Raum, Port); kombinierbar mit `--compact-tables` und `--css` |

Tabellenzellen brechen um (`td { overflow-wrap: break-word; }` im eingebauten CSS),
breite Tabellen bleiben so innerhalb der Seite. Die Spaltenbreite steuert bei pandoc
die Strichzahl je Spalte in der Trennzeile (`|------|--|`); `--compact-tables`
verkleinert nur die Schrift.

`--nowrap-first` nur bei kurzem Text in Spalte 1: steht dort ein langer Text, wird
die Tabelle breiter als die Seite und rechts abgeschnitten - deshalb ist das kein
Default mehr.

## Seitenumbrüche steuern

Was auf einer Seite zusammenbleiben muss (Frage und Antwortkasten auf einem
Arbeitsblatt, Überschrift und Inhalt), gemeinsam in ein `<div class="q">`
packen. Das eingebaute CSS setzt dafür `.q { break-inside: avoid; }`; mit
`--css` die Regel ins eigene Stylesheet übernehmen.

```markdown
<div class="q">

**3.** Wie viele Seiten hat ein Würfel?

<div class="box"></div>

</div>
```

- Die Leerzeilen innerhalb des `div` sind nötig, sonst liest pandoc den Inhalt
  nicht mehr als Markdown.
- `break-inside: avoid` nur am Antwortkasten reicht nicht: Chrome trennt dann
  zwischen Frage und Kasten.
- `break-after: avoid` an `p`, `table` oder `h2` wirkt im Druck von headless
  Chrome nicht.
- Nur kleine Einheiten gruppieren, je Teilaufgabe. Eine ganze Aufgabe in einem
  `.q` lässt halbleere Seiten zurück und macht das PDF länger.

## Env-Overrides

| Variable        | Zweck                                                       |
|-----------------|-------------------------------------------------------------|
| `MD2PDF_CHROME` | Pfad zur Chrome/Chromium-Binary erzwingen (wenn Auto-Discovery fehlschlaegt) |
| `MD2PDF_ENGINE` | Default fuer `--engine` |

## Troubleshooting

- **"Kein Chrome/Chromium gefunden"** -> Binary-Pfad per `MD2PDF_CHROME=<pfad>`
  setzen. Auf FreeBSD installiert `www/chromium` das Binary als `chrome`.
- **Chrome startet nicht als root / in einer Jail** -> das Script setzt auf
  Linux/FreeBSD bereits `--no-sandbox --disable-dev-shm-usage`. Bleibt es leer,
  Chrome-Version pruefen.
- **PlantUML-Diagramm bleibt als Code** -> die Warnung nennt Zeile und Ursache:
  Syntaxfehler, oder Graphviz (`dot`) fehlt. Ohne Graphviz `!pragma layout smetana`
  als zweite Zeile in den Block setzen.
- **Mermaid-Diagramm bleibt leer / als Code** -> `mmdc` installieren
  (`npm i -g @mermaid-js/mermaid-cli`). Auf Linux/FreeBSD nutzt `mmdc` intern
  Puppeteer-Chromium; das Script uebergibt automatisch eine Puppeteer-Config mit
  `--no-sandbox`. Notfalls `PUPPETEER_EXECUTABLE_PATH` auf das System-Chromium setzen.
- **WeasyPrint bricht mit Segfault ab** -> keine einzige Schrift installiert
  (`fc-list` leer). Das Script prueft das vorab; FreeBSD `pkg install dejavu`.
- **Fonts sehen haesslich aus** -> Noto/DejaVu-Fonts installieren
  (Linux `fonts-noto` / `dejavu`, FreeBSD `pkg install noto-basic dejavu`).
- **Fett erscheint mit Sternchen** (nur pandoc) -> ein gerades `"` vor oder nach `**` (direkt
  oder nur durch Satzzeichen getrennt) stoert pandocs Smart-Quotes, die
  Fettschrift bricht und die `**` stehen im PDF (z.B. `**„Zitat …":**`). Typografische Anfuehrungszeichen verwenden (`„…“`,
  `“…”`). Das Script warnt vor dem Rendern und nennt die betroffenen Zeilen.
