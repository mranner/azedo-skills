---
name: kanboard
description: >
  Kanboard via JSON-RPC: Tasks anlegen, verschieben, kommentieren, Subtasks,
  Tags, Handoff, Dateien; Projekte und Mitglieder. Auch bei "leg mir ein
  Ticket an" und sobald eine CR-Nummer fällt ("CR4326"), auch bei Commit oder
  Zeiterfassung - der Skill legt das Präfix fest. Auch bei "dampf den Task
  ein". Trigger: /kanboard.
---

# kanboard -- Kanboard Task-Verwaltung

Tasks werden über das gebündelte Script `kanboard` (Python ≥3.9, nur Stdlib, im Skill-Verzeichnis) verwaltet.

**Aufruf:** `python3 "$SKILL_DIR/kanboard" <subcommand> [options]`

`$SKILL_DIR` ist das Base Directory dieses Skills (dort wo diese SKILL.md liegt).

## Setup

Beim ersten Einsatz (oder wenn sich Projekte/User ändern) `setup` ausführen:

```bash
python3 "$SKILL_DIR/kanboard" setup --default-user <username>
```

Das schreibt `instance.json` ins Skill-Verzeichnis mit allen Projekten, Swimlanes, Spalten und Usern. `--default-user` legt fest, welcher Kanboard-User als Absender für Kommentare verwendet wird (wenn kein `--user` angegeben).

Falls `instance.json` nicht existiert, zuerst `setup` ausführen.

`instance.json` **nicht selbst roh parsen** — `list-projects`, `list-columns
--project <name|id>` und `list-users` liefern IDs und Namen, `get-task` zusätzlich
Spalte, Swimlane und Owner im Klartext. Schema und Config-Quelle (`.env`-Reihenfolge):
`references/setup.md`.

## Subcommands

Das Script kennt 59 Subcommands. Hier stehen die häufigsten Aufrufe; die
vollständige Referenz liegt daneben und wird bei Bedarf gelesen:

| Datei | Inhalt |
|---|---|
| `references/tasks.md` | Task anlegen, anzeigen, ändern, verschieben, schließen, löschen, auflisten, suchen, eigene Tasks |
| `references/task-inhalte.md` | Kommentare, Anhänge, Teilaufgaben, Verknüpfungen, Tags, Handoff-Feld |
| `references/projekte.md` | Projekte anlegen und löschen, Mitglieder und Rollen, Gruppen, Spalten und User auflisten |
| `references/setup.md` | Config-Quelle (`.env`), Schema von `instance.json` |
| `references/compact.md` | Task eindampfen: Beschreibung, Handoff und Kommentare kürzen |

`python3 "$SKILL_DIR/kanboard" <subcommand> --help` listet die Optionen eines
Subcommands direkt aus dem Script - schneller als Nachschlagen, und nie veraltet.

### Die häufigsten Aufrufe

```bash
# Task anlegen
python3 "$SKILL_DIR/kanboard" create-task --project <name|id> --title "..." [--description "..." | --description-file <pfad>] [--column <name>] [--owner <username>] [--due YYYY-MM-DD] [--start YYYY-MM-DD]

# Task anzeigen (inkl. column_title, swimlane_name, owner_username)
python3 "$SKILL_DIR/kanboard" get-task <task_id>

# Task erledigen -- Spalte wechseln, NICHT close-task (siehe Sicherheitsregeln)
python3 "$SKILL_DIR/kanboard" move-task <task_id> --column erledigt

# Kommentar anlegen
python3 "$SKILL_DIR/kanboard" add-comment <task_id> (--text "..." | --file <pfad>)

# Abschnitt in Beschreibung bzw. Handoff ersetzen -- patchen statt komplett neu setzen
# (alter Text muss genau einmal vorkommen; mehrere Stellen in einem Aufruf per
# --edits-file mit JSON-Liste [{"old": ..., "new": ...}], scheitert eine, bleibt alles)
python3 "$SKILL_DIR/kanboard" patch-description <task_id> --old-file <pfad> --new-file <pfad>
python3 "$SKILL_DIR/kanboard" patch-handoff <task_id> --edits-file <pfad.json>

# Fälligkeits- bzw. Startdatum setzen (leerer Wert löscht es)
python3 "$SKILL_DIR/kanboard" update-task <task_id> [--due YYYY-MM-DD] [--start "YYYY-MM-DD HH:MM"]

# Task in ein anderes Projekt verschieben
python3 "$SKILL_DIR/kanboard" move-project <task_id> --project <name|id> [--column <name>]

# irgendwo suchen (Titel + Beschreibung + Kommentare)
python3 "$SKILL_DIR/kanboard" search "<stichwort>" --all --in description,comment --brief

# eigene offene Tasks über alle Projekte
python3 "$SKILL_DIR/kanboard" my-tasks
```

