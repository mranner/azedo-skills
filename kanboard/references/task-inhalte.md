# Task-Inhalte - Subcommands

**Inhalt:** Datei anhängen · Kommentare (lesen, hinzufügen, ändern, löschen) · Anhänge (auflisten, herunterladen, löschen, ersetzen) · Handoff-Feld · Teilaufgaben · Task-Verbindungen · Tags (Kimai- und Jira-Verknüpfung)

Kommentare, Anhänge, Teilaufgaben, Verknüpfungen, Tags und das Handoff-Feld.
Aufruf durchgehend `python3 "$SKILL_DIR/kanboard" <subcommand>`.

### Datei anhaengen

```bash
python3 "$SKILL_DIR/kanboard" attach-file <task_id> --file /absoluter/pfad/zur/datei
```

### Kommentare lesen

```bash
python3 "$SKILL_DIR/kanboard" get-comments <task_id>
```

Jeder Eintrag trägt ein Feld `ref` (`K1`, `K2`, …) - die laufende Nummer in der
Reihenfolge des UI. Beim Referenzieren `K2 Michael, 09.09. 14:12: "…" (4471)`
schreiben, nie die nackte ID (siehe SKILL.md, "Teilaufgaben und Kommentare
benennen").

### Kommentar hinzufuegen

```bash
python3 "$SKILL_DIR/kanboard" add-comment <task_id> --text "<text>" [--user <username>]
python3 "$SKILL_DIR/kanboard" add-comment <task_id> --file <pfad> [--user <username>]
```

Ohne `--user` wird der `default_user` aus `instance.json` verwendet (gesetzt via `setup --default-user`).

`--text` und `--file` schliessen einander aus, eines von beiden ist noetig. Bei
laengeren Kommentaren (Tabellen, Codebloecke, mehrere Absaetze) `--file` nehmen:
`--text "$(cat datei.md)"` schickt den Inhalt durch die Shell, wo Backticks, `$`
und Anfuehrungszeichen ausgewertet werden.

### Kommentar aendern

```bash
python3 "$SKILL_DIR/kanboard" update-comment <comment_id> --text "<neuer text>"
python3 "$SKILL_DIR/kanboard" update-comment <comment_id> --file <pfad>
```

`--text` und `--file` verhalten sich wie bei `add-comment` - sie schliessen
einander aus, eines von beiden ist noetig, und fuer laengeren Markdown ist
`--file` der sichere Weg.

### Kommentar loeschen

```bash
python3 "$SKILL_DIR/kanboard" remove-comment <comment_id>
```

### Anhaenge auflisten

```bash
python3 "$SKILL_DIR/kanboard" list-files <task_id>
```

### Anhang herunterladen

```bash
python3 "$SKILL_DIR/kanboard" download-file <file_id> [--output /pfad/zur/datei | /pfad/zum/verzeichnis]
```

Ohne `--output` wird die Datei unter `.tmp/` gespeichert. Ist `--output` ein
Verzeichnis, landet sie dort unter dem Dateinamen des Anhangs.

### Anhang loeschen

```bash
python3 "$SKILL_DIR/kanboard" remove-file <file_id>
```

`file_id` erhaelt man via `list-files`.

### Anhang ersetzen

```bash
python3 "$SKILL_DIR/kanboard" replace-file <task_id> --file /absoluter/pfad/zur/datei
```

Zum Aktualisieren eines Anhangs `replace-file` statt `remove-file` plus `attach-file`:
es hängt die neue Fassung an und entfernt danach **alle** älteren Anlagen mit demselben
Dateinamen (`removed` im Ergebnis). Scheitert der Upload, bleiben die alten unberührt.
Scheitert das Entfernen, steht die neue Fassung schon am Task; die übrig gebliebenen
IDs stehen in `failed`, Exit-Code 1.

### Handoff-Feld (TaskHandoff-Plugin)

Auf der Kanboard-Instanz ist das Plugin **TaskHandoff** installiert: es speichert pro Task
ein Handoff-Dokument (Volltext, Markdown) in einer eigenen aufklappbaren „Handoff"-Sektion
auf der Task-Seite (Spalte `content` als `LONGTEXT`, keine Laengengrenze — anders als
Task-Metadata mit `VARCHAR(255)`). Der Handoff ist **nicht** die Beschreibung, **nicht** ein
Kommentar und **nicht** ein Anhang, sondern ein eigenes Feld. Ein Handoff pro Task (erneutes
`set-handoff` ueberschreibt).
Eine leere Eingabe lehnt `set-handoff` mit Exit-Code 1 ab, geloescht wird nur per
`remove-handoff`. Zum Aendern eines Abschnitts `patch-handoff` nehmen: kommt der alte
Text nicht genau einmal vor oder bliebe der Handoff leer, bricht es mit Exit-Code 1 ab
und schreibt nichts. Gesucht wird byte-genau, ein abschliessender Zeilenumbruch der
Datei zaehlt mit - die Dateien mit `printf '%s'` oder dem Write-Tool anlegen.
`get-task` liefert das Feld nicht, gelesen wird es per `get-handoff`.

```bash
# Handoff setzen (Text aus Datei ODER direkt)
python3 "$SKILL_DIR/kanboard" set-handoff <task_id> --file /pfad/handoff.md
python3 "$SKILL_DIR/kanboard" set-handoff <task_id> --value "# Titel ..."

# Handoff auslesen (roher Markdown-Text auf stdout, oder in Datei)
python3 "$SKILL_DIR/kanboard" get-handoff <task_id>
python3 "$SKILL_DIR/kanboard" get-handoff <task_id> --output /pfad/handoff.md

# Handoff teilweise aendern (alter Text muss genau einmal vorkommen)
python3 "$SKILL_DIR/kanboard" patch-handoff <task_id> --old-file /pfad/alt.md --new-file /pfad/neu.md

# mehrere Stellen in einem Aufruf: JSON-Liste, der Reihe nach angewendet,
# jede alte Stelle genau einmal im Text, wie er nach der vorigen Ersetzung steht
python3 "$SKILL_DIR/kanboard" patch-handoff <task_id> --edits-file /pfad/edits.json

# Handoff entfernen
python3 "$SKILL_DIR/kanboard" remove-handoff <task_id>
```

**Inhalt eines Handoffs:** Der naechste Bearbeiter arbeitet die "naechsten Schritte"
woertlich ab. Eine Aussage ueber Daten ("im Klon fehlt Termin X") nennt deshalb die
Pruefung, auf der sie beruht ("laut iCal-Diff vom <Datum>"), oder steht als
**ungeprueft** da. Loest der Handoff einen Plan aus einem Kommentar ab, nennt er diesen
Kommentar (`K2 … (4471)`) - sonst stehen zwei Plaene am Task, und welcher gilt, ist
nicht zu erkennen.

Die Ablage im Handoff-Feld ist im handoff-Skill eine bewusst gewaehlte **Alternative** zur
lokalen `.md`-Datei (Default bleibt die Datei) — siehe handoff-Skill.

### Teilaufgaben auflisten

```bash
python3 "$SKILL_DIR/kanboard" list-subtasks <task_id>
```

Jeder Eintrag trägt ein Feld `ref` (`T1`, `T2`, …) - die laufende Nummer in der
Reihenfolge des UI. Beim Referenzieren `T3 "Log-Rotation umstellen" (812)`
schreiben, nie die nackte ID (siehe SKILL.md, "Teilaufgaben und Kommentare
benennen").

### Teilaufgabe erstellen

```bash
python3 "$SKILL_DIR/kanboard" create-subtask <task_id> --title "<titel>" [--owner <username>]
```

### Teilaufgabe aendern

```bash
python3 "$SKILL_DIR/kanboard" update-subtask <subtask_id> --task-id <task_id> \
  [--title "<titel>"] [--owner <username>] [--status <0|1|2>]
```

Status: 0=Todo, 1=In Progress, 2=Done

### Teilaufgabe loeschen

```bash
python3 "$SKILL_DIR/kanboard" remove-subtask <subtask_id>
```

### Task-Verbindungen (interne Links)

Kanboard kann zwei Tasks ueber "interne Verbindungen" verknuepfen (z.B. "relates to", "is a child of", "blocks"). Diese Link-Typen sind instanzweit definiert.

**Verfuegbare Link-Typen auflisten** (immer zuerst, um das richtige Label/ID zu finden):

```bash
python3 "$SKILL_DIR/kanboard" list-links
```

Die `label`-Werte sind die im Kanboard gespeicherten (meist englischen) Bezeichnungen -- die deutsche Oberflaeche uebersetzt sie nur bei der Anzeige. Fuer `--link` das Label aus dieser Liste oder die numerische `id` verwenden.

Zuordnung deutsche UI → gespeichertes Label auf der azedo-Instanz: **"gehört zu" == "relates to"** (link_id 1, symmetrisch). Fuer eine echte Eltern-/Kind-Beziehung stattdessen `is a child of` / `is a parent of` (link_id 6/7).

**Verbindungen eines Tasks anzeigen:**

```bash
python3 "$SKILL_DIR/kanboard" list-task-links <task_id>
```

**Zwei Tasks verknuepfen:**

```bash
python3 "$SKILL_DIR/kanboard" create-task-link <task_id> <opposite_task_id> --link "<label|id>"
```

Richtung beachten: `create-task-link A B --link "is a child of"` bedeutet **"A is a child of B"**. Die Gegenrichtung (opposite link) wird von Kanboard automatisch am anderen Task angelegt. Beispiel:

```bash
python3 "$SKILL_DIR/kanboard" create-task-link 4366 4296 --link "relates to"
```

**Verbindung loeschen:**

```bash
python3 "$SKILL_DIR/kanboard" remove-task-link <task_link_id>
```

Die `task_link_id` (Feld `id`) stammt aus `list-task-links`.

### Tags (Schlagworte)

Tags sind farbige Schlagworte am Task (in der Kanboard-Oberflaeche sichtbar,
projektuebergreifend durchsuchbar). `setTaskTags` legt unbekannte Tags automatisch
am Projekt an — ein separater Anlage-Schritt entfaellt.

```bash
# Tags eines Tasks anzeigen (Liste der Namen)
python3 "$SKILL_DIR/kanboard" get-tags <task_id>

# ALLE Tags ersetzen (Komma-separiert; leerer Wert entfernt alle)
python3 "$SKILL_DIR/kanboard" set-tags <task_id> --tags "Doku,dringend"

# einen Tag ergaenzen, ohne bestehende zu ueberschreiben
python3 "$SKILL_DIR/kanboard" add-tag <task_id> --tag "dringend"

# einen Tag entfernen
python3 "$SKILL_DIR/kanboard" remove-tag <task_id> --tag "dringend"
```

**Achtung:** `set-tags` ersetzt den **gesamten** Tag-Satz. Zum Ergaenzen `add-tag`
verwenden (liest bestehende Tags und schreibt sie mit zurueck).

#### Kimai-Verknuepfung: `kimai:<shortcut>`-Tag

Ein Tag der Form `kimai:<shortcut>` verknuepft den Task mit einem Kimai-Shortcut
(Key aus `.claude/kimai-shortcuts.json`). `cr` hebt ihn als eigenes Feld `kimai`
heraus — damit steht der Zeiterfassungs-Kontext direkt im CR-Kontext, und spaetere
Buchungen koennen den richtigen Shortcut automatisch waehlen.

```bash
# Kimai-Shortcut am Task hinterlegen (ersetzt einen bereits vorhandenen kimai:*-Tag)
python3 "$SKILL_DIR/kanboard" set-kimai <task_id> --shortcut acme-it-support
```

Genau **ein** Kimai-Shortcut pro Task: `set-kimai` entfernt einen evtl. schon
vorhandenen `kimai:*`-Tag, bevor der neue gesetzt wird. Wann der Tag gesetzt wird,
regelt der Abschnitt [Kimai-Präfix](../SKILL.md#kimai-präfix).

#### Jira-Verknuepfung: `jira:<KEY>`-Tag

Ein Tag der Form `jira:<KEY>` verknuepft den Task mit einem **Jira-Issue** (z.B.
`jira:OPS-69`, `jira:PROJ-1762`). `cr` hebt ihn als eigenes Feld `jira` heraus —
damit steht der Jira-Bezug direkt im CR-Kontext und der `jira`-Skill kann auf dem
Issue arbeiten (`issue`/`comment`/`transition`/`attach` …), ohne dass der Key erneut
genannt werden muss. Analog zu `kimai:` und ohne Kollision mit dem CR-Commit-Prefix.

```bash
# Jira-Issue am Task hinterlegen (ersetzt einen bereits vorhandenen jira:*-Tag)
python3 "$SKILL_DIR/kanboard" set-jira <task_id> --key OPS-69
```

Genau **ein** Jira-Key pro Task: `set-jira` entfernt einen evtl. schon vorhandenen
`jira:*`-Tag, bevor der neue gesetzt wird (Key wird auf Grossschreibung normiert).
