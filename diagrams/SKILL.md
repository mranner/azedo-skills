---
name: diagrams
description: >
  Diagramme als Text: Netzplan, Verkabelung und Topologie mit PlantUML; Abläufe,
  Sequenzen und Datenbankschemas mit Mermaid. Regeln für Farben, Kanten und
  Legende, Rendern und Prüfen. Auch bei "zeichne den Netzplan", "mach ein
  Ablaufdiagramm". Trigger: /diagrams.
---

# diagrams -- Netzpläne mit PlantUML, Abläufe mit Mermaid

`$SKILL_DIR` ist das Verzeichnis dieser SKILL.md.

## Werkzeug wählen

| Inhalt | Werkzeug |
|---|---|
| Netzplan, Verkabelung, Topologie, Räume, Funkstrecken | PlantUML-Deployment-Diagramm (`@startuml`) |
| VLAN- und IP-Plan, zusätzlich zum Netzplan | PlantUML nwdiag (`@startnwdiag`) |
| Ablauf, Sequenz, Datenbankschema | Mermaid (`flowchart`, `sequenceDiagram`, `erDiagram`) |

Quelle ist die Textdatei (`.puml`, `.mmd` oder Codeblock), das SVG liegt daneben und
wird nach jeder Änderung neu erzeugt. Dateiorte und projekteigene Regeln stehen in
der `CLAUDE.md` des Projekts.

## Netzpläne (PlantUML)

Ein neuer Netzplan beginnt als Kopie von `$SKILL_DIR/vorlage-topologie.puml`: Sie
setzt Farben, Abstände, Symbole und Legende.

| Farbe | Verwendung |
|---|---|
| `#E8F4FB;line:29A9E1` | Standard (per `skinparam rectangle`) |
| `#E8F0FF;line:3366CC` | Firewall, Gateway |
| `#FFF3E0;line:E08020` | extern: Internet, Provider-Übergabe, Cloud-Server |
| `#F2F2F2;line:999999;text:777777` | Gerät außer Betrieb |

Symbole (OpenIconic): Firewall `<&shield>`, Router `<&transfer>`, Switch
`<&grid-three-up>`, Access Point und Funk `<&wifi>`, NAS `<&hard-drive>`,
BLE-Gateway `<&bluetooth>`, extern `<&globe>` bzw. `<&cloud>`.

**Kanten:** durchgezogen (`--`) = Kupfer oder Glasfaser, gestrichelt (`..`) =
Funkstrecke, und nur diese. Pfeil (`->`) = Zugriff über das Internet, doppelt
(`==`) = redundante Kopplung. Jedes Diagramm hat eine Legende (`legend right`).

**Stolperfallen:**

- Jeder Rahmen bekommt eine eigene Kennung (`frame "Rack" as r1`). Ohne sie legt
  PlantUML gleichnamige Rahmen zu einem zusammen.
- Kanten mit der Standardführung zeichnen: `skinparam linetype ortho` legt Kanten
  übereinander.
- nwdiag steht in eigenen Tags. In `@startuml` bricht es ab, und die Fehlerzeile
  zeigt nur auf das Ende:

  ```
  # FALSCH:  @startuml / nwdiag { … } / @enduml
  # → Some diagram description contains errors   (Zeile des letzten } bzw. @enduml)
  # RICHTIG: @startnwdiag / nwdiag { … } / @endnwdiag
  ```

- In nwdiag steht jedes Gerät in einer eigenen Zeile. `a; b;` in einer Zeile ist
  ein Syntaxfehler mit derselben Meldung.
- Den Fehlertext im Klartext zeigt `plantuml -ttxt <datei>.puml`.

PlantUML ist ein Java-Programm: Homebrew bringt Java mit, auf FreeBSD zieht
`graphics/plantuml` ein OpenJDK nach. Deployment-Diagramme brauchen zusätzlich
Graphviz (`dot`), nwdiag und Sequenzen nicht. Homebrew installiert es mit, der
FreeBSD-Port nicht. Fehlt `dot`, endet `plantuml` trotzdem mit Exit 0 und schreibt
`Cannot find Graphviz` als Bild ins SVG. Ohne Graphviz deshalb die eingebaute
Layout-Engine nehmen, als zweite Zeile der Datei: `!pragma layout smetana`.

## Abläufe und Schemas (Mermaid)

- Größere Flowcharts mit ELK-Layout, im Kopf des Diagramms:

  ```
  ---
  config:
    layout: elk
  ---
  flowchart TD
  ```

- Zeilenumbruch in einem Knoten einheitlich mit `<br/>`.
- Export: `mmdc -i <datei>.mmd -o <datei>.svg`. In Markdown, das über `md2pdf`
  zum PDF wird, rendert der Skill ```` ```mermaid ````-Blöcke selbst.

## Prüfen

1. Rendern: `plantuml -tsvg <datei>.puml` bzw. `mmdc` läuft ohne Fehlermeldung,
   und `grep -c 'Cannot find Graphviz' <datei>.svg` ergibt 0.
2. Bild ansehen: zusätzlich PNG erzeugen (`plantuml -tpng`, `mmdc -o <datei>.png`)
   und lesen. Geprüft wird: keine überlappenden Kanten oder Beschriftungen,
   Farben und Kantenstil nach den Regeln oben, Legende vorhanden.
3. Beim Umbau eines bestehenden Diagramms Knoten und Verbindungen zählen und mit
   der alten Fassung vergleichen - eine fehlende fällt im Bild nicht auf. Dazu je
   Gerät Rahmen (Rack), Raum und Blocktitel gegen eine zweite Quelle prüfen (Wiki,
   Live-System, Original-Plan): Fehler der alten Fassung übernimmt der Umbau
   sonst mit, und die Zählung stimmt trotzdem.

Fertig, wenn jedes geänderte Diagramm rendert, als Bild geprüft ist, das SVG neben
der Quelle liegt und beim Umbau die Zahl der Verbindungen stimmt sowie Rahmen, Raum
und Blocktitel jedes Geräts mit der zweiten Quelle übereinstimmen.