`move-task` wechselt die **Spalte innerhalb** des Projekts, `move-project` das
**Projekt**. Ein `move-task --project <fremdes Projekt>` wird intern an
`move-project` weitergereicht, weil Kanboard den Positionswechsel über
Projektgrenzen hinweg nicht ausführt.

## Teilaufgaben und Kommentare benennen

Im Kanboard-UI haben Teilaufgaben und Kommentare **keine sichtbare ID**. Eine
nackte Zahl aus der API ist dort also nicht auffindbar. Jede Referenz in einer
Ausgabe trägt deshalb das, was im UI zu sehen ist, und die ID nur nachgestellt
in Klammern:

- Teilaufgabe: `T3 "Log-Rotation umstellen" (812)`
- Kommentar: `K2 Michael, 09.09. 14:12: "…Rollout zweite Tranche…" (4471)`

Titel auf ~40 Zeichen kürzen, beim Kommentar Autor, Tag und Uhrzeit sowie die
ersten ~50 Zeichen des Textes.

`T<n>` und `K<n>` kommen als Feld `ref` aus `list-subtasks` bzw. `get-comments` -
nicht selbst zählen, sonst wandert die Nummer zwischen zwei Aufrufen. Sie
entspricht der Reihenfolge im UI: Teilaufgaben sortiert Kanboard nach
`position`, Kommentare nach Erstellzeit, beide aufsteigend
(`SubtaskModel::getQuery()` und `CommentModel::getAll()`).

**Vorbehalt bei Kommentaren:** Die Sortierrichtung ist im UI pro Benutzer
umkehrbar (`KEY_COMMENT_SORTING_DIRECTION`, Default aufsteigend), die API liefert
immer aufsteigend. Steht sie auf absteigend, steht K1 im UI unten - die
Nummerierung bleibt "ältester Kommentar = K1".

Einen Permalink gibt es nur für Kommentare, über das Link-Icon am Kommentar:
`…/kanboard/?controller=TaskViewController&action=show&task_id=<task_id>#comment-<id>`
(office.azedo.at läuft ohne URL-Rewrite). Nur auf Nachfrage ausgeben - in einer
Aufzählung macht er jede Zeile unlesbar.

## Sicherheitsregeln

Diese fünf Regeln gelten unabhängig davon, welche Referenzdatei gelesen wurde:

- **"Task erledigen" heißt `move-task --column erledigt`.** Tasks werden im
  Regelfall nur in der Spalte "erledigt" geschlossen. `close-task` nur
  ausführen, wenn der User es ausdrücklich verlangt - sonst nachfragen.
  (`close-task` ist per `open-task` umkehrbar.)
- **`remove-task` ist nicht umkehrbar** - Kommentare, Anhänge und Teilaufgaben
  gehen mit. Ohne `--force` zeigt der Aufruf nur, was getroffen wäre, und
  bricht mit Exit-Code 1 ab; erst der zweite Aufruf mit `--force` löscht.
  Löschen ist die Ausnahme für Duplikate und Fehlanlagen. Ein erledigter Task
  wird **nie** gelöscht, nur weil er fertig ist.
- **`remove-project --force` löscht die enthaltenen Tasks mit.** Ohne `--force`
  bricht es ab, solange Tasks im Projekt liegen.
- **Rechte-Entzug: erst prüfen, woher der Zugriff kommt.** `remove-project-user`
  entfernt nur **direkte** Mitgliedschaften und bleibt bei gruppenbasiertem
  Zugriff wirkungslos (Rückgabe `false`, dazu ein `hint`). Vorher
  `list-project-users` lesen: `via_group_candidates` nennt mögliche Gruppen,
  ist aber ein Verdacht, kein Nachweis — die Zuordnung Projekt->Gruppe ist über
  die API nicht lesbar. `removeGroupMember` wirkt
  umgekehrt **gruppenweit** - vor dem Entzug auflisten, welche Projekte der
  Gruppe zugeordnet sind, sonst verliert der User mehr als gemeint.
