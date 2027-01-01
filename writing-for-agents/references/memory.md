# Memory: Einträge prüfen und verlagern

Ablauf für `/writing-for-agents memory`: das Memory des aktuellen Projekts
durchsehen und jeden Eintrag dorthin legen, wo er am besten greift. Jedes Projekt
hat je Rechner ein eigenes Memory; der Pfad steht im System-Prompt, sonst
`~/.claude/projects/<projekt>/memory/`.

Kosten verursacht vor allem der Index: `MEMORY.md` lädt in jeder Sitzung, die
einzelne Datei erst bei Bedarf. Erst Vorschlag, Verschieben und Löschen nach OK.

Inhalt: 1. Bestand · 2. Einordnen · 3. Belegen · 4. Vorschlag · 5. Umsetzen ·
6. Prüfen

## 1. Bestand

`MEMORY.md` und **alle** Memory-Dateien vollständig lesen. Die Indexzeile allein
verrät nicht, was nur in der Datei steht.

Fertig, wenn jede Datei gelesen ist und Dateien ohne Indexzeile sowie Zeilen ohne
Datei notiert sind.

## 2. Einordnen

Jeder Eintrag bekommt genau ein Ziel:

| Inhalt | Ziel |
|---|---|
| steht schon im Wiki, in einem Skill oder in der `CLAUDE.md` | löschen |
| erledigtes Vorhaben, überholter Stand | löschen |
| Server, Dienste, Zugänge, Hauskonventionen | Wiki, nach dem Aufnahmefilter des Skills `wiki` |
| Bedienung eines Skills, die jeder Nutzer braucht | der Skill |
| Regeln für die Arbeit an einem Repo | `CLAUDE.md` dieses Repos |
| persönliche Regeln eines Skills (Mailstil, Triage) | dessen Config oder Profil außerhalb des Repos |
| Arbeitsweise und Korrekturen des Users, bewusste Entscheidungen („nicht mehr melden") | bleibt im Memory |

- **Korrekturen vorsichtig behandeln:** Steht die Regel zwar woanders, wird dort
  aber nur auf Verweis gelesen, und hat der User sie mehrfach eingefordert, bleibt
  eine kurze Indexzeile. Das gilt auch für Sperren mit hohem Schaden (Adressen, die
  nie blockiert werden dürfen).
- **Personen, Kunden und Infrastruktur** nie in einen Skill eines öffentlichen
  Repos verschieben.
- **Ähnliche Einträge** zum selben Thema zusammenlegen.

Fertig, wenn jeder Eintrag ein Ziel hat.

## 3. Belegen

Memorys hat meist der Agent geschrieben, sie können falsch oder veraltet sein.

- **„Steht schon dort":** die Zielstelle öffnen und Satz für Satz vergleichen. Ein
  Treffer bei der Stichwortsuche genügt nicht. Was am Ziel fehlt, kommt auf die
  Liste der Ergänzungen.
- **Fakten über Systeme:** vor der Übernahme lesend am System prüfen. Widerlegtes
  wird gelöscht, nicht verschoben.
- **Ausnahmen:** Schränkt ein Eintrag eine Regel der `CLAUDE.md` ein, gehört die
  Ausnahme dorthin, bevor der Eintrag verschwindet.

Fertig, wenn jede geplante Löschung eine Fundstelle oder einen Grund hat.

## 4. Vorschlag

Dem User als Tabelle je Ziel vorlegen: löschen (mit Fundstelle), verschieben (mit
Ziel), bleibt. Dazu die Größe von `MEMORY.md` vorher und geschätzt nachher.

Fertig, wenn der User die Liste freigegeben hat.

## 5. Umsetzen

Zuerst am Ziel ergänzen, dann Memory-Datei und Indexzeile löschen. Für Wiki und
Skills gelten deren eigene Schreib- und Release-Regeln.

## 6. Prüfen

1. Jede Indexzeile zeigt auf eine Datei, jede Datei hat eine Indexzeile.
2. Jeder gelöschte Inhalt steht am Ziel oder mit Grund auf der freigegebenen Liste.
3. Wiki betroffen: `lint` ohne Fehler. Skill betroffen: `lint-skills.py`.
4. Abweichungen vom Vorschlag und widerlegte Einträge dem User nennen.

Fertig, wenn alle vier Punkte erfüllt und die geänderten Repos committet sind.