- **Zustandsändernde Aufrufe einzeln absetzen.** `move-task`, `close-task`,
  `remove-task` und `remove-project` gehören nicht mit weiteren Subcommands in eine
  Shell-Befehlskette. Schlägt ein vorangehender Aufruf fehl - ein falsch erinnerter
  Parametername genügt -, läuft die Kette weiter und der Task wird trotzdem
  geschlossen: die Begründung, die der Kommentar davor tragen sollte, fehlt dann im
  Task. Das Ergebnis eines Aufrufs prüfen, bevor der nächste folgt; die
  Rückfrage-Regel zu `close-task` trägt nur, wenn beim Schließen auch stimmt, was
  vorher passiert sein sollte.

## Kurzform: `new` / `neu`

`/kanboard new [[<user>@]<projekt>] <text>` (gleichwertig `neu`) legt einen Task an,
z.B. `/kanboard neu dagmar@azedo Text` oder `/kanboard neu dagmar@ Text`:

- **Projekt:** Das erste Wort nach `new` ist nur dann das Projekt, wenn es
  (case-insensitiv) einem Namen aus `list-projects` entspricht - sonst gehört
  es zum Text. Ohne Projekt gilt das Projekt des aktiven CR-Kontexts. Kein
  CR-Kontext, oder mehrere CRs aus verschiedenen Projekten: nachfragen.
- **User:** Ein Präfix `<user>@` setzt den Owner (`--owner`). Abgleich
  (case-insensitiv) gegen `list-users`: Username (`dmandl`) oder Vorname aus
  dem Klarnamen (`dagmar`). Kein oder kein eindeutiger Treffer: nachfragen.
  Leeres Projekt nach dem `@` (`dagmar@`) heißt Projekt aus dem CR-Kontext.
  Ohne Präfix gilt der `default_user`.
- **Titel und Beschreibung:** Titel als Handlung aus dem Text ableiten (Regeln
  unter Workflow). Die Beschreibung wird ein **Arbeitsauftrag** mit den
  Abschnitten **Ziel** (worum es geht, 1-3 Sätze), **Offen** (was fehlt bzw.
  vom Absender kommt), **Umsetzung** (Schritte, Verweis auf einen vorhandenen
  Wiki-Ablauf) und **Rückmeldung** (an wen), sobald es Material dafür gibt:
  - **Mail im Text** (Kopfzeilen wie `Von:`, `Betreff:`, `Message-ID:` oder
    Anrede und Grußformel): dazu die Herkunft in einem Satz (Absender, Datum).
    Signatur, Disclaimer und Social-Links fallen weg.
  - **Session-Kontext zum Thema** (vorangegangene Analyse, Befund,
    Mailverlauf): der eingegebene Text wird das Ziel, dazu **Anlass** (Fall,
    Herkunft, Datum) und **Befunde** mit Beleg (Code-Stelle, Datensatz,
    Log-Zeile); die Umsetzung nennt je Schritt die Prüfung.

  Unverändert in die Beschreibung geht nur Text ohne Mail und ohne Bezug zur
  Session.
- **Workflow-Schritt 0 gilt auch hier**, als stille Prüfung: Ist aus dem Text
  eine Handlung erkennbar, direkt anlegen, ohne Rückfrage zu Titel oder
  Beschreibung, dann die URL melden; Korrekturen danach per `update-task`.
  Ist keine Handlung erkennbar, nachfragen statt anlegen.

## Kurzform: `compact`

`/kanboard compact <task_id>` dampft einen Task ein: Beschreibung und Handoff
knapper, bei mehr als 10 Kommentaren auch diese zu einem zusammengefasst. Erst
Vorschlag, Schreiben nach OK; das Löschen der Original-Kommentare braucht ein
zweites, eigenes OK. Ablauf: `references/compact.md`.

Liefert `cr` ein Feld `hint` (Beschreibung und Handoff über 15.000 Zeichen oder
mehr als 10 Kommentare), dem User `compact` vorschlagen.

## Workflow

0. **Ist ein Task das richtige Mittel?** Ein Task steht für eine Handlung (Konfigänderung, Quellcodeänderung, Einrichtung, Klärung mit Dritten), nicht für Dokumentation. Folgt aus einem Befund keine Handlung, gehört er ins Wiki (`/wiki`) oder in die Doku des Projekts. Das gilt besonders für Nebenbefunde beim Abschließen eines Tasks: nicht als Ablage in neue Tasks auslagern.
1. Parameter aus der Nutzeranfrage ableiten (Projekt, Titel, Beschreibung, Zuweisung, Spalte). Beschreibung = was zu tun ist, nicht was jemand geschrieben hat.
2. **Titel kurz halten** -- max. ~60 Zeichen. Details in die Beschreibung. Klare, allgemein verständliche Abkürzungen sind erlaubt (z.B. "Netzwerk" statt "Netzwerkproblem", "DB" für Datenbank). Keine selbst erfundenen oder unüblichen Abkürzungen.
3. Wenn nicht eindeutig: nachfragen.
4. Befehl zusammenbauen und ausführen.
5. Ergebnis (Task-ID, URL, Status) dem User melden.

## Task-URL

Nach Anlage oder Änderung dem User die URL anzeigen. Die Basis-URL ergibt sich aus `KANBOARD_URL` (ohne `/jsonrpc.php`):

`<KANBOARD_BASE>/?controller=TaskViewController&action=show&task_id=<ID>&project_id=<PID>`

## Hinweise

- **Config-Quelle:** `KANBOARD_ENV`, sonst `.env` im Arbeitsverzeichnis (nur mit
  `KANBOARD_*`-Schlüssel), sonst `~/.env`. Bei `KANBOARD_URL not set in <pfad>`
  siehe `references/setup.md`.
- **`Errno 65 No route to host` am Mac, obwohl `curl` die URL erreicht:** Dem
  Homebrew-Python fehlt die macOS-Freigabe für das lokale Netzwerk, die Kanboard-URL
  zeigt auf eine LAN-Adresse. Sofort weiter mit `/usr/bin/python3 "$SKILL_DIR/kanboard" …`;
  die Freigabe (Datenschutz → Lokales Netzwerk) erteilt der User.
- Dateipfade für `attach-file` müssen absolut sein.
- Temporäre Dateien (Downloads, Optimierungen etc.) gehören ins Projekt-Verzeichnis `.tmp/`, **nicht** in `$SKILL_DIR/.tmp/`. Das Skill-Verzeichnis darf nicht als Arbeitsverzeichnis verwendet werden.
- Fehlt `.tmp/`, mit `mkdir -m 700 .tmp` anlegen - liegt das Projekt in einem Docroot, liefert der Webserver es sonst aus.
- Spaltennamen sind case-insensitiv im Script.
- Output ist JSON -- relevante Felder extrahieren und lesbar darstellen. Ausnahme:
  `get-handoff` gibt den Handoff als Klartext aus, mit `--output` schreibt es in die
  Datei und meldet dann JSON (`path`, `length`).
- Beschreibungen unterstützen Markdown-Syntax.
- Neue und verschobene Tasks werden am Ende (unten) der Spalte eingefügt.

## CR-Kontext (Change Request)

Der CR-Kontext verknüpft Kanboard-Tasks mit Commits und Zeiterfassung. Die Schreibweise `CR{id}` (z.B. `CR4326`) bezieht sich immer auf einen Kanboard-Task.

### Erkennung

Wenn der User irgendwo eine CR-Referenz verwendet, wird das als Kanboard-Task interpretiert. Alle Schreibweisen werden erkannt und auf die kanonische Form normalisiert:

- `CR4326`, `cr4326`, `CR 4326`, `cr 4326`, `#4326` → **CR4326**

### Aktivierung

- **Explizit:** Der User führt `cr <id>` aus oder sagt "ich arbeite an CR4326"
- **Mehrere CRs:** `cr 4326 4330` aktiviert beide Tasks als Kontext
- Der aktive CR-Kontext gilt für die gesamte Session, bis der User ihn ändert oder beendet ("CR fertig", "kein CR mehr")

```bash
python3 "$SKILL_DIR/kanboard" cr 4326
python3 "$SKILL_DIR/kanboard" cr CR4326 CR4330
```

### Was `cr` lädt

Der CR-Kontext ist die Arbeitsgrundlage der ganzen Session, deshalb lädt `cr`
den *Inhalt* des Tasks mit — nicht nur die Metadaten:

| Feld | Verhalten |
|---|---|
| `title`, `column`, `owner`, `project_name` | immer |
| `modified` | immer — Änderungszeitpunkt, lesbar (`YYYY-MM-DD HH:MM`) |
| `description` | **immer, Volltext** — enthält i.d.R. die menschlich verfasste Ausgangslage (Zusammenfassung, Mail-Auszug). Ohne sie sieht ein voller Task fälschlich leer aus. Ausgelagert siehe unten. |
| `handoff` | nur wenn befüllt (TaskHandoff-Plugin) |
| `tags` | nur wenn vorhanden — Liste der Tag-Namen |
| `kimai` | nur wenn ein Tag `kimai:<shortcut>` gesetzt ist (siehe Kimai-Präfix) |
| `jira` | nur wenn ein Tag `jira:<KEY>` gesetzt ist — verknüpftes Jira-Issue (siehe Jira-Verknüpfung) |
| `comments`, `attachments` | Zähler, nur wenn > 0 |

Sind Beschreibung und Handoff zusammen über 8.000 Zeichen, schreibt `cr` sie nach
`.tmp/cr<id>/description.md` bzw. `handoff.md` und meldet statt des Texts
`description_file`/`handoff_file` mit Länge (`--output <dir>` lagert immer aus,
nach `<dir>/cr<id>/`). Die Dateien dann gleich per Read lesen - sie sind die
Arbeitsgrundlage.

`description` und `handoff` sind **nicht** redundant: Description = *was ist die
Aufgabe* (von Menschen gesetzt), Handoff = *wo stehen wir / wie geht es weiter*
(Übergabestand für die nächste Bearbeitung).

Bewusst **nicht** automatisch geladen — dafür gibt es eigene Befehle: Kommentar-
Volltext (`get-comments`), Teilaufgaben (`list-subtasks`), Task-Links
(`list-task-links`), Datei-**Anhänge** (`list-files`/`download-file`). Von
Kommentaren und Anhängen kommt nur der Zähler als Signal mit.

### Commit-Präfix

Wenn ein CR-Kontext aktiv ist und der User einen Commit macht (`git commit`, `svn commit`):

- Commit-Message immer mit `CR{id}: ` präfixen
- Beispiel: `git commit -m "CR4326: Login-Formular validiert jetzt E-Mail-Adressen"`
- Beispiel: `svn commit -m "CR4326: Timeout auf 30s erhöht"`

### Kimai-Präfix

Wenn ein CR-Kontext aktiv ist und der User Zeit erfasst (via `/kimai`):

- Beschreibung (`--description`) immer mit `CR{id}: ` präfixen
- Beispiel: `--description "CR4326: Login-Validierung implementiert"`

**Write-back:** Nach einer Kimai-Buchung unter aktivem CR den verwendeten Shortcut
am Task ablegen, falls noch kein `kimai:`-Tag gesetzt ist - automatisch, ohne
Rückfrage. Beim nächsten `cr <id>` steht er dann im Feld `kimai` bereit. Weicht ein
vorhandener Tag vom verwendeten Shortcut ab, das nur melden, nicht überschreiben:
Ein Task, der über mehrere Kimai-Projekte gebucht wird, behält so seinen Tag, statt
mit jeder Buchung zu wechseln.

**Ausnahme Phasenwechsel:** Gehören vorhandener Tag und verwendeter Shortcut zum
selben Kimai-Projekt und wechselt nur die Aktivität zwischen Spezifikation und
Entwicklung (in beide Richtungen), den Tag per `set-kimai` mitziehen und das melden.
Der Tag zeigt dann die aktuelle Phase.

```bash
python3 "$SKILL_DIR/kanboard" set-kimai <task_id> --shortcut <shortcut>
```

### Jira-Verknüpfung

Gehört unter aktivem CR ein Jira-Issue **eindeutig** zum Task (der User nennt es,
oder es wird im Zuge der Arbeit angelegt), den Key am Task ablegen, falls der
`jira:`-Tag fehlt. Nicht raten, welches Issue gemeint ist. Die Verknüpfung präfixt
nichts - der CR bleibt der einzige Commit-Anker.

```bash
python3 "$SKILL_DIR/kanboard" set-jira <task_id> --key <KEY>
```

Details zu beiden Tags: `references/task-inhalte.md`, Abschnitt Tags.

### Mehrere aktive CRs

Wenn mehrere CRs aktiv sind, **vor dem Commit oder der Zeiterfassung nachfragen**, welcher CR zutrifft. Nicht raten.

### Ohne aktiven CR-Kontext

Wenn kein CR aktiv ist, Commits und Kimai-Einträge ganz normal ohne Präfix erstellen.

### Handoff

Wird ein Übergabedokument erstellt (`/handoff`), gehört der aktive CR-Kontext ins Dokument. Der handoff-Skill legt dafür einen eigenen Abschnitt „Aktiver CR-Kontext" an (CR-ID, Titel, Task-URL, aktuelle Spalte/Status), damit der nächste Agent weiß, an welchem Task gearbeitet wird, und ihn mit `/kanboard cr <id>` wiederherstellen kann.
