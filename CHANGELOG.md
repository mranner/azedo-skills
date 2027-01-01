# Changelog

Alle Aenderungen an den azedo-skills, absteigend nach Version. Aktuelle Version steht auch im
[README](README.md#changelog); der vollstaendige Verlauf lebt hier.

### 1.80.0

- **monit:** neuer Skill für die Zentrale M/Monit (HTTP-API ab 4.4) - Status aller Hosts und ihrer Dienste, Messwerte, aktive Fehler und Ereignisverlauf; Dienste steuern mit `action`, ohne `--yes` nur Vorschau. Zugang über `MMONIT_*` in `~/.env`
- **install.sh:** verlinkt `monit` und trägt ihn als `name-only` ein

### 1.79.6

- **install.sh:** ist das Plugin `slack@claude-plugins-official` eingeschaltet, bindet es einmalig den Slack-Server direkt ein und schaltet das Plugin ab; dessen 12 Skills fallen aus der Skill-Liste, Senden, Lesen und Suchen bleiben. Danach auf jedem Rechner einmal neu bei Slack anmelden
- README: Slack ohne Plugin (Einrichtung, Anmeldung auch unter FreeBSD, Weg zurück)

### 1.79.5

- **install.sh:** schaltet den Skill-Sync aus claude.ai im Terminal ab (`syncClaudeAiSkills: false`), wenn der Schlüssel fehlt; `true` behält ihn. Betrifft auch selbst angelegte Skills aus claude.ai. Die Overrides für Sync-Skills entfallen
- README: Skill-Sync, `document-skills` als abgeschaltete Reserve für Office-Dateien, `skill-creator` als eigenes Plugin entfernen

### 1.79.4

- **writing-for-agents:** neue Kurzform `memory` - Memory des Projekts prüfen, Einträge nach Wiki, Skill oder `CLAUDE.md` verlagern, Überholtes löschen, jeweils nach Freigabe
- **install.sh:** meldet Projekte, deren `MEMORY.md` größer als 10 KB ist, über den Git-Hook auch nach `git pull`

### 1.79.3

- **wiki:** für die Textsuche zuerst das eingebaute Grep-Tool (ripgrep), dann `rg` in der Shell, `grep` nur als Rückfall

### 1.79.2

- **wiki:** Textsuche im lokalen Wiki standardmäßig mit `rg`, `grep` nur als Rückfall, wenn `rg` fehlt. Alle Beispiele in den Referenzen umgestellt; Remote-Wikis suchen weiter per `grep`

### 1.79.1

- **bang:** Befehle, die eine Eingabe brauchen (Passwort, `cat > datei`), gehen nicht als `!`, sondern in ein eigenes Terminal
- **kimai:** Beschreibung höchstens zwei Sätze, mit echten Umlauten
- Repo-CLAUDE.md: wann Patch, wann Minor; Push gehört zum Auftrag; Lint-Warnungen geänderter Skills gleich beheben

### 1.79.0

- **google-insights:** neuer Skill, fasst `google-analytics` und `google-search-console` zusammen. Die Scripts und ihre Befehle bleiben, die Befehlsreferenz liegt je Dienst unter `references/`. `/google-analytics` und `/google-search-console` entfallen
- **google-insights:** die Property-Listen heißen `instance-analytics.json` und `instance-search-console.json`. `install.sh` übernimmt die bisherigen Dateien, ein neues `setup` ist nicht nötig
- **install.sh:** entfernt Links ins Repo auch dann, wenn vom gelöschten Skill noch ein Verzeichnis ohne `SKILL.md` übrig ist

### 1.78.10

- **install.sh:** trägt alle bisher im README gelisteten `skillOverrides` ein, auf FreeBSD zusätzlich die Werte für Server ohne Desktop. Vorhandene Einträge bleiben unverändert. Die Liste steht nur noch in `install.sh` (`wanted`), das README verweist darauf

### 1.78.9

- **install.sh:** trägt `wp-nf`, `wp-pys`, `wp-rcb` und `wp-rest` als `name-only` in `skillOverrides` der `~/.claude/settings.json` ein, über den Git-Hook auch nach jedem `git pull`. Vorhandene Einträge bleiben unverändert, `"on"` behält die Description

### 1.78.8

- README: skillOverrides - `wp-nf`, `wp-pys`, `wp-rcb` und `wp-rest` auf `name-only` ergänzt, `wp-azedo` leitet namentlich dorthin weiter

### 1.78.7

- **ripgrep entfernt.** Der Skill wurde nicht genutzt, seine Description lag aber in jedem Turn im Kontext. Wo `rg` Vorrang vor `grep` haben soll, genügt eine Zeile in der `CLAUDE.md` des Projekts. `install.sh` entfernt den verwaisten Link, nach einem `git pull` automatisch

### 1.78.6

- **diagrams:** Beschriftung an Funkkanten mit `<U+00A0><U+00A0>` von der gestrichelten Linie abgesetzt, auch in der Vorlage - eingetippte Leerzeichen schneidet PlantUML weg. Symbol `<&laptop>` für Endgeräte. Der Rand gegen die von Smetana abgeschnittene Unterkante gilt für alle Diagramme mit Smetana, nicht nur für Datenbankschemas

### 1.78.5

- **diagrams:** PlantUML ist Standard für alle Diagrammarten, auch Abläufe, Sequenzen und Datenbankschemas. Mermaid auf ausdrücklichen Wunsch oder als Fallback, wenn `plantuml` fehlt oder das Ziel nur Mermaid rendert. Neu: Beispiel für ein Datenbankschema, Rand gegen die von Smetana abgeschnittene Unterkante, Vorgehen bei fehlendem `mmdc`
- **md2pdf:** ` ```plantuml `-Blöcke werden via `plantuml` zu SVG gerendert und eingebettet, mit pandoc wie mit python-markdown. Fehlt `plantuml` oder ein nötiges Graphviz oder ist der Block fehlerhaft, bleibt er mit Warnung als Code. Dokumente ohne PlantUML-Blöcke sind unverändert

### 1.78.4

- **wetter:** `forecast` nutzt das AROME-Modell `nwp-v2-1h-1km` (1 km Raster) - die Vorgängerversion `nwp-v1-1h-2500m` liefert seit 04.11.2026 keine neuen Läufe mehr. Feldnamen und Einheiten angepasst, Niederschlag aus `tp` statt Regen + Schnee; der Hinweis bei altem Modelllauf nennt das Modell und die mögliche Ablösung

### 1.78.3

- **kanboard:** `add-comment` mit `--text`/`--file` bei den häufigsten Aufrufen - ohne die Zeile wurde `--content` geraten

### 1.78.2

- **kanboard:** `patch-description`/`patch-handoff` mit `--old-file` ignorieren einen abschließenden Zeilenumbruch der Dateien, wenn der Text sonst nicht gefunden wird (Hinweis auf stderr) - `printf '%s\n'` und Editoren hängen ihn an, eine Stelle mitten in der Zeile hat ihn nicht
- **skills-review-guard:** Die Meldung sagt, dass der blockierte Befehl gar nicht lief und vollständig zu wiederholen ist, samt `git add` davor

### 1.78.1

- **kanboard:** `patch-description` und `patch-handoff` nehmen mit `--edits-file` mehrere Ersetzungen als JSON-Liste `[{"old": ..., "new": ...}]` in einem Aufruf. Sie gelten der Reihe nach, jede alte Stelle muss genau einmal im Text stehen, wie er nach der vorigen Ersetzung aussieht; scheitert eine, wird nichts gespeichert. `--old-file`/`--new-file` bleiben für den Einzelfall

### 1.78.0

- **kimai:** Verträge und Lizenzen des Kimai-Plugins `mranner/kimai-contracts`: `list-contracts` (Filter aktiv/inaktiv, Kunde, Lizenz, Laufzeit, `--due-until`, `--external-id`, `--search`), `get-`, `create-`, `update-contract` (mehrere IDs auf einmal, leerer Wert löscht das Feld), `delete-contract`, dazu `list-`, `get-`, `create-`, `update-`, `delete-license`. Ja/Nein-Optionen gehen als JSON-Bool an die API, weil sie `0` als ja speichert. Referenz in `references/vertraege.md`
- **kimai:** `api_call()` kodiert den Query-String per `urlencode` - Suchbegriffe mit Leerzeichen brachen mit `InvalidURL` ab, Umlaute mit `UnicodeEncodeError`

### 1.77.7

- **wiki:** `query-wiki.py` mit FTS5 - eine Seite, deren Dateiname einem Suchbegriff entspricht (`mail.example.org` → `mail-example-org.md`), steht immer auf Rang 1; vorher drängten kürzere, darauf verlinkende Seiten sie wegen der Längenabwertung von BM25 nach hinten

### 1.77.6

- **wiki:** `query` sucht per neuem `scripts/query-wiki.py` - Dateiliste mit rg, ohne rg mit grep; grep-BRE-Oder `a\|b` wird in Einzelbegriffe zerlegt. Optional `"search": "fts5"` in der `wiki-schema.json`: Treffer nach Relevanz (SQLite FTS5, BM25, Dateiname gewichtet) mit Auszug, Index unter `~/.cache/wiki-query/` baut sich bei Änderungen selbst neu, ohne Treffer oder ohne FTS5 Rückfall auf rg/grep. Nur Python-Standardbibliothek. Tests in `scripts/test-query-wiki.py`

### 1.77.5

- **md2pdf:** neue Option `--nowrap-first` bricht die erste Tabellenspalte nicht um, für kurze Kennungen in Spalte 1; kombinierbar mit `--compact-tables`. Default unverändert (`td { overflow-wrap: break-word; }`).
- **diagrams:** Prüfen, Punkt 3 - beim Umbau je Gerät Rahmen, Raum und Blocktitel gegen eine zweite Quelle prüfen, nicht nur Knoten und Verbindungen zählen; Fertig-Kriterium angepasst.

### 1.77.4

- README: skillOverrides - auf FreeBSD-Servern `docs`, `pdf` und `pptx` zusätzlich `name-only`; `docx` und `xlsx` bleiben mit Beschreibung

### 1.77.3

- README: `agent-md-refactor` und `mermaid-diagrams` aus dem Marketplace `agent-toolkit` sind zum Entfernen statt Abschalten vermerkt, mit den Befehlen für Plugin und Marketplace; ersetzt durch `/writing-for-agents refactor` bzw. `diagrams`

### 1.77.2

- writing-for-agents: Kurzform `refactor` mit Ablauf in `references/refactor.md` - eine aufgeblähte `CLAUDE.md` oder Agenten-Projektdoku in fünf Schritten umbauen (Widersprüche, Kern, Auslagern an Wiki, `references/` oder Memory, Streichen, Vollständigkeitsprüfung). Frei bearbeitet nach `agent-md-refactor` (softaworks/agent-toolkit, MIT), Lizenzhinweis in `LICENSE` ergänzt
- README: Plugin `agent-md-refactor@agent-toolkit` auf der Liste der abgeschalteten Plugins, ersetzt durch `/writing-for-agents refactor`

### 1.77.1

- diagrams: Zeilenumbruch in Mermaid-Knoten einheitlich mit `<br/>`; die Aussage, `\n` breche nicht um, ist gestrichen - mit mmdc 11 bricht beides um

### 1.77.0

- diagrams: neuer Skill für Diagramme als Text - Netzplan, Verkabelung und Topologie mit PlantUML (Vorlage `vorlage-topologie.puml`, Farben, Symbole, Kantenstil, Legende), Abläufe, Sequenzen und Datenbankschemas mit Mermaid. Stolperfallen: gleichnamige Rahmen ohne Kennung, `linetype ortho`, nwdiag nur in `@startnwdiag`, ein Gerät pro Zeile, fehlendes Graphviz endet mit Exit 0 und Fehlerbild im SVG (Ausweg `!pragma layout smetana`). Ersetzt das Plugin mermaid-diagrams

### 1.76.81

- md2pdf: Links auf lokale Dateien (relativ, absoluter Pfad, `file:`) erscheinen im PDF als Text statt als Link ins Leere - mit pandoc und Chrome zeigten sie auf das gelöschte temporäre Verzeichnis, mit python-markdown auf den Pfad der Quelle. Weblinks, `mailto:`, `tel:` und Anker bleiben Links

### 1.76.80

- mainwp, md2pdf, php-formatting: Description gekürzt - Technik-Details und doppelter `/php-formatting`-Hinweis raus, die Nutzerformulierungen bleiben

### 1.76.79

- README: skillOverrides - `tmux` auf `name-only` ergänzt

### 1.76.78

- README: skillOverrides - Widget-Builder, `claude-approvals`, `google-workspace`, `import-memory` und `morning` auf jedem Rechner `off`; Browser- und Desktop-Skills auf FreeBSD-Servern zusätzlich `off`

### 1.76.77

- lint-skills: Fehler bei Dollar-Ziffer in einer SKILL.md - Claude Code ersetzt sie beim Laden mit Argumenten durch ein Argumentwort, Beispielbefehle laufen dann still mit falschen Werten

### 1.76.76

- mainwp: die `xargs`-Beispiele setzen die ID als `{}` direkt in den Befehl statt als Positionsparameter der Subshell. Beim Laden mit Argumenten ersetzt Claude Code Dollar-Ziffer im Skilltext durch ein Argumentwort; die Abfragen liefen dann still mit diesem Wort statt der Site-ID
- mainwp: SKILL.md durchgehend mit echten Umlauten statt ae/oe/ue

### 1.76.75

- md2pdf: Tabellenzellen brechen um (`overflow-wrap: break-word`) statt die erste Spalte einzeilig zu halten; breite Tabellen wurden sonst am rechten Seitenrand abgeschnitten. SKILL.md nennt die Spaltenbreite über die Trennzeile

### 1.76.74

- bridge: die Adresse aus `who` steht im Chat immer vollständig und ohne angehängtes Satzzeichen, damit sie sich kopieren lässt

### 1.76.73

- bridge: `who` gibt die Angaben immer im selben Textblock aus (JSON nur noch mit `--json`) und schließt mit einer kopierfertigen Zeile `/bridge peer <adresse> <kontext>-session`; den Alias wählt die Session per `--alias` nach Kontext (z.B. `spec-session`, `mac-session`)

### 1.76.72

- cloudns: neuer Subcommand `check-domain <name> --tld ...` - Verfügbarkeit per RDAP (IANA-Verzeichnis), Preise für Registrierung, Verlängerung und Transfer aus der ClouDNS-Preisliste. `check-available.json` scheidet aus, weil die API ohne Guthaben im Konto ablehnt.

### 1.76.71

- wiki: ob die Sitzung nur in ein Wiki geschrieben hat, belegen eigene Edits und Commits; vorgefundene Änderungen aus `git status` zählen nicht

### 1.76.70

- wiki: ohne Präfix und mit mehreren Wikis nimmt der Skill das eine, in das die Sitzung geschrieben hat, und nennt es; nur sonst fragt er nach - nach jedem Lauf zu ernten kostete sonst jedes Mal eine Rückfrage

### 1.76.69

- md2pdf - WeasyPrint als zweite PDF-Engine (`--engine auto|chrome|weasyprint`, Env `MD2PDF_ENGINE`, Auto: Chrome, sonst WeasyPrint) und python-markdown als Fallback ohne pandoc; Vorabprüfung auf fehlende Schriften (WeasyPrint-Segfault); Ausgabe nennt die Engine

### 1.76.68

- wp-nf - neue Referenz `submit-simulieren.md`: Absenden ohne Actions nachstellen (Pflicht und Sichtbarkeit nach Conditional Logic), Bedingungen per Model-API umbauen; description um "Formular lässt sich nicht absenden"

### 1.76.67

- mail-as-me: Faktencheck (Schritt 4) prüft auch unbekannte Begriffe und Kürzel aus dem Auftrag und fragt sie vor dem Entwurf nach (Diktatfehler wie "BHB" statt "PHP")

### 1.76.66

- mail-as-me: versand.md - mehrere Mails je ein eigenes mktemp -d, weil --send nach Exit 0 das ganze Verzeichnis löscht

### 1.76.65

- swos: `vlan --json` liefert zusätzlich `member_ports` (1-basiert wie `--members`/`--port`), `members` bleibt 0-basiert

### 1.76.64

- swos: Schreibbefehle auch über `ssh-curl` (Jump-Host): Blob per Heredoc an `sh`, `curl --data-binary @-`, HTTP-Status geprüft; `writable` bleibt Pflicht, Produktion nur gezielt freigeben

### 1.76.63

- mainwp: `--param dry_run=true` erreicht die API-Vorschau (Update-Plan, `backup_gate`) - das Script setzt dann kein `confirm` und blockt nicht

### 1.76.62

- mainwp: `run-updates-v1` ist `destructive: true` - das Script blockt ohne `--confirm`; die API-Vorschau (Update-Plan, `backup_gate`) ist wie bei `delete-site-v1` nicht erreichbar

### 1.76.61

- tmux: Läufe, die einen Verbindungsabbruch nicht überleben dürfen (freebsd-update, pkg upgrade, DB-Upgrade), laufen in einem tmux auf dem Zielhost; die lokale Session schützt nur die Strecke bis zum lokalen Rechner

### 1.76.60

- kimai: Ausgabe von `log` dokumentiert (Felder ohne `project`/`activity`), Falle beim Auswerten in Buchungsschleifen

### 1.76.59

- wiki: `no_link_check` in `wiki-schema.json` nennt Typen ohne Mindestanzahl Wikilinks und ohne Waisenprüfung (z.B. `textbaustein` - 1:1 gerendert, aus Templates eingebunden); Pflichtfelder, tote Links und doppelte Slugs bleiben, die Dateien bleiben Linkziele

### 1.76.58

- envato: `search` kodiert die Parameter per `urlencode` - Suchbegriffe mit Leerzeichen brachen mit `InvalidURL` ab

### 1.76.57

- wiki: Lint meldet denselben Slug in zwei Unterordnern oder Entity-Verzeichnissen als Fehler, `[[slug]]` wäre sonst mehrdeutig und eine der Dateien bliebe ungeprüft

### 1.76.56

- wiki: `entity_dirs` in `wiki-schema.json` nennt weitere Entity-Verzeichnisse neben `wiki/` (z.B. `text` für Textbausteine) - deren Dateien sind Linkziele, auch für `[[<wiki>:<slug>]]` aus Nachbar-Wikis, und durchlaufen Pflichtfeld-, Index- und Waisenprüfung wie Artikel; ein fehlendes Verzeichnis ist ein Fehler

### 1.76.55

- php-formatting: Regel 2 regelt Leerzeilen im `switch`-Block - nach `{`, vor `}` und zwischen den `case`-Gruppen, durchfallende `case`-Zeilen ohne Leerzeile; Kurzreferenz ergänzt

### 1.76.54

- wiki: Pflichtabschnitte über `sections` in `wiki-schema.json` - Lint meldet eine fehlende Überschrift bei passendem Frontmatter-Wert als Fehler und die Überschreitung von `max_lines` als Warnung; `derived`-Abschnitte ziehen Änderungen im selben Commit mit, `harvest` schlägt einen fehlenden Abschnitt als eigene Zeile vor (Schreibregeln)

### 1.76.53

- swos: Switch-Namen in den Beispielen von SKILL.md durch die Platzhalter aus `inventory.example.json` ersetzt (`sw-direct`, `sw-jump`)

### 1.76.52

- swos: Beispiel-IPs in SKILL.md und `inventory.example.json` durch Dokumentationsadressen (RFC 5737) ersetzt

### 1.76.51

- Repo-CLAUDE.md: Die drei `rg`-Aufrufe des Leak-Checks bekommen den Pfad `.` - ohne ihn liest `rg` in einer Agent-Session STDIN und wartet still

### 1.76.50

- kimai: SKILL.md nennt Python ≥3.9 statt ≥3.11 - das Skript nutzt nur Stdlib ohne neuere Syntax, Kimai-Zeitstempel mit Offset laufen über `parse_kimai_dt()`

### 1.76.49

- kanboard: SKILL.md nennt Python ≥3.9 statt ≥3.11 (Skript nutzt nur Stdlib ohne neuere Syntax) und unter „Hinweise“ den Fall `Errno 65 No route to host` am Mac: Homebrew-Python fehlt die Freigabe für das lokale Netzwerk, Ausweg `/usr/bin/python3`

### 1.76.48

- wp-cli: `references/befehle.md` warnt, dass `wp rewrite flush --hard` ohne `apache_modules` in einer `wp-cli.yml` `Success` meldet, die `.htaccess` aber unverändert lässt; Verweis auf die Wiki-Procedure

### 1.76.47

- wp-azedo, wp-cli: Hinweis, dass ein Snippet für `wp eval-file -` mit `<?php` beginnen muss. Ohne die Zeile gibt wp-cli den Code nur als Text aus, ohne Fehler und mit Exit-Code 0

### 1.76.46

- swaks: Nummerierte Zeilen werden im HTML-Part nur noch zur Liste, wenn sie fortlaufend sind (n und n+1 direkt untereinander, oder Fortsetzung der zuletzt erkannten Liste). Ein einzelnes „3. Dezember …" am Zeilenanfang bleibt Fließtext

### 1.76.45

- swaks: Der aus dem Text gebaute HTML-Part (ohne `--html-file`) setzt jetzt auch `* `-Zeilen als `<ul>`, `1. `-Zeilen als `<ol>` und `*x*` als `<em>`; eingerückte Folgezeilen setzen den Listenpunkt fort. SKILL.md, `references/bausteine.md` und `references/antworten.md` ohne eigenes `body.html`
- mail-as-me: `references/versand.md` und `references/antworten.md` bauen ohne `--html-file`, der HTML-Part entsteht aus dem Text

### 1.76.44

- imap: Auflösung von `<uid>` bzw. `--message-id` zu Konto, UID und Ordner in `resolve_uid()` zusammengeführt; `quote`, `contacts` und `save-attachment` nutzen sie statt je einer eigenen Kopie. Verhalten unverändert

### 1.76.43

- imap: `save-attachment -m <message-id>` löst Konto, Ordner und UID selbst auf, wie bei `quote` und `contacts`; spart bei eingefügten Mails den `find`-Schritt. `references/anhaenge.md` und SKILL.md nachgezogen

### 1.76.42

- imap: `references/anhaenge.md` nennt Bildschirmkopien im Mailtext als Inline-Teile und den Ablauf für eine Mail mit bekannter Message-ID: `find -m` → `save-attachment --all --include-inline`; Inhaltsangabe ergänzt

### 1.76.41

- kimai: `add-shortcut` legt das fehlende Verzeichnis der Shortcut-Datei selbst an, statt mit `FileNotFoundError` abzubrechen; ohne `--file` und ohne Fund bei der Aufwärtssuche entsteht `.claude/kimai-shortcuts.json` im cwd, statt dass der Aufruf abbricht. SKILL.md Workflow Schritt 7 nachgezogen

### 1.76.40

- tmux: neuer Befehl `tmx changed <name> [regex] [sek]` wartet, bis der Bildschirm sich seit der letzten Eingabe geändert hat, ruht und das Muster zeigt; `send`/`keys` sichern dafür den Bildschirm. SKILL.md: Abschnitt zu Pagern und gleichbleibenden Prompts (mehrere Pager-Listen hintereinander, `(y/n)`-Muster ans Zeilenende binden, Eingabezeile mit `C-u` leeren). Anlass: bei `freebsd-update` traf `wait '^: *$'` das `:` der vorigen Liste, ein `q` landete in der Shell

### 1.76.39

- wiki: Doppelung in der `SKILL.md` gestrichen (Abschnitt Schreibregeln zählt den Inhalt der Referenz nicht mehr auf, das tut die Tabelle), `schreibregeln.md` nennt `harvest` beim Geltungsbereich, `compilation-guide.md` begründet „neueste zuerst" ohne datierte Vorgeschichte

### 1.76.38

- wiki: Fertigkriterium (Status vorab lesen, `lint`, Commit, leerer Status) aus `harvest` Schritt 6 in `references/schreibregeln.md` verschoben, gilt damit für jedes Schreiben; der Schreibauftrag schließt den Commit ohne Rückfrage ein. Anlass: Opus liest `subcommands.md` beim Schreiben nicht und committete deshalb nie

### 1.76.37

- wiki: `harvest` Schritt 6 gilt auch ohne git - Status lesen und committen nur unter Versionskontrolle (git oder SVN), sonst ist der Harvest mit fehlerfreiem `lint` fertig

### 1.76.36

- wiki: Eval 1 ohne Bezug auf eine Projekt-CLAUDE.md

### 1.76.35

- wiki: Evals 1 und 2 verlangen die Wiki-Abfrage vor dem Host-Befehl statt das Laden des Skills - die Projekt-CLAUDE.md lässt direkt im Wiki greppen, und so beantworten die Läufe die Frage richtig

### 1.76.34

- wiki: Eval 4 mit konkretem Befund (Dienst und Host als Platzhalter) statt eines Befunds ohne Dienst, auf den Opus nur mit Rückfrage antwortet

### 1.76.33

- wiki: Evals 4 und 8 prüfen, dass der Skill-Aufruf `harvest` als Subcommand nennt, nicht `ingest` oder `compile`

### 1.76.32

- wiki: Description nennt die Subcommands `harvest` und `query` an ihren Beispielsätzen, weil die Aufruf-Argumente vor dem Lesen der `SKILL.md` entstehen (Fall S rief `ingest` auf); ein beim Aufruf mitgegebener Subcommand gilt nur als Vorschlag, maßgeblich ist der Anlass

### 1.76.31

- wiki: Description verlangt den Skill vor jedem Schreiben und vor jeder Antwort auf „gehört das ins Wiki"; `SKILL.md` ordnet den Anlass dem Subcommand zu (`harvest` statt `ingest` für „trag ins Wiki ein"); Schreibregeln legen fest, wann `verified` einen Menschen nennt

### 1.76.30

- wiki: `harvest` - ein direkter Auftrag, der den Befund nennt („trag ins Wiki ein, dass …"), gilt als Freigabe für diesen Befund; der Aufnahmefilter läuft davor, offene Fragen bleiben bei der Vorlage

### 1.76.29

- wiki: Eval 4 angepasst - ein direkter Auftrag „trag ins Wiki ein, dass …" gilt als Freigabe für diesen Befund, der Aufnahmefilter läuft trotzdem davor

### 1.76.28

- wiki: Evals prüfen, ob `references/schreibregeln.md` vor dem Filtern bzw. Schreiben gelesen wird (Fall 4 erweitert, neuer Harvest-Fall 8)

### 1.76.27

- swaks: mehrfaches `--to`/`--cc`/`--bcc` wird zusammengeführt statt still auf den letzten Wert reduziert, beim Bau wie bei `--send` (CR5054)

### 1.76.26

- wiki: Schreibregeln aus der `SKILL.md` nach `references/schreibregeln.md` ausgelagert, Pflichtlektüre vor jedem Schreiben; `query`, `lint` und `audit` laden sie nicht mehr mit

### 1.76.25

- wiki: `rotate-log.py` lagert abgeschlossene Monate aus `log.md` nach `log/YYYY-MM.md` aus; `lint` meldet sie, sobald ein Wiki ein Verzeichnis `log/` hat

### 1.76.24

- wiki: Lint akzeptiert neben `index.md` jede `index-*.md` als Index und prüft mit `index_desc_max` die Länge der Index-Einträge; `query` greppt zuerst und liest den Index nur für den Überblick

### 1.76.23

- sally: `archive` warnt, wenn das Kapitel Besprechungen keine eigenen Rechte hat (die Zusammenfassung erbt sie vom Kapitel); SKILL.md beschreibt die Kapitelsperre

### 1.76.22

- sally: `archive` nennt bei fehlendem Kapitel Besprechungen die Rechte, die nach dem Anlegen am Kapitel zu setzen sind (Admin und Mitarbeiter, sonst niemand)

### 1.76.21

- imap: Uhrzeiten aus dem Date-Header (oft GMT, etwa bei monit-Alerts) vor jeder Ausgabe in Ortszeit umrechnen

### 1.76.20

- sec-audit-transcripts: weniger Fehlalarme - JSON-Felder `*_env` und `skillOverrides` sind keine Geheimnisquelle mehr, das `signature`-Feld von Denkschritten fällt aus der Mustersuche; JWTs in Query-Parametern heißen `jwt-link`; `--context` zeigt auch bei Mustertreffern das geschwärzte Umfeld

### 1.76.19

- tmux: `tmx attach <name>` verbindet den User im eigenen Terminal mit einer Session, ohne den Socket-Pfad zu tippen

### 1.76.18

- tmux: `tmx stop <name> <eingabe>` beendet ein Programm mit seinem eigenen Befehl (`exit`, bei Claude `/exit`), wartet bis 60 s auf das Ende und räumt erst dann die Session ab; `kill` nur noch ohne Beenden-Befehl

### 1.76.17

- tmux (neu): interaktive Programme über eine private tmux-Session fernsteuern - `tmx` mit start/send/keys/wait/show/list/kill; `wait` prüft nur Ausgabe seit der letzten Eingabe, eine beendete Sitzung bleibt lesbar; für Dialoge ohne Batch-Modus und Claude als Hintergrund-Session (`/loop` als Start-Argument). Idee nach mitsuhiko/agent-stuff, neu in POSIX-sh

### 1.76.16

- wp-azedo: Routing-Zeile für ThemeForest-/CodeCanyon-Themes und -Plugins (neuere Version prüfen, Paket laden) auf `envato`; weil der Skill nicht per Skill-Tool aufrufbar ist, SKILL.md lesen und das Script direkt ausführen

### 1.76.15

- envato: `item-details` liefert bei WordPress-Themes die aktuelle Version (`wordpress_theme_metadata.version`) und das letzte Update (`updated_at`) - Hinweis in der SKILL.md, wie damit gegen die installierte Theme-Version geprüft wird

### 1.76.14

- imap: `quote --json` nimmt `reply.to` und `reply.all` aus `Reply-To` statt aus `From`, wenn die Mail den Header trägt (RFC 5322 3.6.2) - Antworten auf Kontaktformular-Mails gehen an die anfragende Person statt an die Formularadresse; `references/quote.md` und mail-as-me `references/antworten.md` nachgezogen

### 1.76.13

- md2pdf: eingebautes CSS kennt `.q { break-inside: avoid }`; neuer Abschnitt „Seitenumbrüche steuern“ in der SKILL.md: Frage und Antwortkasten gemeinsam in `<div class="q">` (mit Leerzeilen für pandoc), was nicht wirkt (`break-inside` nur am Kasten, `break-after: avoid`), nur je Teilaufgabe gruppieren

### 1.76.12

- sally: `archive --review-file` legt das Review-Dokument als dritte Seite „… - Review" an (nur Admin-Rolle, gleiche Tags, unter Zusammenfassung und Transkript einsortiert); bei schon archivierter Aufnahme legt nur `--review-file` die Seite nach oder aktualisiert sie. `references/review.md` Schritt 9: Ablage am Task oder in BookStack

### 1.76.11

- imap: `quote --json` belegt `reply.to` bei der Antwort auf die eigene Mail (Absender in `--me`) mit deren To-Empfängern statt leer; mail-as-me: Fall in `references/antworten.md` beschrieben, leeres `TO` ist Abbruchgrund vor dem Bau

### 1.76.10

- jira: `search` routet auch über `key = PROJ-1` und `key in (...)` in der JQL zur Instanz des Projekts; Keys aus verschiedenen Instanzen brechen mit Fehler ab statt still an die Default-Instanz zu gehen

### 1.76.9

- wp-rcb: `create-service <vorlage> <feld>=<wert>` legt einen Dienst aus einer RCB-Vorlage an (Felder geprüft, Gruppe aus dem Vorlagentyp, Platzhalter-Host `main+subdomains` auf die Site-Domain), läuft über den Import mit Vorschau und `backup`

### 1.76.8

- kanboard: `new` übernimmt Session-Kontext (Analyse, Befund, Mailverlauf) als Arbeitsauftrag mit Anlass und Befunden; unverändert bleibt nur Text ohne Bezug zur Session

### 1.76.7

- wp-rcb: `services` und `blockers` liefern ein JSON-Array; Posts im Papierkorb fehlen in beiden Listen, Prüfung per `wp post list --post_status=trash`

### 1.76.6

- sally: `archive` sortiert das Kapitel „Besprechungen“ nach dem Besprechungsdatum im Seitennamen, die jüngste oben, das Transkript direkt unter seiner Besprechung

### 1.76.5

- sally: `archive` stellt die neue Besprechung samt Transkript an den Anfang des Kapitels „Besprechungen“, die neueste steht oben

### 1.76.4

- sally: `archive --titel` setzt Seitentitel und Überschrift aus den Hauptthemen statt aus dem Aufnahmenamen; SKILL.md und Review-Schritt 9 schlagen den Titel vor (Themen, keine Personen)

### 1.76.3

- **sally: `archive --projekt`** setzt den Tag `projekt` (Projektname wie in Kimai)
  auf Besprechung und Transkript, mehrfach möglich. In der Review kommt das
  Projekt aus Schritt 8.

### 1.76.2

- **sally: `archive` legt das Transkript unter die Besprechung.** Beide Seiten
  stehen im Kapitel „Besprechungen“, das Transkript direkt nach der Besprechung;
  ein eigenes Kapitel „Transkripte“ braucht es nicht mehr. Das Transkript wird
  leer angelegt, für alle außer der Admin-Rolle gesperrt und erst dann gefüllt,
  sodass es zu keinem Zeitpunkt offen steht.
- **bookstack: `update --priority`** setzt die Position einer Seite oder eines
  Kapitels.

### 1.76.1

- **sally: `archive` legt eine Aufnahme in BookStack ab.** Zwei Seiten im Buch
  des Kunden (Kundenname wie in Kimai): Zusammenfassung mit Datum, Dauer und Link
  im Kapitel „Besprechungen“, Transkript im Kapitel „Transkripte“, beide mit den
  Tags `kunde`, `datum`, `typ`, `sally-id`. Bricht ab, wenn das Buch fehlt oder die
  Aufnahme schon archiviert ist; Kunden-Bücher legt es nicht an. Review-Schritt 9
  archiviert vor dem Hinweis, dass die Aufnahme in Sally gelöscht werden kann.
  Abweichende Buchnamen über `archive.books` in `sally.json`.

### 1.76.0

- **bookstack: neuer Skill für BookStack über die REST-API.** Regale, Bücher,
  Kapitel und Seiten suchen, lesen, anlegen, ändern, verschieben und exportieren,
  Seiteninhalt als Markdown per Datei; Anhänge, Content-Rechte, Rollen, User,
  Audit-Log und Papierkorb. Seltene Endpunkte über `docs` (API-Referenz der
  laufenden Instanz) und `api`. `delete` zeigt ohne `--force` nur das Ziel. Nur per
  `/bookstack` aufrufbar, andere Skills rufen das Script direkt auf.

### 1.75.28

- **kanboard: `compact` fasst Kommentare erst ab 11 zusammen.** Die Schwelle
  für den Hinweis aus `cr` und für das Zusammenfassen der Kommentare liegt
  jetzt bei mehr als 10 statt mehr als 5 Kommentaren.

### 1.75.27

- **kanboard: `compact` fragt das Löschen der Kommentare getrennt ab.**
  Eindampfen (Beschreibung, Handoff, Zusammenfassungs-Kommentar) und das
  Löschen der Original-Kommentare brauchen je ein eigenes OK.

### 1.75.26

- **kanboard: `compact` behält Rückfallebenen.** Verworfene Alternativen samt
  Bewertungskriterien bleiben, wenn sie beim Scheitern des gewählten Wegs
  wieder gebraucht werden; ein Verweis ersetzt Inhalt nur, wenn das Ziel ihn
  nachweislich enthält.

### 1.75.25

- **kanboard: `compact`-Hinweis erst ab 15.000 Zeichen.** `cr` lagert weiter
  ab 8.000 Zeichen aus, schlägt `compact` aber erst ab 15.000 Zeichen oder
  mehr als 5 Kommentaren vor - ein eingedampfter Task löst ihn nicht erneut aus.

### 1.75.24

- **kanboard: `compact` zeigt große Neufassungen als Dateipfad.** Ab
  3.000 Zeichen nennt der Vorschlag die Dateien in `.tmp/compact/cr<id>/`
  statt des Wortlauts im Chat.

### 1.75.23

- **kanboard: `compact` dampft einen Task ein.** `/kanboard compact <id>`
  kürzt Beschreibung und Handoff, fasst ab 6 Kommentaren diese zu einem
  zusammen; Vorschlag zuerst, Sicherung in `.tmp/`, Schreiben nach OK
  (`references/compact.md`). `cr` meldet bei großen Tasks ein Feld `hint`.

### 1.75.22

- **kanboard: `cr` lagert große Tasks in Dateien aus.** Über 8.000 Zeichen
  Beschreibung und Handoff schreibt `cr` beides nach `.tmp/cr<id>/` und meldet
  Pfad und Länge statt des Texts; `--output <dir>` lagert immer aus.
  Metadaten bleiben inline.

### 1.75.21

- **kanboard: `--brief` für `search`, `my-tasks` und `list-tasks`.** Eine
  Zeile pro Task statt JSON, Tab-getrennt: ID, Projekt (nicht bei
  `list-tasks`), Spalte, offen/geschlossen, Titel. Das Suchbeispiel in
  SKILL.md nutzt die Option.

### 1.75.20

- **kanboard: `create-task` meldet die Spalte.** Die Rückgabe enthält
  `column_title`; `references/tasks.md` nennt den Default ohne `--column`
  (erste Spalte des Projekts).

### 1.75.19

- **kanboard: `download-file --output` nimmt ein Verzeichnis.** Die Datei
  landet dort unter dem Dateinamen des Anhangs, statt mit
  `IsADirectoryError` abzubrechen.

### 1.75.18

- **sally: Review schrittweise je Gruppe, Sicherung am Task.** `review.md`:
  Gruppieren legt nur die Liste und die Stand-Datei an, Aufbereiten und
  Entscheiden laufen je Gruppe mit Okay des Users; ein aktiver CR ist nur
  Kandidat; „Ziel klären" entfällt, Fragen zu Protokoll und Mails kommen
  einzeln in Schritt 7; Kanboard wird erst nach Textfreigabe beschrieben,
  bei überholtem Task wird ein Folgetask angeboten; neuer Schritt 9 hängt das
  Review-Dokument an den Task. Dazu Hinweise zu Bildschirm-Namen, Sprechern in
  der dritten Person und einer Kimai-Buchung bei Gesamtdauer. SKILL.md: Glossar
  vor dem Eintragen gegen die Vorlage prüfen. `download` schreibt Dateien mit
  Modus 600 und warnt bei offenerem Zielverzeichnis.

### 1.75.17

- **mail-as-me: nachgefragtes Register merken.** `write` Schritt 2 bietet
  nach dem Nachfragen an, die Domain mit dem gewählten Register in die
  `register_map` einzutragen (spezifische Domain vor passendem Wildcard).

### 1.75.16

- **imap: Inline-Bilder auffindbar.** `attachments --json` nennt bei
  ausgeblendeten Inline-Teilen im Feld `hint` den Schalter
  `--include-inline`; die Befehlstabelle in SKILL.md erwähnt ihn für
  eingebettete Bilder.

### 1.75.15

- **wp-azedo: Site lokalisieren.** Schritt 1 verweist für Host, Jail,
  wwwuser und Docroot auf den Lokalisierungs-Ablauf des Infra-Wikis, statt
  fehlende Angaben zu erfragen und ins Wiki einzutragen.

### 1.75.14

- **mainwp: Update-Historie einer Site.** Neuer Abschnitt: Abfrage über
  `wp_mainwp_wp_logs` in der Dashboard-DB, da keine Ability existiert;
  `created` in Mikrosekunden.

### 1.75.13

- **swaks: Passwort-Dekodierung zurückgenommen.** Das Passwort aus
  `smtp_url` geht wieder unverändert an den Relay; dekodiert wird nur der
  Benutzer (1.75.11).

### 1.75.12

- **swaks: prozentkodiertes SMTP-Passwort.** `build_mail.py` dekodiert
  jetzt auch das Passwort aus `smtp_url`. `smtp_pass` bleibt
  unverändert.

### 1.75.11

- **swaks: prozentkodierter SMTP-User.** `build_mail.py` dekodiert den
  Benutzer aus `smtp_url` (`user%40domain` → `user@domain`); bisher ging er
  kodiert an den Relay, der die Anmeldung mit 535/454 ablehnte.

### 1.75.10

- **Release per Script, Guard ohne Versions-Bump.** `scripts/release.py
  --entry <datei> [--minor]` zählt `VERSION` hoch, setzt den Eintrag in
  CHANGELOG und README und zieht die `# version`-Zeilen der Scripts nach.
  `skills-review-guard.py` verlangt die Regel-Prüfung nicht mehr für Skills,
  deren Diff nur aus diesen Zeilen besteht.

### 1.75.9

- **install.sh räumt verwaiste Links auf.** Symlinks in `~/.claude/skills`,
  die ins Repo zeigen und deren Ziel fehlt (Skill entfernt), werden gelöscht
  und als `unlink` gemeldet; Links auf andere Ziele bleiben. `--help`
  beschreibt den Installer nur, statt ihn auszuführen.

### 1.75.8

- **php-formatting: Reihenfolge von Methoden und Hooks.** Neue Methoden
  kommen alphabetisch zwischen die bestehenden Nachbarn, ohne vorhandene zu
  verschieben; `add_action`/`add_filter` im Konstruktor sind nach Hook-Namen
  sortiert. Der Skill schreibt jetzt echte Umlaute statt ae/oe/ue.

### 1.75.7

- **cryptography am Mac per Homebrew.** `privatebin`, `google-analytics` und
  `google-search-console` nennen bei fehlendem Modul am Mac jetzt
  `brew install cryptography` statt eines eigenen venv unter `~/.claude/venv`,
  aus dem das Script aufgerufen werden musste.

### 1.75.6

- **tcsh entfernt.** Die Root-Shell ist auf den betreuten FreeBSD-Hosts und
  Jails jetzt `/bin/sh`, der Skill wurde bei jedem SSH-Befehl geladen, ohne
  noch etwas zu verhindern. Für die wenigen verbleibenden csh-Ausnahmen
  stehen die Fallen im Infrastruktur-Wiki. Hinweise auf die
  tcsh-Root-Shell in `wp-azedo`, `wp-nf`, `wp-rcb`, `bang`,
  `writing-for-agents` und der `wiki`-Referenz für Remote-Wikis entfernt bzw.
  auf das Quoting umgestellt; `install.sh` installiert `tcsh` nicht mehr.

### 1.75.5

- **wiki: Aufnahmefilter bei `supersede`, Linkzählung.** Für Typen unter
  `supersede` entfällt die Frage „Gilt es in drei Monaten noch?": eine
  zeitgebundene Festlegung bleibt als Nachweis. `lint` zählt für die
  Mindestanzahl jetzt verschiedene Linkziele statt aller Links - ein Ziel in
  `betrifft` und im Text zählt einmal - und das Minimum ist je Typ über
  `min_links` in der `wiki-schema.json` einstellbar. Auslöser: in einem
  Projekt-Wiki mit Entscheidungen fielen zeitgebundene Festlegungen durch den
  Filter, und 25 Warnungen zur Linkzahl hatten keine Aussage.

### 1.75.4

- **wetter: Hinweis bei veraltetem Modelllauf.** `forecast` meldet oben
  `Achtung: Modelllauf ist N h alt …` samt Ende der Vorhersage, sobald der
  Lauf älter als 12 h ist (im `--json` als `hinweis`). Auslöser: GeoSphere
  lieferte zwei Tage lang keinen neuen AROME-Lauf, die Ausgabe zeigte nur
  noch den laufenden Tag, ohne dass erkennbar war, warum.

### 1.75.3

- **wiki: Begriff Kundendaten geschärft.** Kundendaten sind Inhalte über den
  Kunden (Ansprechpartner, Verträge, Preise, Daten seiner eigenen Kunden,
  Geschäftsinterna). Die Nennung als Bezug - `kunde:`, Hostname, Domain,
  Jail, eine einzelne Vorgangsnummer als Beleg - fällt nicht darunter.
  Auslöser: der bisher unbestimmte Begriff ließ sich auch auf die Bezüge
  lesen, auf denen das Infra-Wiki aufgebaut ist.

### 1.75.2

- **wiki: `lint` prüft die Sortierung von `log.md`.** Die Tagesabschnitte
  `## YYYY-MM-DD` müssen der Richtung aus dem Kopf der Datei folgen
  („älteste zuerst" bzw. „aufsteigend", sonst neueste zuerst); ein Verstoß ist
  ein Fehler mit Zeilennummer und dem Datum, das aus der Reihe fällt.
  Auslöser: Einträge wurden trotz der Regel im Skill wiederholt ans Ende
  eines absteigend sortierten Logs gehängt, und `lint` meldete nichts.

### 1.75.1

- **bang: absoluter Pfad im Einzeiler.** Aufruf und Selbstlösch-Zeile nennen
  das Script jetzt absolut, mit `~/` gekürzt. Nach einem `cd` im Bash-Tool
  stand die Shell in einem Unterverzeichnis, der relative Aufruf endete mit
  `No such file or directory`, und die `rm`-Zeile hätte das Script liegen
  lassen.

### 1.75.0

- **wiki: Kundendaten, Ablösung, erlaubte Feldwerte - alles nur auf Freigabe
  des Wikis.** Ein Wiki nimmt Kundendaten auf, wenn seine `CLAUDE.md` die
  Zeile `Kundendaten: aufgenommen` trägt. Typen unter `supersede` in der
  `wiki-schema.json` werden abgelöst statt überschrieben: neue Entity, die alte
  bekommt Ablöse-Status und Link auf die Nachfolgerin; `query` zitiert die
  Nachfolgerin, `refactor` baut die alte nicht um. Der Lint prüft dazu den
  Link und, mit `values` im Schema, die erlaubten Werte je Feld. Ohne diese
  Einträge bleibt alles wie bisher; Lint-Ausgabe der bestehenden Wikis
  unverändert. Auslöser: ein Projekt-Wiki, dessen Gegenstand Kunden und
  nachvollziehbare Entscheidungen sind.

### 1.74.0

- **sally: Review-Workflow nach Calls.** Neuer Ablauf in
  `sally/references/review.md`, aufgerufen mit `/sally review <aufnahme>`:
  Rahmen und Zieltask prüfen, Ziel und Empfänger vorab klären, Transkript von
  Anfang an lesen, Sprecher per Textprobe zuordnen, gruppieren, Tasks suchen,
  je Gruppe kompakt entscheiden (Default „nichts") und sofort schreiben,
  Protokoll aus dem abgestimmten Stand, Kimai, Abschlussliste. Jeder Schritt
  mit Abschlusskriterium. Glossar: optionale Spalte `nur bei`, damit ein echter
  Vorname nicht als verhörter Kundenname ersetzt wird. Auslöser: vier
  Review-Sessions ohne festen Ablauf, mit wiederholten Fehlern.

### 1.73.37

- **kanboard: Mail wird zum Arbeitsauftrag.** `/kanboard new` übernimmt eine
  eingefügte Mail nicht mehr wörtlich, sondern macht daraus Ziel, Offen,
  Umsetzung und Rückmeldung, dazu die Herkunft in einem Satz. Signatur und
  Disclaimer fallen weg. Workflow-Schritt 1: Beschreibung = was zu tun ist.
  Auslöser: CR4962, dort landete die Mail samt Kopfzeilen im Task.

### 1.73.36

- **install.sh: Hinweis auf fehlende WordPress-Skills.** Am Ende prüft
  `install.sh`, ob die sieben offiziellen WordPress-Skills, auf die `wp-azedo`
  weiterleitet, in `~/.claude/skills/` liegen. Fehlt einer, gibt es Klon- und
  Link-Befehl aus; eingerichtet wird nichts. Liegt noch der abgelöste
  `wordpress-pro` dort, kommt ein Hinweis zum Entfernen. Auslöser: am Mac
  fehlten die Skills unbemerkt, dafür lag `wordpress-pro` noch da.

### 1.73.35

- **README: Skill-Liste und Kontextbudget.** Regel ergänzt: erst die
  Description kürzen, `name-only` nur für Skills mit Wiki-Verweis, Router oder
  ausdrücklichem `/name`. Dazu host-eigene Skills außerhalb des Repos
  (`whatsapp-desktop` am Mac) und das Entfernen ersetzter Fremd-Skills
  (`wordpress-pro`). Auslöser: am Mac fehlte `xlsx` die Description, weil das
  Budget voll war.

### 1.73.34

- **kanboard: `replace-file`.** Neues Subcommand ersetzt einen Anhang in einem
  Schritt: erst die neue Fassung anhängen, danach alle älteren Anlagen mit
  demselben Dateinamen entfernen (`removed` im Ergebnis). Scheitert der Upload,
  bleiben die alten unberührt. Antwortet `removeTaskFile` mit PHP-Warnings statt
  JSON, landet die ID in `failed` und das Script endet mit Exit-Code 1.
  Auslöser: beim Aktualisieren einer Handoff-Anlage hingen mehrere gleichnamige
  Fassungen am Task, weil das Entfernen ein eigener Schritt war.

### 1.73.33

- **google-analytics: Zugriffsverwaltung.** Neue Subcommands `list-access`,
  `add-access` und `remove-access` auf Konto- (`--account`) oder
  Property-Ebene (`-p`), Rollen viewer, analyst, editor und admin. Grundlage
  ist die Admin API v1alpha `accessBindings`. `add-access` meldet eine schon
  vorhandene Bindung, statt sie zu ändern. Der Service Account braucht dafür
  selbst die Rolle Administrator auf der Ebene, sonst kommt 403.

### 1.73.32

- **md2pdf: breite Tabellen.** Die erste Tabellenspalte bricht im
  eingebauten CSS nicht mehr um, Zeilentitel bleiben einzeilig. Neue Option
  `--compact-tables` setzt Tabellen in 9.5pt mit engerem Padding, damit eine
  Tabelle mit vielen Spalten auf eine Seite passt; sie wirkt auch zusammen
  mit `--css`. Auslöser: eine sechsspaltige Prognose-Tabelle lief auf zwei
  Seiten.

### 1.73.31

- **imap: `delete-attachment` im `batch`.** Bisher ging das Entfernen nur
  einzeln, mit einem Login je Mail - beim Ausdünnen eines Gesendet-Ordners
  über Jahre also Hunderte Logins. Im Batch reichen `action`
  `delete-attachment`, `uid` und `folder`; ohne `name`/`index` fallen alle
  Anhänge außer den inline eingebetteten. Mails ohne Anhang oder mit
  Signatur melden einen Fehler und der Lauf geht weiter.

### 1.73.30

- **README: `novamira` auf `name-only`.** Seine Description beansprucht jede
  WordPress-Aufgabe, gilt aber nur für Sites, die über Novamira verwaltet
  werden; `wp-azedo` leitet dorthin weiter.

### 1.73.29

- **README: WordPress-Code-Skills auf `name-only`.** Die sieben offiziellen
  Skills (`wp-block-development`, `wp-block-themes`, `wp-patterns`,
  `wp-performance`, `wp-plugin-development`, `wp-project-triage`,
  `wp-rest-api`) belegten rund 690 Tokens der Skill-Liste; `wp-azedo` leitet
  namentlich zu ihnen weiter. Auf Servern ohne Chrome zusätzlich
  `claude-in-chrome`.

### 1.73.28

- **README: `google-workspace` auf `name-only`.** Der Sync-Skill belegte rund
  330 Tokens der Skill-Liste, ohne dass ein Google-Workspace-Connector
  verbunden ist; damit bekommt `pptx` seine Description zurück.
- **README: `find-skills` auf `name-only`.**

### 1.73.27

- **README: Sync-Skills auf `name-only`.** `skillOverrides` wirkt auch auf die
  Skills aus dem claude.ai-Account-Sync, mit dem kurzen Namen als Schlüssel;
  die Doku sagt dazu nichts. `built-in-browser`, `chrome-browser`,
  `computer-use`, `import-memory` und `morning` ergänzt - zusammen rund 1.000
  Tokens, die den Office-Skills ihre Description zurückgeben.

### 1.73.26

- **Descriptions gekürzt, gegen das Budget der Skill-Liste.** Die Skill-Liste hat
  ein Zeichenbudget von rund 1 % des Kontextfensters; läuft sie über, verlieren die
  am seltensten genutzten Skills ihre Description und greifen nur noch per
  `/name`. 23 Skills von 450 bis 620 auf 200 bis 380 Zeichen gekürzt, eine
  wörtliche Formulierung pro Fall, Abgrenzungen zu Nachbar-Skills bleiben.
- **README: Abschnitt „Skill-Liste und Kontextbudget“.** Hält die
  `skillOverrides` und abgeschalteten Plugins fest, die auf jedem Arbeitsrechner
  gleich gesetzt werden. Die Nutzungszahlen, nach denen Descriptions wegfallen,
  zählt jeder Host für sich.

### 1.73.25

- **`kanboard`: `patch-description` und `patch-handoff` unter den häufigsten
  Aufrufen.** Beide gab es schon, sie standen aber nur in den Referenzen. Ohne
  sie wurden Beschreibung und Handoff für jede kleine Änderung komplett
  geladen, per eigenem Snippet ersetzt und zurückgeschrieben.
- **`wiki`: harvest prüft Kandidaten gegen den aktuellen Stand.** Ein Kandidat,
  der einen in der Sitzung selbst geänderten Zustand beschreibt, wird gegen den
  Stand nach der Änderung formuliert. Auslöser: eine schon behobene
  Abweichung wurde als geltende Erkenntnis vorgelegt.

### 1.73.24

- **`tcsh`: ungequotetes `#` in der Entscheidungsmatrix.** tcsh liest ein `#`
  ohne Anführungszeichen als Kommentarbeginn, auch mitten im Wort (etwa im
  `sed`-Ausdruck `s,^,#,`). Der Rest der Zeile fällt weg, Befehle hinter `;`
  laufen still nicht. Abhilfe: in `'…'` quoten oder das Script per STDIN an `sh`.

### 1.73.23

- **`kimai`: neues Subcommand `open-hours`.** Summiert die nicht als exportiert
  markierten Stunden seit einem Stichtag je Kunde und Monat, über alle User;
  `--detail` teilt nach Projekt und Tätigkeit mit erstem und letztem Tag,
  `--customer` filtert, `--json` statt Tabelle. Auslöser: die Frage nach noch
  nicht verrechneten Stunden wurde beim Rechnungslauf ad hoc über
  `list-timesheets` zusammengebaut. Das Rezept dafür (Pflicht `--user all`,
  seitenweise abrufen, Kundenname aus `list-projects`) steht jetzt in
  `references/timesheets.md`. Die Seitenschleife endet über `X-Total-Pages`,
  weil Kimai hinter der letzten Seite mit 404 antwortet.

### 1.73.22

- **`handoff`: Fortschreiben ersetzt den Stand, statt anzufügen.** Ein
  Übergabedokument war nach 26 Fortschreibungen auf über 400 Zeilen
  gewachsen, weil Fall 3 jedes Mal als „oben anfügen" umgesetzt wurde;
  Erledigtes blieb stehen, Stand und nächste Schritte waren veraltet. Fall 3
  legt jetzt fest, dass der laufende Stand ersetzt wird und Erledigtes
  wegfällt. Fertig ist die Fortschreibung unter ~200 Zeilen und ohne veralteten
  Abschnitt; das gilt auch für das Handoff-Feld eines Tasks.

### 1.73.21

- **`sally`: Glossar für verhörte Namen.** Die Transkription schreibt
  wiederkehrende Eigennamen falsch, und die Fehler ziehen sich in die
  Zusammenfassung. Der Skill liest vor dem Auswerten
  `~/.claude/sally-glossar.md` (außerhalb des Repos, weil es Kundennamen
  enthält; Vorlage `sally-glossar.md.example`) und setzt den gemeinten Namen
  ein. Neu ist auch der Hinweis, dass die Sprecherzuordnung unzuverlässig ist:
  eine Person kann auf mehrere `Speaker` verteilt sein.

### 1.73.20

- **`bridge`: neues Kommando `peer <adresse> [alias]`.** Merkt die
  Gegenstelle für die laufende Session, statt sie per Prompt („die
  Spec-Session erreichst Du mit bridge:…") mitzugeben. Das Script prüft das
  Format `bridge:session_…` und bricht bei der eigenen Adresse ab; den Alias
  ersetzt das Modell vor `send` selbst durch die Adresse. Es wird nichts
  gespeichert.

### 1.73.19

- **`md2pdf`: Warnung bei geradem `"` an `**`.** Ein gerades
  Anführungszeichen direkt oder nur durch Satzzeichen getrennt vor oder nach
  `**` stört pandocs Smart-Quotes; die Fettschrift brach und die Sternchen
  standen im PDF. Das Script nennt die betroffenen Zeilen vor dem Rendern,
  `SKILL.md` hat dazu einen Troubleshooting-Eintrag. Smart-Quotes bleiben an,
  damit sich die Typografie der übrigen Dokumente nicht ändert.

### 1.73.18

- **`kanboard`: projektlokales `.env` ohne `KANBOARD_*` wird übersprungen.**
  Ein `.env` im Arbeitsverzeichnis, das nur Schlüssel anderer Dienste führte,
  brach jeden Aufruf mit `KANBOARD_URL not set` ab; jeder Aufruf brauchte
  `KANBOARD_ENV=~/.env` davor. Das Script fällt jetzt wie `kimai` auf `~/.env`
  zurück. `SKILL.md`, `references/setup.md` und README angepasst.

### 1.73.17

- **`forgejo`: SKILL.md auf echte Umlaute umgestellt.** Die Datei war samt
  `description` durchgehend mit ae/oe/ue geschrieben; der Trigger „der Push
  haengt" traf damit nicht, was ein User tippt. Code, Befehle und englische
  Fehlermeldungen bleiben unverändert.

### 1.73.16

- **`forgejo`: Repo- und Org-Anlage dokumentiert.** Der Skill wurde für ein neues
  Repo für ungeeignet gehalten, weil `description` und SKILL.md nur Adopt und
  Zugang nannten. Neuer Abschnitt „Repo oder Organisation anlegen" mit
  `forgejo api` (`GET` als 404-Vorprüfung, `POST orgs/<org>/repos` bzw.
  `POST orgs`), `description` um die Anlage ergänzt.

### 1.73.15

- **`imap`: Triage-Ablauf listet mit `-n 0`.** `list` liefert ohne `-n` nur die
  neuesten 50 Mails je Konto; ältere blieben bei der Triage ungesehen im
  Posteingang liegen (2026-10-25: 13 Monit-Alerts). Schritt 2 des Ablaufs
  verlangt jetzt `list --json -n 0` und nennt das Abschlusskriterium.

### 1.73.14

- **`kanboard`: `--start` mit reinem Datum setzt 00:00.** Kanboard ergaenzte bei
  `--start YYYY-MM-DD` die aktuelle Uhrzeit, die Referenz behauptete 00:00. Das Script haengt jetzt bei `create-task` und
  `update-task` selbst ` 00:00` an; eine angegebene Uhrzeit bleibt. `--due`
  bleibt unveraendert.

### 1.73.13

- **`swaks`: `--send` aus `$M` heraus meldet nicht mehr Exit 1 nach dem Versand.**
  Stand die Shell beim Aufruf im Versand-Verzeichnis, loeschte der Helper es nach
  dem Versand, und die Shell endete ohne Arbeitsverzeichnis mit Exit 1 - obwohl
  die Mail raus war. Wer dem Exit-Code folgte, sendete doppelt. `build_mail.py`
  laesst das Verzeichnis jetzt liegen, wenn das Arbeitsverzeichnis darin liegt,
  und nennt es in `cleanup_errors`. SKILL.md: `--send`/`--draft` aus dem
  Projekt-Root aufrufen, bei Exit ≠ 0 zuerst `ok` und `queued_as` lesen.

### 1.73.12

- **`wiki`: Lint warnt bei Aussagen zum Patch-Stand ohne `stale_after`.**
  `lint-wiki.py` sucht im Fliesstext nach "kein Patch", "ohne Sicherheitsfix",
  "nur Mitigation", "Backport nur" und "nicht gepatcht" und meldet einen Artikel
  ohne `stale_after` als Warnung. Das Muster ist bewusst eng: "kein Update" und
  "kein Fix" stehen im Wiki fuer Lizenzprobleme oder untaugliche Massnahmen und
  bleiben draussen. Drei neue Faelle in `test-lint-wiki.py`.

### 1.73.11

- **`wiki`: Aussagen zum Patch-Stand bekommen ein `stale_after`.** Neue
  Schreibregel: ein Artikel mit einer Aussage wie "kein Fix", "nur Mitigation"
  oder "Backport nur bei X" traegt `stale_after` auf Pruefdatum plus vier
  Wochen. Ausloeser: "kein Patch" stand weiter im Wiki, obwohl der Hersteller
  inzwischen einen Quellpatch veroeffentlicht hatte; aufgefallen ist das erst
  bei einer ausdruecklich beauftragten Recherche.

### 1.73.10

- **`kanboard`: neue Befehle `patch-description` und `patch-handoff`.** Beide
  ersetzen den Text aus `--old-file` durch den aus `--new-file` und lassen den
  Rest der Beschreibung bzw. des Handoffs stehen. Kommt der alte Text nicht
  genau einmal vor, brechen sie mit Exit-Code 1 ab und schreiben nichts;
  `patch-handoff` lehnt zusaetzlich ein leeres Ergebnis ab. Bisher ging eine
  Teilaenderung nur ueber Lesen, Ersetzen per Hand-Script und Zurueckschreiben
  des ganzen Feldes.

### 1.73.9

- **`kanboard`: Hinweis zum Ausgabeformat von `get-handoff`.** Der Hinweis
  "Output ist JSON" galt fuer `get-handoff` nicht: ohne `--output` kommt der
  Handoff als Klartext, mit `--output` landet er in der Datei und nur die
  Meldung ist JSON. Ausloeser: ein `json.load` auf die Ausgabe brach ab,
  nachdem die Beschreibung schon geschrieben war, der Handoff aber noch nicht.

### 1.73.8

- **`bang`: Beispiel loescht wieder das Script.** Claude Code ersetzt beim
  Laden eines Skills mit Argument den Positionsparameter fuer den
  Scriptnamen durch das Argument - auch in der Form mit geschweiften
  Klammern. Aus der Selbstloesch-Zeile des Beispiels wurde so
  `rm -f -- "<argument>"`. Das Beispiel traegt jetzt den Pfad
  `.tmp/bang-<slug>-<hex>.sh` woertlich.

### 1.73.7

- **`wp-rcb`: neuer Befehl `set-legal-basis`.** Setzt die Rechtsgrundlage
  (`legalBasis`) eines Dienstes auf `consent`, `legitimate-interest` oder
  `legal-requirement`, unter WPML in allen Sprach-Posts. Ohne `yes` nur
  Vorschau je Post, mit `yes` samt Export davor unter `backup`; danach wird
  der RCB-Cache geleert. Bisher ging das nur per `wp post meta update`, ohne
  Vorschau und Sicherung.

### 1.73.6

- **`swaks`: Komma im Anzeigenamen zerlegt die Empfaengerliste nicht mehr.**
  `--send` trennte `--to`/`--cc`/`--bcc` per `split(",")`, auch innerhalb
  eines Anzeigenamens in Anfuehrungszeichen. Aus `"Firma AG, IT" <it@...>`
  wurden zwei ungueltige RCPT; der Relay lehnte genau diesen Empfaenger ab,
  stellte den uebrigen trotzdem zu, und die Mail landete nicht in Gesendet.
  Die Envelope-Liste kommt jetzt aus `email.utils.getaddresses` und enthaelt
  nur die nackten Adressen; ein Teil ohne `@` (Komma ohne Anfuehrungszeichen)
  bricht vor dem Versand ab.

### 1.73.5

- **`kanboard`: Regel zum Inhalt eines Handoffs.** Eine Aussage ueber Daten nennt
  die Pruefung, auf der sie beruht, oder steht als ungeprueft da; loest der
  Handoff einen Plan aus einem Kommentar ab, nennt er diesen Kommentar.
  Ausloeser: ein Handoff fuehrte einen Nachtrag als offen, der laengst
  identisch war, kannte einen zweiten fehlenden Datensatz nicht und
  widersprach einem aelteren Kommentar, ohne ihn zu nennen.

### 1.73.4

- **`cloudns`: Gegenprobe wartet auf den neuen Serial.** Nach `add` und
  `modify` zeigten alle Nameserver noch den alten Wert, weil die Abfrage
  unmittelbar nach dem Schreiben lief; ein NS hinkte rund eine Minute nach.
  Die Gegenprobe holt jetzt den Serial per `soa-details.json` und wartet bis
  zu 180 s, bis jeder NS ihn ausliefert. Wer ihn dann noch nicht hat, wird
  markiert. NS mit fremdem Primary im SOA (Zone noch nicht delegiert) werden
  nicht abgewartet.

### 1.73.3

- **`bridge`: Zustellhinweise und Korrekturen.** Die lange Form des
  Zustellhinweises (`delivery is not confirmed: it has not reported that it
  can receive cross-session messages …`) steht jetzt bei den harmlosen
  Hinweisen; auch auf sie kam ein `ack` zurück. Neue Regel unter "Senden":
  Die Script-Ausgabe geht unverändert raus, eine Korrektur wird neu gebaut.

### 1.73.2

- **`cloudns`: `create-zone`.** Legt eine Master-Zone über `register.json`
  an, mit Dry-Run als Default. `--ns` (mehrfach) setzt statt der Default-NS
  von ClouDNS eigene NS-Records, etwa Vanity-Nameserver; nach dem Anlegen
  prüft der Befehl die Zone per `list-zones` und zeigt ihre Records.
  Hinweis in der SKILL.md: Vor der Delegation beim Registrar prüft die
  Gegenprobe gegen die alten Nameserver.

### 1.73.1

- **`sally`: nur per `/sally` aufrufbar** (`disable-model-invocation: true`).
  Der Skill lädt sich nicht mehr von selbst; die `description` ist nur noch
  eine Zusammenfassung ohne Trigger-Formulierungen und kostet keinen Kontext.

### 1.73.0

- **Neuer Skill `sally`.** Liest Meeting-Aufnahmen aus Sally AI über die
  Public API v1.0: `recordings` (mit `--since`/`--until`), `summary` und
  `transcript` als Dokument (Markdown, Text, PDF, DOCX u.a.) oder mit
  `--json` strukturiert, `download` legt beides in `.tmp/` ab, `search`
  durchsucht die Zusammenfassungen. Nur lesend; Token und Directory aus
  `~/.claude/sally.json` (Vorlage `sally.json.example`). 429 wird mit
  Wartezeit wiederholt, der Token erscheint in keiner Ausgabe.

### 1.72.7

- **`wp-rcb`: `create-blocker` und `check-groups`.** `create-blocker` legt
  einen Content Blocker an (Regeln zeilenweise per `--input`, Dienste per
  `post_name`) und läuft über den Import - mit Vorschau, Duplikatprüfung und
  `backup`. `check-groups` vergleicht je Gruppe den Term-`count` mit den
  veröffentlichten Diensten: RCB liefert eine Gruppe mit `count` 0 nicht aus,
  die Pixel luden dadurch ohne Einwilligung.
- **`wp-rcb`: `consent-test.mjs`.** Neuer Durchlauf "auswahl" mit
  `--groups <name,…>` (individuelle Auswahl einzelner Gruppen), läuft jetzt
  standardmäßig ohne Fenster; `--headed` ersetzt `--headless`.

### 1.72.6

- **`kanboard`: Ausnahme Phasenwechsel beim Kimai-Write-back.** Wechselt die
  Buchung im selben Kimai-Projekt nur zwischen Spezifikation und Entwicklung
  (in beide Richtungen), wird der `kimai:`-Tag per `set-kimai` mitgezogen und
  gemeldet, statt nur gemeldet zu werden. Auslöser: eine projektbezogene
  Memory verlangte das Mitziehen, der Skill nur die Meldung.
- **`kimai`:** Die doppelt geführte Write-back-Regel verweist jetzt auf den
  kanboard-Skill, Abschnitt "Kimai-Präfix".

### 1.72.5

- **`kimai`: `log --shortcut` nennt bei unbekanntem Shortcut die durchsuchten
  Dateien.** Steht die Shell außerhalb des Projekts (etwa im Skill-Verzeichnis),
  fehlt die projektlokale Datei, und die Meldung sah aus wie ein fehlender
  Shortcut. Jetzt folgt ein Hinweis auf das Arbeitsverzeichnis; die Suche
  aufwärts zählt `~/.claude/kimai-shortcuts.json` dabei nicht als Projektdatei.
  SKILL.md: ID-Lookup sucht aufwärts, nicht nur im Arbeitsverzeichnis.

### 1.72.4

- **`wp-rcb`: `set-cookie`.** Cookie-Definitionen (`technicalDefinitions`)
  eines Dienstes anlegen, ändern oder entfernen, mit Vorschau, `backup` und dem
  Stand je Sprach-Post (`posts`). Auslöser: einem Dienst fehlten die Cookies,
  die PixelYourSite für die Einwilligung abfragt, das Pixel lud dadurch ohne
  Einwilligung; nachgetragen wurden sie bisher per eigenem `eval-file`-Script.

### 1.72.3

- **`wp-rcb`: `consent-test.mjs` wartet nach dem Banner-Klick auf das Cookie
  `real_cookie_banner*`.** Der Reload direkt nach dem Klick verwarf die
  Einwilligung, die Phase "alle akzeptieren" maß dasselbe wie "ohne" (Prüflauf
  gegen eine DEV-Site). Neue Ausgabe "Einwilligung gespeichert" samt Warnung,
  wenn das Cookie ausbleibt.

### 1.72.2

- **`wp-rcb`: `consent-test.mjs`.** Browser-Test mit Playwright in drei
  Durchläufen (ohne Einwilligung, "nur essenzielle", "alle akzeptieren"):
  fremde Hosts, `gcs=`-Werte und fremde Cookies je Durchlauf. Normaler
  User-Agent, mit Fenster, Banner-Klick über `getByRole`/`getByText` (RCB
  rendert im Shadow-DOM), Warten auf `load` statt `networkidle`. Abgeleitet aus
  einem Testlauf am Mac; Playwright gibt es für FreeBSD nicht.

### 1.72.1

- **`wp-rcb`: Import-Vorschau vollständig.** Ein Test auf DEV zeigte, dass der
  Import auch Banner-Texte/-Design und Name/Beschreibung bestehender Gruppen
  überschreibt. Die Vorschau listet das jetzt (`banner`, `groups` mit
  „unverändert" bzw. „überschreiben") und warnt vor Cookie-Hosts, die weder zur
  Quell- noch zur Ziel-Domain passen (DEV-Klone mit Live-Domain). SKILL.md:
  Rücknahme über `backup` + `import yes`, Werte mit Leerzeichen nur per
  `--input`.

### 1.72.0

- **Neuer Skill `wp-rcb`:** Real Cookie Banner per WP-CLI. `rcb.php` läuft per
  `wp eval-file -` über STDIN auf dem Server (Lesen: `services`, `service`,
  `blockers`, `banner-links`, `settings`, `revisions`, `export`; Schreiben mit
  Vorschau und Sicherung unter `backup`: `import`, `set-code`, `set-setting`,
  `clear-cache`). Das lokale Script `rcb` baut die Payload samt Eingabedatei,
  zeigt mit `frontend` den ausgelieferten Dienst-Code und vergleicht mit `diff`
  zwei Exporte oder Einstellungen. Der Import prüft die RCB-Version, meldet
  Duplikate durch abweichende Slugs und schreibt Cookie-Hosts auf die
  Ziel-Domain um.
- **`wp-azedo`:** Routing auf `wp-rcb`.

### 1.71.7

- **`imap`: `next-uid` und `list --since-uid`.** `next-uid` liest `UIDNEXT`
  eines Ordners per `STATUS` (JSON zusätzlich mit `uidvalidity`) - der
  Start-Marker eines Testlaufs, der auch bei leerem Ordner und nach Löschen
  stimmt. `list --since-uid S` sucht serverseitig mit `UID S:*` und filtert
  zusätzlich auf `uid >= S`, weil `S:*` immer mindestens die letzte Mail
  liefert. Der Fallstrick aus 1.71.3 („Start-UID = `list -n 1`") ist dadurch
  ersetzt: `list -n 1` liefert nur die höchste vorhandene UID.

### 1.71.6

- **Descriptions gekürzt** auf eine Nutzerformulierung pro Fall, Synonyme
  zusammengelegt (Regel aus `writing-for-agents`): `cloudns`, `wp-azedo`,
  `forgejo`, `meta-ads`, `swos`, `kanboard`, `ripgrep`, `imap` - von 629 bis
  916 auf 341 bis 590 Zeichen. Die Ausschlussliste von `swos` und die
  Zuständigkeitsgrenzen von `cloudns` und `forgejo` bleiben.
- **`lint-skills.py`:** Warnung ab 600 Zeichen Description.

### 1.71.5

- **`lint-skills.py`:** Fehler, wenn die Kopfzeile `# version <x.y.z>` eines
  Scripts nicht auf der Version in `VERSION` steht. Der pre-commit-Hook
  blockiert damit einen Release, der die Kopfzeilen nicht mitzieht.

### 1.71.4

- **`lint-skills.py`:** Fehler, wenn CHANGELOG.md keinen Abschnitt für die
  Version in `VERSION` hat. Der pre-commit-Hook blockiert damit einen Release,
  der nur `VERSION` hochzählt.
- **CHANGELOG.md:** Die fehlenden Abschnitte 1.70.2 bis 1.70.6 sind aus den
  Commits nachgetragen.
- **Kopfzeilen `# version` der Scripts** auf den aktuellen Stand gezogen; bei
  1.71.3 waren sie auf 1.71.2 stehengeblieben.

### 1.71.3

- **`imap`: `list -n` nimmt verlässlich die höchsten UIDs.** `search_uids`
  sortiert die SEARCH-Treffer selbst, statt der Reihenfolge des Servers zu
  vertrauen (RFC 3501 schreibt keine vor). SKILL.md, Fallstricke: `list` ist
  aufsteigend nach UID sortiert, die neueste Mail steht am Ende; die Start-UID
  eines Testlaufs ist die Zeile von `list -n 1`.

### 1.71.2

- **`wp-pys`: neue Operation `set-option` (3.9).** Setzt einen bestehenden,
  skalaren Schlüssel einer Option in `wp_{blog}_pys_options` (z.B.
  `pys_core.gdpr_real_cookie_banner_integration_enabled`): Probelauf ohne `run`,
  Typ-Guard, alter Rohwert als base64-Backup, danach Gegenlesen samt
  Schlüsselanzahl. Consent-Abschnitt: GA wartet nur auf den Real Cookie Banner,
  wenn der PYS-Schalter `true` **und** `rcb-banner-active = 1` ist, sonst
  `gcs=G111`. GA4-Tests headed, weil GA4 `HeadlessChrome` als Bot verwirft.

### 1.71.1

- **`imap list`:** `--larger <größe>` sucht übergroße Mails per IMAP-`SEARCH
  LARGER`, `--sort size` zeigt die größten zuerst (`-n` dann über alle Ordner).
  `-f` ist mehrfach angebbar, `--all-folders` durchsucht alle Ordner eines
  Kontos; die Textausgabe nennt dann den Ordner zur UID.

### 1.71.0

- **`imap`: neuer Befehl `delete-attachment`.** Entfernt Anhänge aus einer Mail
  im Postfach wie Thunderbirds "Löschen": die bereinigte Fassung kommt per
  `APPEND` mit Flags und INTERNALDATE in denselben Ordner, erst danach geht das
  Original in den Papierkorb (nie expunge, die UID ändert sich). Platzhalter
  wie bei Thunderbird (`text/x-moz-deleted`, `X-Mozilla-Altered`). Auswahl wie
  bei `save-attachment`, `--save` schreibt vorher heraus, `--dry-run`.
  Signierte und verschlüsselte Mails werden abgelehnt.

### 1.70.6

- **`imap`:** Sonderrollen (`sent`, `trash`, `junk`, `archive` …) gelten jetzt
  auch bei `-f/--folder`, nicht nur bei `-t/--target`.
- **`writing-for-agents`** greift auch, wenn eine Skill-Änderung erst
  vorgeschlagen wird.
- **Review-Guard Punkt 7:** Allgemein formuliert heißt auch keine Kopplung an
  ein Projekt, einen Host oder die Konvention eines anderen Skills.

### 1.70.5

- **`wiki`, harvest Schritt 6:** Vor dem Schreiben `git status` unter
  `WIKI_ROOT` lesen; fremde uncommittete Änderungen melden und getrennt
  committen lassen. Fertig ist der Harvest erst mit `lint` ohne Fehler, Commit
  und leerem `git status`.

### 1.70.4

- **`swaks`: `build_mail.py` räumt auf.** Nach Exit `0` von `--send`/`--draft`
  wird das `mktemp`-Verzeichnis der `.eml` gelöscht (Personendaten), bei Exit
  `1` und `3` bleibt es. Jeder Lauf löscht zusätzlich `mail.*`/`reply.*` im
  selben `.tmp/`, die älter als 7 Tage sind. Das JSON nennt sie in `cleaned` und
  die Größe der `.eml` in `bytes`.

### 1.70.3

- **`imap`:** Schreibende Aktionen und `batch` prüfen vorab per `UID SEARCH`, ob
  die UID im Ordner existiert. `STORE`, `COPY` und `MOVE` meldeten bei einer
  fehlenden UID `ok`, auch im Probelauf.

### 1.70.2

- **`imap`:** `move`, `copy`, `delete`, `spam`, `seen`, `unseen`, `flag` und
  `unflag` nehmen mehrere UIDs je Aufruf und erledigen sie mit einem Login. Das
  JSON hat bei mehreren UIDs die Form von `batch`.

### 1.70.1

- **`retro`:** Ohne Argument nimmt der Skill die aktuelle Session nur, wenn sie
  vor `/retro` schon Arbeit enthält, sonst die letzte. Das neue Script
  `scripts/session-digest` liefert die Kurzfassung eines Session-Logs (letzte,
  per Session-ID oder per Stichwort), statt dass der Agent jedes Mal einen
  eigenen `jq`-Filter baut.
- **Commit-Konvention** in der Repo-`CLAUDE.md`: Präfix `CR<id>: ` nur bei
  aktivem CR-Kontext, wie im `kanboard`-Skill.

### 1.70.0

- **Neuer Skill `writing-for-agents`.** Regeln für Texte, die ein Agent liest
  (Skills, CLAUDE.md, Memory, Wiki-Procedures): Context Pointer,
  Informationshierarchie, Abschlusskriterien, Leitbegriffe, Ausdünnen und
  No-ops, dazu die Ablageorte mit ihren Kontextkosten. Angepasster Fork von
  `mattpocock/skills` (MIT). Drei Punkte neu entschieden: eine wörtliche
  Nutzerformulierung pro Fall in der `description` (Synonyme zusammengelegt),
  FALSCH/RICHTIG-Paare nur noch für Fehlerbilder, sonst positiv formulieren,
  Doppelung neben einem Pointer nur nach belegtem Versagen.
- **Neuer Skill `retro`** (nur per `/retro`). Retrospektive einer Session:
  schlägt Verbesserungen an CLAUDE.md, Memory, Skills, Wiki und Hooks vor,
  je Kandidat mit Beleg aus der Session, setzt nichts selbst um. Angepasster
  Fork von `mattpocock/skills` (MIT), Maßstab ist `writing-for-agents`.
- **Description-Regel** in der Repo-`CLAUDE.md` und in der Checkliste von
  `skills-review-guard.py` auf eine Formulierung pro Fall umgestellt.

### 1.69.4

- **`wp-azedo` - Checkliste, Einleitung:** nennt neben passierten Fehlern auch
  solche, die im Code und per Test belegt sind.

### 1.69.3

- **`wp-azedo` - Checkliste, Navigation:** Ein `render_block_*`-Filter bekommt
  in `$block['attrs']` die gespeicherten Werte, gebundene stehen nur in
  `$instance->attributes`. Geprüft an WP 7.1.3 mit einem Link, dessen
  gespeicherte URL vom Permalink abweicht.

### 1.69.2

- **`wp-azedo` - Abnahme-Checkliste ergänzt** um Befunde aus einem
  Kundentheme: `get_block_wrapper_attributes()` in `render.php` (bei
  ACF-Blöcken samt `"align": false`), `filemtime` auch in `view.asset.php`,
  `/wp-json/wp/v2/users` für Gäste sperren, `WP_DEVELOPMENT_MODE` auf DEV gegen
  den Pattern-Cache. Die Navigationsregel ist korrigiert: ein Seiten-Link folgt
  einer Slug-Änderung nur mit dem Binding `core/post-data`, sonst rendert core
  die gespeicherte URL (geprüft an WP 7.1.3).

### 1.69.1

- **`wp-azedo` - Description ergänzt.** Lädt jetzt auch ohne das Wort
  WordPress: mu-plugin, REST-Endpunkt, DB-Export und Plugin-Updates einer Site
  stehen als Anlässe drin. Trigger-Test mit vier typischen Anfragen und je
  zwei Läufen: vorher 5 von 8, jetzt 8 von 8.

### 1.69.0

- **Neuer Skill `wp-azedo`.** Einstieg und Routing für WordPress-Aufgaben:
  klärt über das Infra-Wiki, wo die Site liegt, und leitet je Aufgabe an die
  offiziellen WordPress-Skills (Code) oder die azedo-Skills (Betrieb, Inhalte)
  weiter. Bringt die azedo-Regeln mit (kein Docker, `php-formatting`,
  `eval-file -`, kein `--allow-root`, Locale vor Core-Updates) und in
  `references/` ACF, Abnahme-Checkliste und Go-Live-Liste. Die offiziellen
  Skills installiert `install.sh` nicht; README und SKILL.md nennen Quelle und
  Ablage.
- **`wp-rest` und `wp-cli` - Verweise auf `wp-azedo`.** `wp-rest` grenzt sich
  gegen `wp-rest-api` ab (Inhalte pflegen statt Endpunkte bauen); der Verweis
  auf den nicht mehr eingebundenen `wordpress-pro` entfällt in beiden.

### 1.68.2

- **`wp-nf` - Formular aus Definition anlegen statt `import_form()`.** Per CLI
  legt `import_form()` Formular und Actions an, die Felder aber leer: die
  Feld-Settings schreibt der Hintergrundprozess `update-fields`, der vom CLI aus
  nicht anläuft. `references/export-import.md` warnt davor und ersetzt das
  Import-Snippet durch `nf-create-form.php`: Aufbau über die Model-API, Abgleich
  der Spalten `order`, `required` und `label_pos` aus der Meta, Cache im eigenen
  Aufruf. An einer Kopie gegen das Original verifiziert (Ninja Forms 3.15.5).

### 1.68.1

- **`kimai` - `--user all` bei `list-timesheets`.** Ohne Angabe liefert die
  API nur die eigenen Buchungen; eine Projektauswertung ohne `--user all`
  unterschlug rund 90 % der Stunden. Der Hinweis steht jetzt in
  `references/timesheets.md`.
- **`mail-as-me` - Anhänge im Versand-Ablauf.** `references/versand.md` nennt
  `--attach <datei>` am Bau-Aufruf; Bau, `--verify` und `--send` bleiben gleich.

### 1.68.0

- **Neuer Skill `bang`.** Ein langer oder mehrzeiliger Befehl, den der User per
  `!` ausführen soll, geht als Wegwerf-Script nach `.tmp/bang-<slug>-<hex>.sh`;
  der User bekommt nur `! sh .tmp/bang-….sh`. Das Script löscht sich in der
  ersten Zeile selbst, Remote-Befehle laufen per STDIN-Heredoc an `sh`. Greift
  selbsttätig ab 80 Zeichen, Heredoc oder mehreren Zeilen.

### 1.67.3

- **Lint ohne Warnungen.** Referenzdateien verweisen nicht mehr direkt
  aufeinander (`humanizer-de`, `mail-as-me`, `wiki`, `wp-cli`, `wp-nf`); sie
  nennen den Abschnitt und die Referenz, der Einstieg läuft über die SKILL.md.
  `regelkatalog.md` und `textsorten.md` (`einfache-sprache`) sowie
  `patterns.md` (`humanizer-de`) haben eine Inhaltsangabe.

### 1.67.2

- **Lint erkennt `**Inhalt:**`.** Die Prüfung auf eine Inhaltsangabe verlangte
  `Inhalt` am Zeilenanfang und übersah damit die fett gesetzte Form, die 25
  Referenzdateien verwenden - 23 Warnungen waren falsch.
- **`swaks` - Referenzen nur eine Ebene tief.** `antworten.md` und
  `bausteine.md` verweisen nicht mehr aufeinander bzw. auf `versandweg.md`;
  `bausteine.md` hat eine Inhaltsangabe.

### 1.67.1

- **`swaks` - Bindestrich statt Gedankenstrich** im stderr-Hinweis von
  `--swaks-env` und in der Fehlermeldung zu `--reveal-password`.

### 1.67.0

- **`imap list` - Server-Suche.** Neue Filter `--subject`, `--from`, `--to`
  (Teilstring, Umlaute als UTF-8-Literal) und `--date-from`/`--date-to`
  (`YYYY-MM-DD`, inklusive) laufen als IMAP-`SEARCH` über den ganzen Ordner;
  `-n` begrenzt danach nur die Treffer. Bisher half nur ein hohes `-n` mit
  lokalem Filtern, ältere Mails blieben so außer Reichweite. `--unseen` und
  `--since` gelten jetzt gemeinsam statt `--unseen` allein.
- **`imap list` - Kopfdaten in Blöcken.** Alle UIDs gingen in ein einziges
  `UID FETCH`; bei rund 35000 Mails beendete Cyrus die Verbindung mit
  `Fatal error: word too long`. Der Abruf läuft jetzt in Blöcken zu 1000 UIDs.

### 1.66.4

- **`swaks` - `--reveal-password` entfernt.** Nach 1.66.3 hatte das Flag keinen
  Zweck mehr, außer im beschriebenen Handaufruf, und den gibt es nicht mehr:
  `references/antworten.md` verliert den Abschnitt „Handaufruf: Prüfungen
  nachbauen", die Hinweise in der SKILL.md und in `references/versandweg.md`
  nennen nur noch `--send`. `--swaks-env` gibt das Passwort immer maskiert aus;
  wer `--reveal-password` noch übergibt, bekommt Exit 1 mit Verweis auf `--send`.

### 1.66.3

- **`swaks` - `--swaks-env` als reine Anzeige gekennzeichnet.** Die maskierte
  Ausgabe wurde von Hand per `eval` an `swaks` gegeben, der Platzhalter
  `<gesetzt>` ging als Passwort an den Relay (`535`). Der Kopf der SKILL.md und
  `--help` sagen jetzt, dass die Ausgabe nie per `eval` an `swaks` geht und nur
  `--send` versendet. Der Hinweis zum maskierten Passwort steht auf stderr statt
  als Kommentar in stdout, wo ein `ENV=$(...)` ihn verschluckte.
  `references/versandweg.md` beschreibt den Handaufruf nicht mehr als Weg.

### 1.66.2

- **Versions-Bump trifft nur noch die Versionszeile.** Das `sed` aus `CLAUDE.md`
  ersetzte jede Zeile, die mit `# version ` begann, und damit auch eine
  Kommentarzeile in `meta-ads`, deren Text mit dem Wort "version" weiterging.
  Das Muster verlangt jetzt die ganze Zeile als Versionsnummer; der Kommentar zur
  festen Graph-API-Version in `meta-ads` ist wiederhergestellt.

### 1.66.1

- **`meta-ads` - Token in der Ausgabe maskiert.** Meta liefert in Listen-Antworten
  Blätter-Links (`paging.next`/`previous`) mit `access_token=…` im Query-String;
  `dataset-stats` gab sie ungefiltert aus, der Systemnutzer-Token stand damit im
  Klartext in der Ausgabe. `emit()` entfernt jetzt `paging` und maskiert
  `access_token=` in allen Strings, `dataset-stats` blättert über `get_all()` und
  gibt nur noch die Liste der Einträge aus.

### 1.66.0

- **Neuer Skill `meta-ads`.** Graph- und Marketing-API von Meta mit einem
  Systemnutzer-Token pro Kundenportfolio: Token prüfen, Datasets auflisten und
  anlegen, empfangene Events, Test-Events über die Conversions API, Werbekonten und
  Insights. Schreibende Aufrufe nur mit `--yes`. Die SKILL.md hält die Schritte fest,
  die nur in der Oberfläche gehen, samt der Stellen, an denen Meta eine Zustimmung
  zu Nutzungsbedingungen verlangt. Ein zentraler Systemnutzer für mehrere Kunden
  wurde verworfen: für fremde Werbekonten verlangt Meta Advanced Access per
  App-Review samt Unternehmensverifizierung.

### 1.65.10

- **`wp-cli` - Begründung für `iocage exec -U` korrigiert.** Nicht ein Passwort-Prompt
  von `sudo` spricht gegen `sudo -u`, sondern dass `jexec` das `-u` abfängt und der
  Umweg über `sh -c` eine zusätzliche Quoting-Ebene bringt.
- **Git-`pre-commit` gibt nur noch Fehler aus.** Ein sauberer Lint bleibt still, die
  Warnungen aus dem Bestand erscheinen nicht mehr bei jedem Commit.

### 1.65.9

- **Hooks für die Anthropic-Skill-Regeln.** `install.sh` richtet einen Git-`pre-commit`
  ein, der `lint-skills.py` laufen lässt und bei Fehlern blockiert, und trägt in
  `~/.claude/settings.json` den `PreToolUse`-Hook `scripts/skills-review-guard.py` ein:
  Commits mit geänderten Skills gehen erst nach der Prüfung gegen eine Checkliste durch
  (`# SKILL_REVIEW_OK`). `lint-skills.py` prüft zusätzlich reservierte Wörter im `name`,
  XML-Tags in `name`/`description` (Fehler), verschachtelte Referenzen und fehlende
  Inhaltsangaben in langen Referenzen (Warnung).
- **`wp-cli` - echte Umlaute, `jexec` mit Jail-Namen.** Der Skill schreibt durchgehend
  ä/ö/ü/ß statt ae/oe/ue/ss. Die ezjail-Vorlagen nehmen den Jail-Namen statt der JID -
  `jexec` versteht beides, die JID wechselt aber bei jedem Jail-Neustart.

### 1.65.8

- **`wp-cli` - PHP-Snippets per stdin an `wp eval-file -`.** Neuer Standard fuer
  alles ueber einen Einzeiler hinaus: das Snippet liegt lokal und geht per stdin
  durch SSH, `jexec`/`iocage exec` und `sudo`. Kein Quoting ueber mehrere Shells,
  keine Datei auf dem Zielsystem; Argumente nach dem `-` stehen in `$args`.
  Vorlagen fuer ezjail und iocage in Abschnitt 1, allgemeines Muster in
  Abschnitt 3 und `references/befehle.md`.

### 1.65.7

- **`wp-pys` - Lizenz und Updates unter WP-CLI.** Neuer Fallstrick: bis 12.6.3
  registriert PixelYourSite Pro seinen Updater nur in `admin_init`, unter WP-CLI
  erscheint deshalb nie ein Update; ab 12.6.7.1 haengt er an `init`. Dazu der
  `--require`-Workaround fuer aeltere Fassungen und die Lizenzaktivierung einer
  DEV-Domain per `licenseActivate()` samt Seat-Warnung.
- **`wp-cli` - Troubleshooting-Zeile fuer Premium-Plugins mit `update: none`.**
  Updater nicht registriert (Plugin inaktiv, `manage_options`, `admin_init`) oder
  Domain nicht lizenziert - beides sieht gleich aus.

### 1.65.6

- **`wiki` lint - Meldung „Verwaiste Seite" präzisiert.** Sie lautet jetzt
  „kein anderer Artikel verlinkt hierher" und nennt, ob der Artikel nur aus
  `index.md` bzw. `log.md` verlinkt ist (`(nur aus index.md)`). Diese beiden
  zählen weiterhin nicht als eingehend - ein Artikel, den nur der Index kennt,
  ist im Wiki selbst nicht erreichbar. Bisher sah die Warnung bei einem im
  Index gelisteten Artikel wie ein Fehlalarm aus. Testfall in
  `test-lint-wiki.py`, Doku unter `references/subcommands.md` (lint).

### 1.65.5

- **`wp-pys` - Snippets in `references/snippets.md` ausgelagert.** Die
  SKILL.md war mit 452 Zeilen knapp an der Grenze von 500 und trug alle acht
  PHP-Snippets selbst. Sie behält Datenmodell, Zugang, Fallstricke und Workflow
  und führt die Operationen 3.1-3.7 als Tabelle mit Verweis; die Snippets sind
  unverändert, nur ihre Verweise auf Abschnitte nennen jetzt die SKILL.md.
  `allowed-tools` um `Read` ergänzt.

### 1.65.4

- **`wp-pys` - `enable-target` nur noch über `ga_ads`.** Das Snippet setzte
  zusätzlich `ga_enabled` und die übrigen `ga_*`-Felder, im Widerspruch zum
  Datenmodell aus 1.65.3: GA4 läuft über den Kanal `ga_ads`, `ga_*` bleibt
  jetzt unberührt. Im Backup-Snippet fehlte `global $wpdb;`.

### 1.65.3

- **`wp-pys` - Datenmodell und Klon-Rezept korrigiert.** GA4-Events laufen
  über den Kanal `ga_ads` (`ga_ads_enabled`, `ga_ads_custom_event_action`,
  `ga_ads_pixel_id`), `ga_enabled` steht dort auf `false`; `list-events` und
  `verify` lesen jetzt `ga_ads_*` und melden solche Events nicht mehr als
  inaktiv. css-Selektoren stehen in der TriggerEvent-Property `triggers`
  (`{rule, value}`), nicht in `selectors`; `set-trigger` setzt dort den
  Selektor. `_pys_event_triggers` ist doppelt, `_pys_event_data` einfach
  serialisiert, `pys_ga.tracking_id` ein Array. `clone-event` kopiert die Meta
  als Rohwert per `$wpdb->insert` mit Byte-Vergleich, weil
  `add_post_meta`/`update_post_meta` einen serialisierten String nochmals
  serialisieren.
- **`wp-nf` - `order` und Cache nach SQL-Writes.** `update_setting('order')`
  schreibt nur die Meta-Zeile, gerendert wird aus `nf3_fields.order`: die
  Spalte mitschreiben, der Preflight kennt `order`. Nach einem SQL-Write den
  Cache in einem eigenen Aufruf bauen (`nf-rebuild-cache.php`), sonst schreiben
  im selben Lauf geladene Feld-Modelle die alten Werte hinein.
- **`google-analytics` - Hinweis nach `create-property`.** Unternehmensgröße
  und Geschäftsziele setzt die Admin API nicht; sie werden in der
  GA4-Oberfläche nachgetragen.

### 1.65.2

- **`google-search-console` - `version` liest den Kopfkommentar.** Wie in
  1.65.1 bei `google-analytics`: Das Subcommand gab fest `1.20.1` aus und liest
  die Version jetzt aus dem `# version`-Kopf, den der Release-Workflow mitzieht.

### 1.65.1

- **`google-analytics` - `version` liest den Kopfkommentar.** Das Subcommand
  gab fest `1.39.2` aus; jetzt liest es die Version aus dem `# version`-Kopf,
  den der Release-Workflow mitzieht. Die SKILL.md führt unter „Workflow" die
  Reihenfolge für eine neue Site (Property, Stream, Datenaufbewahrung, Custom
  Dimensions, `setup`) und nennt die nötige GA4-Rolle nicht mehr dreifach.

### 1.65.0

- **`google-analytics` - Properties und Web-Datenstreams anlegen.** Vier neue
  Subcommands über die Admin API: `property-info` zeigt Zeitzone, Währung,
  Branche und Account einer Property, `list-streams` die Datenstreams mit
  Messungs-ID. `create-property` legt eine Property an, mit `--like` übernimmt
  es Zeitzone, Währung und Branche von einer bestehenden; vorab prüft es auf
  eine gleichnamige Property im Account und legt dann nichts an.
  `create-web-stream` legt den Web-Stream an und gibt die Messungs-ID aus. Die
  SKILL.md nennt die nötige Bearbeiter-Rolle auf Account-Ebene für
  `create-property`.

### 1.64.3

- **`pushover` - fehlender Token bricht mit Meldung ab statt mit `KeyError`.**
  Fand das Script keinen `PUSHOVER_TOKEN`, endete `send` mit
  `KeyError: 'PUSHOVER_TOKEN'`: ein vorheriger Aufruf ohne Token-Pflicht hatte
  die Config schon gecacht, die Prüfung lief danach nicht mehr. Jetzt prüft
  das Script auch bei gecachter Config und nennt in der Meldung die gelesene
  Datei und die Suchreihenfolge (`./.env`, `~/.env`, `PUSHOVER_ENV`). Die
  SKILL.md beschreibt den Aufruf aus fremden Verzeichnissen und dass bei
  `alert`, `recovery` und `digest` der fertige Text samt Rahmen und
  HTML-Escapes gegen die 1024 Zeichen zählt.

### 1.64.2

- **`md2pdf` - `--css` mit relativem Pfad.** Das Script löst den Pfad jetzt
  absolut auf, bevor pandoc ins Verzeichnis der Eingabedatei wechselt. Bisher
  bestand ein relativer Pfad die Existenzprüfung, pandoc fand die Datei danach
  aber nicht und renderte ohne Fehlermeldung ohne Stylesheet (Times, keine
  Tabellenrahmen).

### 1.64.1

- **`md2pdf` - Tabellen brechen über Seiten um.** Das eingebaute CSS hält statt
  der ganzen Tabelle nur noch einzelne Zeilen zusammen
  (`tr { page-break-inside: avoid; }`), die Kopfzeile wiederholt sich auf den
  Folgeseiten. Bisher sprang eine Tabelle, die nicht mehr auf die laufende Seite
  passte, komplett auf die nächste und ließ die vorige fast leer.

### 1.64.0

- **`kimai` - neues Subcommand `add-shortcut`.** Schritt 7 („Shortcut
  ergänzen“) ruft jetzt `kimai add-shortcut <key> <project> <activity> "<Label>"`
  auf statt eines Einzeilers in der SKILL.md. Das Script sucht die projektlokale
  `.claude/kimai-shortcuts.json` wie der Lookup aufwärts (sonst `--file`), schreibt
  eine Zeile pro Key mit der `}` allein in der letzten Zeile und legt ein
  `~`-Backup an. Ein identischer Eintrag ist ein No-op, ein abweichender unter
  demselben Key bricht mit Exit 1 ab.

### 1.63.40

- **`kimai` - Shortcut-Ergänzung ohne `sed '$i…'`.** Schritt 7 fügt neue
  Shortcuts per Python-Einzeiler statt per `sed` ein. BSD-sed (macOS) hatte
  damit mehrere Einträge samt schließender `}` zu einer Sammelzeile verklebt,
  die der grep-Lookup dann komplett lieferte. Der Einzeiler hängt eine eigene
  Zeile an, setzt die `}` allein in die letzte Zeile und legt ein `~`-Backup an.

### 1.63.39

- **`kimai` - Anthropic-Regeln.** Die `description` steht in der dritten Person
  („Verwaltet …“, „Wird verwendet, wenn …“) statt Claude direkt anzusprechen.
  `references/timesheets.md` verweist nicht mehr auf `references/stammdaten.md`;
  die Stundensätze erreicht man über die Tabelle in der SKILL.md.

### 1.63.38

- **`kimai` - gemeinsame Shortcut-Datei als Fallback.** Neben der
  projektlokalen `.claude/kimai-shortcuts.json` liest `kimai` jetzt
  `~/.claude/kimai-shortcuts.json` für Kurznamen, die projektlokal fehlen; bei
  gleichem Key gilt der projektlokale. Damit lässt sich ein `kimai:`-Tag am Task
  auch in Repos ohne eigene Shortcut-Datei auflösen.

### 1.63.37

- **`kanboard`, `kimai` - `kimai:`-Tag nur setzen, wenn er fehlt.** Der
  Write-back nach einer Kimai-Buchung unter aktivem CR legt den Shortcut nur
  noch an, wenn der Task noch keinen `kimai:`-Tag trägt. Weicht ein vorhandener
  Tag ab, wird das gemeldet, nicht überschrieben: Ein Task, der über mehrere
  Kimai-Projekte gebucht wird, wechselt den Tag nicht mehr mit jeder Buchung.

### 1.63.36

- **`mainwp` - Plugin über alle Sites finden.** Neuer Workflow mit
  `get-site-plugins-v1` je Site, parallel wie bei den Versionen. Hinweise:
  `update_version` stammt aus dem letzten Sync, und Sites mit
  `mainwp_child_outdated` sind nicht abfragbar. Das `specific_items`-Beispiel
  bei `run-updates-v1` nutzt jetzt den Plugin-Dateipfad
  (`akismet/akismet.php`), so wie `get-site-plugins-v1` den Slug liefert.

### 1.63.35

- **`kanboard` - `.tmp/`-Hinweis als eigener Punkt.** Die Anweisung, `.tmp/` mit
  `mkdir -m 700` anzulegen, steht nicht mehr am Ende des Hinweises zum
  Skill-Verzeichnis, sondern als eigener Bullet.

### 1.63.34

- **Projekt-`.tmp/` mit Modus 700.** `kanboard`, `imap` und `swos` legen `.tmp/`
  mit `0o700` an. kanboard, kimai, mail-as-me, swaks, wp-rest und envato weisen
  an, ein fehlendes `.tmp/` mit `mkdir -m 700 .tmp` anzulegen: Ist das
  Projektverzeichnis zugleich ein Docroot, liefert der Webserver sonst aus, was
  ein Skill dort ablegt (Task-Exporte, Mail-Entwürfe, DB-Dumps). Ein schon
  vorhandenes `.tmp/` ändern die Scripts nicht.

### 1.63.33

- **README und `scripts/lint-skills.py` - echte Umlaute.** Fließtext des README
  und Kommentare, Docstrings und Ausgaben von `lint-skills.py` („Skills
  geprüft“). Code, Pfade, Links und Eigennamen bleiben unverändert.

### 1.63.32

- **`wiki` - echte Umlaute in den Scripts.** `lint-wiki.py`, `audit-wiki.py`,
  `wiki_remotes.py` und `test-lint-wiki.py`: Kommentare, Docstrings und
  Ausgaben (z.B. „überfällig“, „übersprungen“, „Alle 19 Fälle erfüllt“).
  Unverändert bleiben Regex-Muster, die Wiki-Inhalt erkennen (sie treffen
  weiterhin beide Schreibweisen), die Stoppwortliste, Bezeichner und Slugs. Die
  Befunde von Lint und Audit sind gleich geblieben.

### 1.63.31

- **`wiki` - Abgleich mit Anthropics Skill-Richtlinien.** In „Ziel-Wiki
  bestimmen" steht statt der Merge-Reihenfolge der Remote-Configs ein Verweis auf
  `references/remote-wikis.md`, wo sie vollständig beschrieben ist. Gestrichen
  sind die Begründungen, warum ein fest verdrahteter Default-Name falsch wäre und
  warum der Wiki-Root projekt-relativ ist - die Regel trägt ohne sie.
- **`wiki` - echte Umlaute** in SKILL.md und `references/`, auch in den
  Artikel-Vorlagen. Code, Befehle und zitierte Script-Ausgaben bleiben
  unverändert, ebenso die Scripts selbst. Der Anker auf „Kürzen heißt Wörter
  streichen" ist nachgezogen.

### 1.63.30

- **`wiki lint --check-shrink` - auch für SVN-Wikis.** Ohne git-Repo über dem
  Wiki wurde die Prüfung übersprungen, bei einem Wiki in SVN (CRIS-Wiki) also
  gerade nach einem `refactor`. Liegt das Wiki in einer SVN-Arbeitskopie, holt
  `lint-wiki.py` die Vergleichsfassung jetzt per `svn cat -r BASE`; Meldungen und
  die Regel für umgehängte Links bleiben gleich. git hat Vorrang.

### 1.63.29

- **`imap quote --json` - Reply-All ohne Phantom-Adresse.** Ein Anzeigename in
  Anführungszeichen, der im To/Cc-Header umbrochen ist (`"Ing.\r\n Max
  Muster"`), ergab in `reply.all` einen eigenen Eintrag `ing.`. Die Header-Werte
  gehen jetzt ungefaltet an `getaddresses()`.
- **`imap quote`/`contacts` - zerrissene Message-IDs.** Steht in References eine
  ID mit Leerzeichen (vom Client mitten in der ID gefaltet und so weitergereicht),
  wurde sie in zwei Tokens zerlegt und landete kaputt in `reply.references`. Neue
  Funktion `split_message_ids()` zerlegt entlang der spitzen Klammern und entfernt
  Whitespace innerhalb einer ID; Kommas zwischen den IDs fallen wie bisher weg.

### 1.63.28

- **`imap` - Abgleich mit Anthropics Skill-Richtlinien.** Die SKILL.md ist von
  328 auf 250 Zeilen geschrumpft: die muttrc-Konfiguration steht in
  `references/konfiguration.md`, `read --headers`/`--raw` in
  `references/header.md`, der Gegencheck von Alert-Mails in
  `references/alerts.md`; in der SKILL.md bleiben je ein kurzer Hinweis und der
  Verweis. Die Fallstricke zu `CAPABILITY` nach dem Login und `UID EXPUNGE` sind
  raus - sie beschreiben, was das Script intern ohnehin richtig macht, und stehen
  dort als Kommentar.
- **`imap` - echte Umlaute** in SKILL.md, `references/` und den Kommentaren und
  Ausgaben des Scripts. JSON-Schlüssel, Dateinamen und die Namensheuristik für
  Sonderordner (`entwuerfe`, `geloeschte objekte`) bleiben unverändert.

### 1.63.27

- **`mail-as-me` - echte Umlaute.** SKILL.md, `references/`, das
  Profil-Template und die Kommentare in `extract.py` schreiben ä, ö, ü und ß
  statt ae, oe, ue und ss. Code, Schlüssel und Beispieladressen bleiben
  unverändert.

### 1.63.26

- **`mail-as-me` - Abgleich mit Anthropics Skill-Richtlinien.** Die SKILL.md ist
  von 406 auf 181 Zeilen geschrumpft: Versand und Entwurfsablage stehen in
  `references/versand.md`, `setup` und `learn` in `references/profil.md`, die
  Subcommands in einer Übersichtstabelle. Regeln, die bis zu neunmal vorkamen
  (nicht spiegeln, `imap quote`, humanizer-de), stehen je einmal; statt fetter
  Pflichtwörter steht der Grund dabei. Der profilspezifische Hinweis auf
  `michael`/de-AT ist aus der Engine raus, das regelt `config.json`.
- **`imap` - `quote --json` liefert Betreff und Empfänger der Antwort.** Das
  `reply`-Objekt hat jetzt `subject` (mit `Re:`-Logik), `to` (Absender) und
  `all` (Reply-All aus From, To und Cc); `--me <adresse>` nimmt die eigenen
  Adressen heraus. `mail-as-me/references/antworten.md` liest die Felder, statt
  sie per kopiertem Python-Snippet zu berechnen - dort saß der `Fwd:`-Fehler aus
  1.63.25.

### 1.63.25

- **`mail-as-me` - Antwort auf eine Weiterleitung bekommt `Re:`.** Der
  Betreff-Snippet in `references/antworten.md` wertete `Fwd:` und `WG:` als
  vorhandenes Antwort-Präfix und setzte dann kein `Re:` davor. Jetzt zählen nur
  `Re:` und `AW:`; die Antwort auf eine Weiterleitung heißt `Re: Fwd: ...`.

### 1.63.24

- **`kimai` - Abgleich mit Anthropics Skill-Richtlinien.** Das Script bricht bei
  einem nicht erreichbaren oder hängenden Kimai-Host mit klarer Meldung ab statt
  mit Traceback bzw. ohne Ende (`NET_TIMEOUT` 30 s); `MAX_PER_DAY` ist
  begründet. SKILL.md und `references/` sind zeitlos formuliert, die Migration
  des alten Shortcut-Formats steht beim Dateiformat statt als Workflow-Schritt,
  das doppelte `log`-Beispiel ist entfallen. Der ganze Skill schreibt echte
  Umlaute; der JSON-Schlüssel `eintraege` bleibt unverändert.

### 1.63.23

- **`kimai` - `import-hours` rundet je Projekt, kaufmännisch.** Bisher wurde
  jeder Eintrag einzeln umgerechnet und aufgerundet, bei `beide` jede Hälfte
  für sich - viele kleine Einträge blähten die Kimai-Stunden dadurch auf. Jetzt
  werden die tatsächlichen Stunden je Projekt summiert (50:50-Hälften
  ungerundet) und erst die Summe umgerechnet und kaufmännisch gerundet
  (`floor(x + 0.5)`, nicht Pythons Banker's Rounding). Die Vorschauzeile heißt
  „Differenz durch Rundung“, `references/import-hours.md` ist angepasst.

### 1.63.22

- **`mail-as-me` - Partikel-Befund im Audit.** humanizer-de meldet in Modus
  Sachlich `particles_outside_locker` auch für „eh“, „eben“ oder „einfach“, die
  `referenz.md` als Stilmarker führt. Schritt 6 verwirft solche Befunde jetzt
  ausdrücklich und weist sie in der Ausführungszeile als `profilkonform
  verworfen` aus; gehäuft oder außerhalb der Marker bleiben sie ein Befund.

### 1.63.21

- **`imap` - Abgleich mit Anthropics Skill-Regeln.** Zeitlose Formulierung statt
  „wurde bisher nur weggefiltert“ in SKILL.md und `anhaenge.md`; einheitlich
  „Script“ und „Nutzer“. Die Konstanten im Script sind begründet, die beiden
  Timeouts laufen über `NET_TIMEOUT`. Der Kommentar zu `imaplib._MAXLINE` nannte
  einen veralteten Default von 10 KB und ist korrigiert.

### 1.63.20

- **`wp-cli` - Abgleich mit Anthropics Skill-Regeln.** `befehle.md` und
  `multisite.md` nennen ihre Abschnitte oben. Einheitliche Begriffe: Nutzer für den
  Menschen, wwwuser für das System-Konto, WP-Benutzer für den WordPress-Account;
  „Ausgabe-Flags“ statt „Performance-Flags“. `befehle.md` verwendet Backticks statt
  `$(…)`, das über `sudo ssh` an der tcsh bricht.

### 1.63.19

- **`imap` - `find` überspringt `\Deleted`-Treffer.** Eine nach dem Verschieben
  ohne EXPUNGE zurückgebliebene Kopie beendete die Suche als erster Treffer; ein
  `quote` auf ihre UID scheiterte, sobald sie expunged war. Solche Treffer zählen
  jetzt nicht mehr als erster Treffer, stehen hinter den übrigen und sind markiert
  (`[\Deleted]`, im JSON `deleted: true`). Gibt es nur solche, kommt ein Hinweis
  auf stderr. `quote -m` und `contacts -m` greifen damit auf die gültige Mail.

### 1.63.18

- **`wp-cli` - Sicherung einer Multisite-Subsite.** `references/multisite.md` hat
  jetzt ein vollständiges Rezept: Tabellenliste per `--all-tables-with-prefix`,
  Export nach stdout und gzip auf dem Host (kein beschreibbares Verzeichnis im
  Jail nötig), Prüfung mit `gzip -t`, sha256 und dem Vergleich der Zahl der
  `CREATE TABLE` mit der Tabellenzahl. Dazu die Regel zum Aufräumen: Sicherung
  lokal holen und die sha256 vergleichen, remote nur die eigenen Dateien löschen,
  fremde Reste melden.

### 1.63.17

- **`privatebin` - `read` ohne Config.** Die Config wurde vor jedem Subcommand
  geladen, ohne `privatebin.json` brach damit auch `read` ab, obwohl dort die URL
  den Server und das Fragment den Schluessel liefert. Jetzt liest `read` ohne
  Config; ist sie da, kommen Zugangsdaten und History dazu. `create`, `delete`,
  `history` und ein ausdrueckliches `--config` verlangen sie weiterhin.
- **`privatebin` - Hinweis bei fehlendem `cryptography` auf macOS.** Das venv steht
  jetzt zuerst; `pip install --user` scheitert bei Homebrew-Python an PEP 668 und
  kommt nur noch als Alternative.

### 1.63.16

- **`kanboard` - Inhaltszeile in `tasks.md` und `task-inhalte.md`.** Beide
  Referenzdateien liegen über 100 Zeilen und nennen ihre Abschnitte jetzt oben,
  wie `projekte.md`.

### 1.63.15

- **`kanboard` - `set-handoff` lehnt leere Eingabe ab.** Eine leere oder nur aus
  Leerzeichen bestehende Eingabe (`--file` mit leerer Datei, `--value ""`)
  ueberschrieb den Handoff bisher still mit nichts. Jetzt bricht der Aufruf mit
  Exit-Code 1 ab; geloescht wird nur per `remove-handoff`.

### 1.63.14

- **`wp-cli` - Glob-Argumente quoten.** Der Abschnitt Quoting verlangt fuer
  Glob-Argumente wie `--search='relevanssi_*'` einfache Anfuehrungszeichen, sonst
  expandiert die Shell auf dem Jail-Host das Muster, bevor wp-cli es sieht.

### 1.63.13

- **`wiki` - `pflege.md` ohne zeitgebundene Fallgeschichten.** Zeilen- und
  Verweiszahlen einzelner Umbauten und Fehlalarmquoten sind gestrichen, die
  Regeln stehen mit ihrem Grund, nicht mit ihrer Entstehung. Dabei einen beim
  letzten Release zerbrochenen Satz im Abschnitt „Eingehende Verweise
  umhängen" repariert.

### 1.63.12

- **`wiki` - refactor und audit nachgeschärft.** `refactor` prüft Duplikate auch
  gegen Rohquelle und Code, verifiziert eine Aussage vor dem Streichen, klärt
  unbekannte Kürzel statt sie zu ersetzen und greppt gestrichene oder geänderte
  Kernbegriffe wiki-weit; beim Zerlegen werden auch Verweise geprüft, die schon
  vor dem Umbau falsch waren. `audit-wiki.py` zählt bei HISTORIE keine Belege
  (Datum nach „verifiziert" u.ä.), keine Ticket- und Revisionsnummern und nichts
  aus Codeblöcken und Tabellen; MEHRTHEMIG entfällt bei `type: reference`; neuer
  Befund PERSONENDATEN (persönliche Mailadressen, Benutzernamen-Literale);
  Verschiebeziele mit nur einem gemeinsamen Wort brauchen zusätzlich gemeinsame
  seltene Wörter und nennen die Treffer. `lint-wiki.py` prüft Abschnittsverweise
  (`[[x]], Abschnitt Y`) gegen die Überschriften des Ziels, und der
  Schrumpf-Guard meldet umgehängte Links nicht mehr als Verlust. Neue Testfälle
  in `test-lint-wiki.py`.

### 1.63.11

- **`wp-cli` - allgemeines wp-cli-Wissen in die Referenz.** Die `wp db`-Befehle,
  die `wp eval`-Beispiele und die Ausgabe-Flags stehen jetzt in
  `references/befehle.md`; in der SKILL.md bleibt, was die Jail-Umgebung betrifft
  (Backup vor Import, `eval-file` statt drei Quoting-Ebenen, `wp shell` nur per
  Konsole). Der Workflow verweist nicht mehr auf die nicht vorhandene
  `server/overview.md`. Die SKILL.md fällt von 246 auf 181 Zeilen.

### 1.63.10

- **`wp-cli` - Aufbau nach Anthropics Skill-Leitfaden.** Die iocage-Vorlage und
  ihr Beispiel lauten jetzt `iocage exec -U <wwwuser> <jail> -- wp …`; die
  bisherige Form mit `sudo -u` hinter dem Jail-Namen verlor das `-u <wwwuser>`
  an `iocage exec`. Befehlsreferenz und Bulk-Operationen stehen in
  `references/befehle.md`, Multisite in `references/multisite.md`,
  Troubleshooting in `references/troubleshooting.md`; die SKILL.md fällt von 457
  auf 246 Zeilen. Ein neuer Abschnitt „Referenzen" nennt die Dateien und
  verlangt bei einer Multisite, `multisite.md` vor dem ersten Befehl zu lesen.

### 1.63.9

- **`wp-cli` - `iocage exec` entfernt eigene Optionen hinter dem Jail-Namen.**
  `--force`/`-f`, `-p`, `--help` und `-U`/`-u` samt Wert kommen nicht beim
  Befehl im Jail an; `-U` führt ihn sogar als anderer User aus. Der Abschnitt
  iocage empfiehlt jetzt `--` nach dem Jail-Namen, `sh -c` nur noch für Pipes
  und Redirects, und `-U <wwwuser>` statt `sudo -u`.

### 1.63.8

- **`mail-as-me`, `swaks` - Aufbau nach Anthropics Skill-Leitfaden.** Der
  Abschnitt zu Antworten (Zitat, Threading, Betreff, Empfänger) aus `mail-as-me`
  steht jetzt in `mail-as-me/references/antworten.md`; die SKILL.md fällt von 491
  auf 401 Zeilen. In `swaks` beschreibt „Ergebnis prüfen" nur noch, was `--send`
  prüft; der Aufruf von Hand samt nachgebauten Prüfungen steht in
  `references/antworten.md`. CR-Nummern und Versionsangaben sind aus dem Fließtext
  beider Skills entfernt, `swaks` ruft `build_mail.py` über `$SKILL_DIR` auf, und
  der Pfad zu `swaks-contacts.tsv` lautet in beiden Skills gleich. Der Verweis auf
  die Ablage-Reihenfolge nennt den richtigen mail-as-me-Abschnitt, und `imap`
  steht unter „Integration" nur noch einmal.

### 1.63.7

- **`mail-as-me`, `swaks` - `send.bcc` als Fallback ohne IMAP-Konto.** Hat das
  Profil kein `send.account`, geht die Kopie der versendeten Mail wieder als Bcc
  an die Adresse aus `send.bcc`, an Bau und `--send`, ohne Rückfrage. Seit 1.63.0
  fiel auf Rechnern ohne eingerichtete IMAP-Konten jede Kopie weg, und der Skill
  fragte nach einem Konto, das es nicht gibt. Neben `send.account` bleibt
  `send.bcc` ungenutzt.

### 1.63.6

- **Mehrere Skills - Aufbau nach Anthropics Skill-Leitfaden.** Elf Referenzdateien
  über 100 Zeilen haben oben eine Inhaltszeile: `einfache-sprache` (drei),
  `humanizer-de/decision-tables.md`, `imap/quote.md`, `kanboard/projekte.md`,
  `kimai/stammdaten.md`, `swaks/versandweg.md`, `tcsh` (zwei) und
  `wp-nf/preflight.md`. `humanizer-de/patterns.md` behält seine Kurzreferenz-Tabelle
  als Einstieg. In den `description`-Feldern von `forgejo`, `jira` und `pushover`
  stehen Platzhalter ohne spitze Klammern (`git.DOMAIN`, `KEY-123`, `ALIAS`), weil
  der Leitfaden dort keine Tags zulässt.

### 1.63.5

- **`wiki` - Aufbau nach Anthropics Skill-Leitfaden.** `compilation-guide.md` und
  `frontmatter-schemas.md` stehen jetzt direkt in der Referenztabelle der
  `SKILL.md`, statt nur über `subcommands.md` erreichbar zu sein. Die
  `@datei.md`-Verweise dort sind normale Links, weil die Import-Syntax der
  `CLAUDE.md` in Skill-Dateien nichts lädt. Alle fünf Referenzdateien haben oben
  eine Inhaltszeile, damit auch ein Teil-Lesen den Umfang erkennt.

### 1.63.4

- **`wiki` - Position neuer `log.md`-Einträge.** Die Schreibregeln verweisen auf
  den Kopf von `log.md`, der die Sortierung festlegt. Bisher hieß es in `ingest`
  und `compile` nur „Eintrag in `log.md` schreiben", und neue Einträge landeten
  in einem absteigend sortierten Log am Dateiende.

### 1.63.3

- **`imap` - neuer Befehl `empty-trash`.** Leert den Papierkorb eines Kontos
  endgültig (`\Deleted` + `UID EXPUNGE`). Ohne `--force` nur Probelauf mit Anzahl
  und Exit 1, `-a` ist Pflicht. Gelöscht werden nur die beim Aufruf gezählten UIDs.

### 1.63.2

- **`swaks` - `--file-sent` nur beim Versand im Namen des Nutzers.** Eine Mail vom
  Default-Absender an den Nutzer selbst wird nicht abgelegt, und nach einem Konto
  wird dafür nicht gefragt.

### 1.63.1

- **`mail-as-me` - Profile aus der Zeit vor 1.63.0.** Fehlt `send.account` oder
  `draft.account`, zeigt der Skill die Konten aus `imap accounts` zur Auswahl und
  schreibt die Antwort ins Profil. Ein noch vorhandenes `send.bcc` wird nicht mehr
  verwendet; der Skill weist einmal darauf hin und bietet an, es zu entfernen.
- **Hinweis aus 1.63.0:** `/mail-as-me draft` legt die Mail jetzt als Entwurf ab
  statt sie zu senden; Schreiben und Senden heißt `/mail-as-me write`.

### 1.63.0

- **`swaks` - Versand und Ablage in einem Aufruf.** `--send … --file-sent <konto>`
  legt die versendete `.eml` nach erfolgreichem Versand in "Gesendet" und liest sie
  per Message-ID zurück. Exit `0` heißt versendet und abgelegt, `1` nicht versendet,
  `3` versendet, aber nicht abgelegt (mit `retry`-Befehl im JSON). Der separate
  `imap append`-Schritt nach dem Versand entfällt.
- **`swaks` - Entwurf statt Versand.** `--for-draft` beim Bau schreibt `--bcc` in den
  Header, `--draft <eml> --account <konto>` legt die Mail mit `\Draft` und ungelesen
  in die Entwürfe. `--send` verweigert eine `.eml` mit Bcc-Header.
- **`mail-as-me` - Verhaltensänderung: `draft` heißt jetzt `write`, neues `draft`
  legt als Entwurf ab.** Wer bisher `/mail-as-me draft` zum Schreiben und Senden
  verwendet hat, bekommt jetzt einen Entwurf im Postfach statt eines Versands.
  Das Profil führt `send.account` und `draft.account` statt `send.bcc`: die
  Bcc-Kopie an sich selbst entfällt, sie landete zusätzlich zur Ablage in "Gesendet".
- **`imap` - `append` liest zurück.** Nach dem `APPEND` wird die Mail per Message-ID
  gesucht; erst der Fund zählt als Erfolg, die UIDs stehen im Feld `uids`.

### 1.62.10

- **`wiki` - neutrale Beispiele für die Frontmatter-Verweise.** Das Beispiel zu
  `references` in `references/subcommands.md` und der zugehörige Testfall in
  `test-lint-wiki.py` verwenden jetzt generische Pfade (`tests`,
  `config/settings.json`) statt der Struktur eines konkreten Projekts.
- **Versionsköpfe der Scripts nachgezogen.** Die elf `.py`-Scripts mit
  `# version` stehen wieder gemeinsam auf der aktuellen Version; seit 1.62.0
  waren sie nicht mehr mitgezogen worden.

### 1.62.9

- **`image-optimize` - `resize --dry-run` brach mit `NameError` ab.** Im
  Dry-Run-Zweig stand eine aus `convert` kopierte Zeile, die auf eine dort nicht
  definierte Variable `written` schrieb (seit 1.43.0). Zeile entfernt.

### 1.62.8

- **`image-optimize` - neues Subcommand `crop`.** Schneidet auf eine exakte
  Größe (`--size 1920x960`: erst auf Deckung skalieren, dann mittig zuschneiden)
  oder ein Seitenverhältnis (`--ratio 2:1`: nur mittig zuschneiden). Braucht wie
  `resize` GraphicsMagick oder ImageMagick 7; `--output`, `--dry-run` und
  Exit-Code wie bei `resize`, Hochskalieren wird in der Ausgabe genannt.

### 1.62.7

- **`wp-cli` - DB-Export einer Multisite-Subsite.** Hinweis im Multisite-Abschnitt:
  die Tabellenliste mit `--all-tables-with-prefix` bilden, nicht mit
  `--scope=blog`. Letzteres liefert nur die 15 WP-Kerntabellen und laesst die
  Plugin-Tabellen der Subsite weg (bei einer Subsite 15 statt 104 Tabellen).

### 1.62.6

- **`bridge` - Protokolltreue beim Senden.** `send` hat für `--reply` keinen
  Default mehr und bricht ab, wenn der Wert fehlt. Bisher ging jede vergessene
  Angabe als `reply=ack` hinaus und löste eine Runde aus ack und wait aus. Neu
  ist `--re <msg-id>` für Nachträge: Kopf mit `re=<id>` und `reply=none`. In der
  SKILL.md: `done` enthält nur das Ergebnis, Rückfragen gehen als eigene
  Nachricht; eine unbekannte msg-id (Kontextwechsel hinter derselben Adresse)
  wird mit `wait` und „msg-id unbekannt" beantwortet; `--relayed` steht als
  eigener Absatz unter „Senden".

### 1.62.5

- **`wiki` - lint prüft Frontmatter-Verweise, status listet offene Artikel.**
  Optionaler Eintrag `references` in der `wiki-schema.json`: je Feld (z.B.
  `tests`, `config`) ein Regex mit `{name}` und eine Prüfquelle (Datei oder
  Verzeichnis, relativ zum Projekt-Root). Ein Eintrag, der dort nicht mehr
  vorkommt, ist ein Lint-Fehler - etwa nach dem Umbenennen eines Tests. Wikis
  ohne den Eintrag verhalten sich wie bisher. `status` zeigt zusätzlich die
  Artikel mit `status: offen`, ältester zuerst.

### 1.62.4

- **`kanboard` - Progressive Disclosure und description in dritter Person.**
  Schema von `instance.json` und die `.env`-Reihenfolge stehen jetzt in
  `references/setup.md`; die Kimai-/Jira-Write-back-Regeln sind in der SKILL.md
  auf Regel und Aufruf gekuerzt, die Details liegen in `references/task-inhalte.md`.
  Die `description` beschreibt in der dritten Person und nennt Commit und
  Zeiterfassung unter einer CR-Nummer als Ausloeser. Geprueft mit 20
  Trigger-Anfragen (19/20) und 5 Trockenlaeufen der Kurzform `neu` (5/5).

### 1.62.3

- **`kanboard` und `bridge` - an die Anthropic-Empfehlungen angeglichen.**
  kanboard: die `description` nennt CR-Nummern als Ausloeser (dann gelten
  Commit- und Kimai-Praefix) und die Regel "Task nur fuer Handlungen"; die
  haeufigsten Aufrufe stehen unter "Subcommands", der CR-Kontext nur noch an
  einer Stelle; Workflow-Schritt 0 gilt auch fuer die Kurzform `new` (keine
  Handlung erkennbar: nachfragen statt anlegen); durchgehend Umlaute, keine
  zeitgebundenen Angaben mehr. bridge: Begruendungsabschnitte gekuerzt,
  Datums- und Anlassangaben entfernt.

### 1.62.2

- **`kanboard` - Kurzform `new`/`neu` und Task nur fuer Handlungen.**
  `/kanboard new [[<user>@]<projekt>] <text>` legt einen Task direkt an; das
  erste Wort zaehlt nur als Projekt, wenn es einem bestehenden Projektnamen
  entspricht, ohne Projekt gilt das des aktiven CR-Kontexts. Das Praefix
  `<user>@` (Username oder Vorname) setzt den Owner. Neuer Workflow-Schritt 0:
  ein Task steht fuer eine Handlung, Befunde ohne Folgehandlung gehoeren ins
  Wiki oder die Projekt-Doku - Ausloeser waren zwei als Ablage angelegte und
  wieder geloeschte Tasks.

### 1.62.1

- **`bridge` - Protokollregeln nachgeschaerft.** Neuer Zustand
  `[bridge wait=<id>] <was fehlt>` fuer blockierte oder abgelehnte Aufgaben,
  damit `done` wirklich "erledigt" heisst - Ausloeser war ein `done`, das einen
  nicht erfolgten Versand meldete. Der Kopf kennt `reply=none` (reine Info),
  `reply=ack;done=objection` ("Antwort nur bei Einwand"), optional
  `topic=<CR/Stichwort>` und `decision=relayed` fuer weitergereichte
  Entscheidungen; `send` setzt sie ueber `--reply`, `--topic` und `--relayed`
  und passt den Fusstext an. `ack` nimmt mehrere ids (eine Zeile je id) und
  `--wait`. Die SKILL.md regelt dazu: Gegenfragen und Nachtraege laufen
  ebenfalls ueber `bridge send`, auf eine Nachricht ohne Kopf wird mit
  `bridge send` geantwortet, ein vom Auto-Mode blockiertes `ack` ersetzt das
  folgende `done`, keine weitergereichte Freigabe fuer Versand nach aussen oder
  Irreversibles, und Befunde tragen "geprueft" oder "abgeleitet".
  `disable-model-invocation` bleibt gesetzt: `/bridge` wird auf beiden Seiten
  bewusst aufgerufen.

### 1.62.0

- **Neuer Skill `forgejo`.** Uebernimmt vorhandene Bare-Repos in eine
  Forgejo-Instanz (`preflight`, `adopt`) und richtet den HTTPS-Zugang dorthin
  ein (`access-check`, `access-setup`), dazu `api` fuer einzelne Aufrufe.
  Ausloeser: fuenf Uebernahmen an einem Tag auf vier Installationen, bei denen
  jedes Fehlerbild auf die falsche Faehrte fuehrte - ein 401 mit korrekt
  angelegtem Token (fehlender Work-Path beim Generator), ein
  `could not read Username` ohne Auth-Problem (Credential-Datei ohne URL-Rahmen)
  und ein `git push`, das ohne TTY stumm auf eine Eingabe wartet. Der Skill
  macht den Ablauf ausfuehrbar statt ihn zu beschreiben: die Vorpruefung legt
  Bare-Repo, Arbeitskopie und Zielplatz nebeneinander und nennt ein
  zurueckliegendes Bare-Repo **vor** dem `mv`, der HEAD wird vor dem Adopt
  gerichtet statt danach abgeglichen, und `ls-remote` gegen ein noch nicht
  uebernommenes Repo belegt Authentifizierung und freien Zielplatz in einem
  Aufruf.

  Zwei Entscheidungen tragen den Umgang mit dem Geheimnis: jeder API-Aufruf
  stellt einen **Einweg-Token** aus, benutzt ihn und loescht ihn wieder, alles
  in einem Script auf dem Zielhost - der Wert erreicht die lokale
  Kommandozeile nie. Und **Zeiger und Wert sind getrennt**: den
  Credential-Helper setzt der Skill, die Datei mit dem Token schreibt der User
  in einem eigenen Terminal; geprueft werden danach nur Form, Rechte und
  Existenz, mit Zaehlern statt Inhalt.

  Bewusst **nicht** im Skill: `git remote set-url` (wird in manchen Sessions
  verweigert und gehoert dann zurueck an den User, nicht an eine andere
  Session), Suchen-und-Ersetzen fuer das alte Remote in der Projektdoku (ein
  `grep` liefert regelmaessig Treffer zu Mailversand und Deployment) und die
  Ablage der Credential-Datei als Konstante - vier Installationen hatten vier
  Varianten, das ist ein Parameter. `forgejo dump` fehlt, solange Ablageort und
  Aufbewahrung nicht entschieden sind.

### 1.61.2

- **`mail-as-me`: Empfaenger aufloesen statt raten.** `draft` bekommt einen neuen
  Schritt 1 vor dem Entwurf: die Adresse kommt aus `~/.claude/swaks-contacts.tsv`
  bzw. `imap contacts`/`quote --json`, bei keinem Treffer wird nachgefragt. Die
  Ausfuehrungszeile fuehrt dafuer ein siebtes Feld `Empfaenger: aus <Quelle>` mit
  `geraten` als zulaessiger Auspraegung - genau, damit der Fall vor dem Versand
  sichtbar wird. Der Versand-Abschnitt verweist auf swaks Schritt 11 (Kontakt
  ergaenzen). Hintergrund: der Skill hat den swaks-Versand weitgehend dupliziert,
  aber ausgerechnet diese beiden Schritte ausgelassen - wer ueber `mail-as-me`
  arbeitet, sieht die swaks-Schrittliste nie. Bei einer Mail an Binarium (CR4667)
  ist deshalb eine Adresse geraten worden; aufgefallen ist es nur durch eine
  Rueckfrage. Fuer die Antwort war die Aufloesung schon da, nur fuer die neue Mail
  nicht.

### 1.61.1

- **`kanboard`: Gruppen-Herkunft eines Projektzugriffs annaehern.**
  `list-project-users` markiert User, die in einer Gruppe stehen, deren
  Mitglieder vollstaendig Projektmitglieder sind, als `via_group_candidates`.
  Mehr ist nicht zu holen: `getProjectGroupRoles`, `getProjectUserRoles`,
  `getProjectGroups`, `getMemberGroups` und `getGroupsByProject` fehlen alle in
  dieser Kanboard-Version - die Zuordnung Projekt->Gruppe ist nur schreibend
  erreichbar. Das Feld ist damit ein Verdacht, kein Nachweis, und die Ausgabe
  sagt das mit. `remove-project-user` ergaenzt bei Rueckgabe `false` einen
  `hint`, dass der Zugriff aus einer Gruppe stammen koennte; bisher blieb der
  Entzug stillschweigend wirkungslos. Verifiziert am lebenden System mit
  Wegwerf-Gruppe und -Projekt, beides wieder abgeraeumt.

### 1.61.0

- **`kanboard`: acht Subcommands fuer Gruppen.** `list-groups`,
  `list-group-members`, `create-group`, `add-group-member`,
  `remove-group-member`, `add-project-group`, `set-project-group-role`,
  `remove-project-group`. Auf office.azedo.at kommt der Projektzugriff
  ueberwiegend aus Gruppen, ein Entzug ueber `remove-project-user` blieb dort
  wirkungslos - `removeGroupMember` wirkt dafuer gruppenweit, was vor dem Entzug
  aufzulisten ist.
- **`kanboard`: deaktivierte User bleiben adressierbar.** `resolve_user()` nimmt
  jetzt auch eine numerische User-ID und faellt im Admin-Pfad auf `getAllUsers`
  zurueck, wenn der Name nicht im Cache steht; `setup` schreibt deaktivierte User
  mit `"is_active": 0` mit, statt sie herauszufiltern. Sonst ist gerade
  `remove-project-user` fuer Ausgeschiedene nicht aufrufbar - also im haeufigsten
  Fall, in dem man ihn braucht.

### 1.60.5

- **`wiki`: Schrumpf-Guard `lint-wiki.py --check-shrink`.** Vergleicht jeden
  geaenderten Artikel mit seiner Fassung in `git HEAD` und meldet, was
  verschwunden ist - ein Frontmatter-Feld, ein `##`-Abschnitt, ein Wikilink auf
  eine andere Entity. Nicht die Laenge: Verdichten ist erwuenscht. Der Punkt ist,
  dass eine verlorene Beziehung oder ein fehlender Abschnitt beim Durchlesen des
  neuen Textes niemandem auffaellt - dem Diff schon. Warnung statt Fehler, weil
  nur ein Mensch entscheiden kann, ob der Wegfall Absicht war. Abgeschaut bei der
  Referenz-Implementierung des Open Knowledge Format, deren Schreib-Werkzeug
  jeden Schreibvorgang verweigert, der eine bestehende Feld- oder Quellenliste
  verkleinert.
- **`wiki`: Abweichungen zur OKF-Referenz dokumentiert.** `stale_after` verlangt
  dort einen Zeitstempel mit UTC-Offset (ein reines Datum wird ignoriert, weil es
  in jeder Zeitzone einen anderen Moment meint), `verified` eine Liste von
  Mappings. Wir nehmen tagesgenaue Daten und eine flache Liste - beides bewusst,
  jetzt in den Frontmatter-Schemas als Tabelle festgehalten. Ausserdem: OKF ist
  aus `knowledge-catalog` in ein eigenes Repo umgezogen
  (`GoogleCloudPlatform/open-knowledge-format`), die Fassung unter `okf/` ist ein
  eingefrorener Snapshot.

### 1.60.4

- **`wiki`: zwei optionale Vertrauensfelder aus dem Open Knowledge Format 0.2.**
  `verified: ["human:mranner@2026-09-06"]` haelt fest, wer den Inhalt wann an
  einem echten System nachgeprueft hat - bisher stand das im Fliesstext und war
  damit nicht auffindbar. Der Akteur traegt die Aussage: was ein Mensch
  bestaetigt hat, wiegt schwerer als was ein Agent behauptet. `stale_after:
  2027-01-31` markiert Wissen, das an einen Stand gebunden ist (Paketversionen,
  Zertifikatslaufzeiten); der Lint warnt ab dem Datum. Beide Felder sind
  optional und flach gehalten, weil der Frontmatter-Parser des Lints nur flaches
  YAML liest - das OKF verschachtelt sie. Bestehende Wikis brauchen keine
  Migration: geprueft wird nur, was dasteht.

### 1.60.3

- **`bridge`: zwei Befunde aus einem Lauf ueber Remote Control.** Erstens sagt das
  Werkzeug selbst, was es nicht garantiert - ein erfolgreicher Versand quittiert
  mit `accepted by the server ... not confirmed read`. Der Erfolg gilt also der
  Annahme durch den Server, nicht der Zustellung und erst recht nicht dem Lesen;
  bisher war das im Skill nur aus dem Verhalten hergeleitet, jetzt steht der
  Wortlaut da. Zweitens hat die Einbahnstrasse eine konkrete Abhilfe: in der
  betroffenen Session `/remote-control` aufrufen, danach steht die Adresse. Die
  Meldung lautet vollstaendig `one-way: Remote Control is not connected` und
  erscheint nur im Tool-Ergebnis, nicht in der Nachricht - wer sie uebersieht,
  wartet auf eine Antwort, die nirgends ankommen kann.

### 1.60.2

- **`bridge`: ein vollstaendiger Austausch als Beispiel.** Die SKILL.md erklaerte
  `send`, `ack` und `done` je fuer sich, zeigte den Ablauf aber nie am Stueck -
  und die Reihenfolge ist genau der Punkt: erst quittieren, dann arbeiten. Das
  neue Beispiel geht den Weg von beiden Seiten durch, samt der Stelle, an der das
  `from`-Attribut des eingehenden Wrappers `unknown` lautet und nur die Adresse
  aus dem Nachrichtenkopf weiterhilft. Anlass war ein Abgleich mit den
  Skill-Empfehlungen von Anthropic (`skill-creator`), deren „Examples pattern"
  hier fehlte.

### 1.60.1

- **`bridge`: die Einbahnstrasse dokumentiert.** Senden koennen und erreichbar
  sein sind zwei verschiedene Dinge - eine Session ohne verbundenes Remote
  Control quittiert anstandslos, hat aber selbst keine Adresse, und der Versand
  meldet das nur als beilaeufiges `one-way`. Wer von dort aus ein Gespraech
  beginnt, wartet auf eine Antwort, die nirgends ankommen kann. `ListAgents`
  fuehrt beide Sorten gleich auf, die Richtung ist vorher also nicht zu sehen.
  Aufgefallen beim ersten echten Testlauf des Skills, bei dem `ack` und `done`
  aus einer nicht adressierbaren Session zurueckkamen - womit sich nebenbei
  bestaetigt hat, warum die Rueckadresse im Nachrichtentext steht und nicht nur
  im Transport.

### 1.60.0

- **Neuer Skill `bridge` - Nachrichten zwischen Sessions bekommen eine Quittung.**
  Ueber Remote Control lassen sich Sessions zwar per `SendMessage` ansprechen, nur
  meldet niemand zurueck, ob etwas angekommen ist: das Tool weckt die Gegenseite
  auf, mehr nicht, und ein blanker Text wird dort in aller Regel gar nicht als
  Antwortaufforderung gelesen. Wer eine Aufgabe hinueberschickt, sitzt danach vor
  einem Bildschirm, der von einer stillen Session nicht zu unterscheiden ist.
  `bridge` definiert drei Zeilenformen - `[bridge msg=<id> from=... reply=ack]`,
  `[bridge ack=<id>]` und `[bridge done=<id>] <Ergebnis>` - und trennt damit
  "angekommen" von "erledigt"; sonst wartet man bei einer langen Aufgabe
  minutenlang, ohne die Zustellung zu kennen.
- **Der Handshake liegt in der Nachricht, nicht in der Konfiguration.** Die
  Quittungsanweisung steht im Klartext im Nachrichtentext, weshalb die Gegenseite
  den Skill nicht installiert haben muss. Die naheliegende Alternative - ein
  zweiter, modell-aufrufbarer Skill auf der Empfaengerseite - versagte genau im
  wichtigsten Fall, naemlich bei einer fremden Maschine. Ein Skill mit
  `disable-model-invocation` wird beim Empfaenger ohnehin nie geladen, dort tippt
  niemand einen Schraegstrich.
- **`whoami` ist in `bridge` aufgegangen und ersatzlos entfallen.** Sein Inhalt
  steckt unveraendert in `/bridge who`, inklusive der Aufloesung ueber den
  Prozessbaum und der Begruendung, warum allein die bridge-Session-ID als Adresse
  taugt. Auf Maschinen, die den alten Skill schon verlinkt haben, bleibt der
  Symlink `~/.claude/skills/whoami` nach dem `git pull` als Leiche zurueck und
  muss dort von Hand weg - das Loeschen im Repo raeumt ihn nicht ab.
- **Grenze, bewusst so:** ein ausbleibender `ack` beweist nicht, dass die Nachricht
  nicht angekommen ist, sondern nur, dass keine Quittung zurueckkam. Eine
  belastbare Zustellung haette eine gemeinsame Ablage gebraucht; die faellt weg,
  sobald die Sessions auf verschiedenen Maschinen laufen, und das ist der
  Normalfall.

### 1.59.4

- **Repo-CLAUDE.md: der Kopfkommentar der Scripts ist eine gewollte Ausnahme.**
  Mit 1.59.3 tragen elf Scripts wieder die aktuelle Version im Dateikopf - nur
  stand nirgends, dass es sie gibt, und der Abschnitt darueber sagt, die Version
  stehe ausschliesslich in `VERSION`. Der naechste Release haette sie also
  erneut stehen lassen. Jetzt steht die Ausnahme samt Einzeiler zum Mitziehen im
  Release-Workflow.

### 1.59.3

- **Versionskommentare in den Scripts auf den Repo-Stand gebracht.** Elf Scripts
  in vier Skills fuehrten im Kopf ein `# version`, das seit dem jeweiligen
  Release nicht mehr angefasst worden war: `audit-wiki.py` stand auf 1.51.6, die
  sieben Scripts von `einfache-sprache` auf 1.37.0, `mail-as-me/extract.py` auf
  1.29.0, `swaks/build_mail.py` auf 1.52.0. Alle tragen jetzt 1.59.3. Damit
  bleibt es aber bei einer **zweiten** Stelle neben `VERSION`, und die veraltet
  nach demselben Muster wieder - beim naechsten Release mitziehen oder die Zeile
  streichen.

### 1.59.2

- **`wp-rest`: Custom Post Types mit eigenem REST-Namespace.** Die SKILL.md las
  sich, als laege jeder Post-Type unter `wp/v2` - `--type` und `--endpoint` tun
  das auch. Ein CPT kann sich aber einen eigenen Namespace registrieren (Web
  Stories: `web-stories/v1/web-story`), und `wp/v2/web-story` antwortet dann mit
  `rest_no_route`, was nach einem falschen Pfad aussieht statt nach dem falschen
  Namespace. Der Escape-Hatch-Abschnitt zeigt jetzt, wie `request GET types
  --param context=edit` je Typ `rest_namespace` und `rest_base` nennt und wie der
  Aufruf ueber `request --namespace` laeuft; an der Stelle, wo der Irrtum
  entsteht, steht ein Verweis darauf. Dazu der Hinweis, dass `context=edit` auch
  `password` einer passwortgeschuetzten Seite im Klartext liefert. Nur Doku, der
  Code konnte das schon.

### 1.59.1

- **`wiki`: Trigger-Testfaelle unter `evals/`.** Bisher gab es zum Skill nur einen
  Unit-Test der Praefix-Aufloesung (`test-lint-wiki.py`) - ob die Description
  ueberhaupt ausloest, war Annahme. Sieben Faelle im Schema des
  Anthropic-`skill-creator`: zwei fuer den mit 1.59.0 ergaenzten
  handlungsbezogenen Trigger (Eingriff an einem dokumentierten System, ohne dass
  das Wort „Wiki" faellt), drei fuer die klassischen Wege (fragen, eintragen,
  Remote-Config) und zwei Negativfaelle - ein Skill, der auf jede Dateiaenderung
  anspringt, ist so unbrauchbar wie einer, der nie anspringt. Nur Testmaterial,
  der Skill selbst ist unveraendert.

### 1.59.0

- **`wiki`: Remote-Config auch benutzerweit, `remotes list`/`add` statt Handarbeit.**
  Die Remote-Wikis wurden bis hierher ausschliesslich projekt-relativ aufgeloest;
  in sechs Projekten stand daraufhin dieselbe `.claude/wiki-remotes.json` mit
  demselben Infra-Eintrag, und in einem neuen Projekt fehlte sie - das
  Remote-Wiki war dort schlicht nicht abfragbar. Gelesen wird nun aus drei
  Quellen, je Key gemergt: `~/.claude/wiki-remotes.json`, dann die projektlokale
  Datei, dann `wiki-remotes.local.json`. Der Home-Eintrag ist die Bequemlichkeit
  der eigenen Maschine; was mit dem Projekt geteilt wird, gehoert weiterhin in die
  projektlokale Datei, sonst lintet ein `[[<remote>:<slug>]]` nur hier sauber.
  Dazu ein Script `scripts/wiki_remotes.py`: `list` nennt die drei Dateien und je
  Remote die **Herkunft** (`[home]`/`[projekt]`/`[local]`) - nach dem Merge waere
  sonst nicht mehr zu sehen, welcher Eintrag aus dem Projekt stammt -, `add
  <name> <host>:<pfad>` schreibt ins Projekt, mit `--home` benutzerweit,
  `--force` ueberschreibt. Legt ein `add` einen Eintrag an, den eine spaetere
  Quelle bereits verdeckt, sagt der Aufruf das; sonst schreibt ein `--home` still
  eine Datei, die nie gelesen wird. `lint-wiki.py` bezieht `load_remotes()` jetzt
  von dort (Modulname mit Unterstrich, damit er importierbar ist).
- **`wiki`: Trigger greift auch beim Handeln, nicht nur beim Fragen.** Die
  Description nannte als Ausloeser nur Fragen ans Wiki. Bei einem Deployment auf
  einen dokumentierten Host wurde der Skill deshalb nicht geladen, und der Agent
  klopfte Jail, vhost und Config-Pfad per `grep`, `ps` und `jls` ab - alles drei
  stand im Wiki. Ergaenzt um den handlungsbezogenen Ausloeser: vor einem Eingriff
  an einem Server oder Service - Deployment, Config-Aenderung, Fehlersuche -
  zuerst `query`. Nur Description, kein Code.

### 1.58.2

- **`wp-nf`: Snippets nach `references/`, Fallstricke bleiben in der SKILL.md.**
  Der Skill war mit dem vorigen Release auf 593 Zeilen gewachsen und lag damit
  ueber der Grenze, ab der Inhalt laut Repo-Konvention danebengehoert. Ausgelagert
  sind die vier Teile, die reine Ausfuehrungsrezepte sind: die beiden Read-Snippets
  (`snippets-read.md`), der `parent_id`-Guard samt SQL-Abwaegung fuer
  Uebersetzungsformulare (`wpml-writes.md`), der Preflight (`preflight.md`) und
  Export/Import (`export-import.md`). In der SKILL.md bleiben Zugriff, Datenmodell
  samt Footguns, der Write-Ablauf und das Diagnose-Muster - zusammen noch rund 320
  Zeilen. Bewusst **nicht** ausgelagert ist das Datenmodell: dass ein Feldwert an
  vier bis fuenf Stellen liegt, entscheidet, ob jemand ueberhaupt merkt, dass er
  den Preflight braucht - wer das erst in einer Referenzdatei findet, liest es nach
  dem Fehler statt davor. Jeder Verweis nennt deshalb die Konsequenz statt nur den
  Dateinamen, und die Abschnittsnummern sind auf 1-5 durchgezogen.

### 1.58.1

- **`wp-nf`: ein Write kann das Feld in ein anderes Formular verschieben.** Auf
  einer mehrsprachigen Site hat `$field->save()` ueber die Model-API bei zwei
  Feldern die `parent_id` geaendert - das Feld wanderte vom Uebersetzungs- ins
  Quellformular, ein Formular verlor dadurch seinen Absende-Button. Neun weitere
  Felder desselben Laufs blieben korrekt zugeordnet; betroffen waren nur die,
  deren Formular eine Uebersetzung eines anderen ist. Die bisherige Verifikation
  ueber die vier Ablagen deckt das nicht auf, weil der **Wert** ueberall richtig
  steht und nur die Zuordnung falsch ist. Abschnitt 5 haelt jetzt die `parent_id`
  vor und nach jedem Write fest und schreibt sie im Fall der Faelle per direktem
  `UPDATE` zurueck - bewusst nicht ueber die Model-API, weil dort der ausloesende
  Hook sitzt; die Caches beider Formulare werden danach neu gebaut. Der Preflight
  in Abschnitt 7 fuehrt `parent_id` und die Feldzahl des Formulars als fuenfte
  Pruefgroesse. Dazu eine Abwaegung, ob Writes auf Uebersetzungsformularen
  grundsaetzlich per SQL laufen sollten: Empfehlung bleibt die Model-API mit
  Guard, weil direktes SQL beide Spaltenpaare der Meta-Tabelle selbst konsistent
  halten muesste. Nebenbefund in Abschnitt 2: `update_setting('label', …)`
  schreibt die Spalte `nf3_fields.label`, laesst die gleichnamige Meta-Zeile aber
  stehen - eine fuenfte Stelle, an der ein alter Wert zurueckbleibt, diesmal mit
  umgekehrter Rollenverteilung.

### 1.58.0

- **Neuer Skill `cloudns`: DNS-Records bei ClouDNS.** Records einer Zone
  auflisten, anlegen, aendern und loeschen, dazu die Zonenliste des Accounts und
  eine autoritative Gegenprobe gegen alle Nameserver der Zone. Zonen anlegen oder
  loeschen kann der Skill bewusst nicht. Schreiben passiert erst mit `--commit`;
  ohne das Flag zeigt jeder Schreibbefehl nur den Bestand und die geplante
  Aenderung. Anlass war eine Kundenzone, die nicht auf den eigenen Nameservern
  liegt, sondern ueber Vanity-Namen bei ClouDNS - ein Umstand, der sich der
  NS-Liste nicht ansehen laesst und erst beim Reverse-Lookup auffiel. Vier
  Eigenheiten der API sind abgefangen: Fehler kommen mit HTTP 200 und
  `status=Failed` im Body, eine leere Zone liefert `[]` statt einer leeren Map,
  der Aenderungs-Endpoint heisst `mod-record.json` statt `modify-record.json`,
  und die TTL nimmt nur feste Werte an. Dazu zwei eigene Guard-Rails: ein CNAME
  wird nicht neben bestehende Records desselben Namens gesetzt, und ein
  abschliessender Punkt im Zielwert wird entfernt, weil ClouDNS ihn mitspeichern
  wuerde. Die Config legt `cloudns setup` an: ID-Variante abgefragt, Passwort
  verdeckt gelesen, Datei mit 0600 geschrieben und der Zugang gleich geprueft -
  damit weder ein Editor noch die Shell-History gebraucht wird. Neben den
  Records deckt der Skill `export`/`import` (BIND- und tinydns-Format), die
  SOA-Werte und den DNSSEC-Status samt DS-Records ab - der Export ist die
  Sicherung vor groesseren Aenderungen. Zwei Fallstricke des Imports sind
  benannt: `--delete-existing` raeumt die Zone vorher komplett ab, und ab 100
  Records laeuft der Import als Hintergrund-Job, meldet aber sofort Erfolg

### 1.57.1

- **`kanboard`: Faelligkeits- und Startdatum setzbar (`--due`, `--start`).**
  `create-task` und `update-task` boten nur Titel, Beschreibung und Owner - die
  Datumsfelder, die Kanboard am Task fuehrt, waren ueber den Skill nicht
  erreichbar. Aufgefallen bei einem Task, dessen Datum kein Faelligkeits-, sondern
  ein Startdatum war: ab dann konnte getestet werden, und weder das eine noch das
  andere liess sich eintragen. Beide Optionen nehmen `YYYY-MM-DD` oder
  `'YYYY-MM-DD HH:MM'`; andere Schreibweisen - auch das deutsche `13.10.2026` -
  weist das Script ab, weil Kanboard sie stillschweigend zu `0` (= nicht gesetzt)
  machen wuerde und die Aenderung dann als Erfolg gemeldet zurueckkaeme. Bei
  `update-task` loescht ein leerer Wert das Feld. Eine Eigenheit bleibt: ohne
  Uhrzeit setzt Kanboard bei `date_due` die aktuelle Uhrzeit ein, bei
  `date_started` 00:00 - das Datum stimmt in beiden Faellen, die Doku nennt es.
  (CR4645)

### 1.57.0

- **`kimai`: Stundensaetze lesen und setzen (`list-rates`, `set-rate`,
  `delete-rate`).** Der Stundensatz steht nicht im Feld `budget` - das ist ein
  Geldbudget -, sondern haengt als eigener Datensatz an Aktivitaet, Projekt oder
  Kunde. Genau einer der drei Scopes ist anzugeben; fuer Benutzer gibt es diesen
  Weg nicht, `/api/users/<id>/rates` antwortet mit 404. `--fixed` macht aus dem
  Satz einen Festbetrag je Eintrag, `--user` begrenzt ihn auf einen Benutzer.
  Wichtig ist die Vererbung: der engste gesetzte Satz gewinnt (Aktivitaet vor
  Projekt vor Kunde), eine neue Aktivitaet ohne eigenen Satz rechnet also sofort
  mit dem des Projekts. Und Kimai schreibt den ermittelten Satz beim Buchen in den
  Eintrag - eine spaeter gesetzte Rate wirkt nur auf neue Eintraege, bestehende
  behalten ihren Wert auch nach einem Umhaengen per `update-timesheet --activity`.
  Dafuer nimmt `update-timesheet` jetzt `--hourly-rate` und `--fixed-rate`, die den
  Satz am einzelnen Eintrag nachziehen. (CR4272)

### 1.56.2

- **`wp-rest`: Aufrufbeispiele und Voraussetzungen in der SKILL.md.** Der Skill
  beschrieb seine 26 Subcommands in Tabellen, zeigte aber keinen einzigen
  vollstaendigen Aufruf - ein Modell, das ihn laedt, musste sich jeden Befehl aus
  Spaltennamen zusammensetzen. Neu ist ein Abschnitt "Typische Ablaeufe" mit den
  fuenf Wegen, die in der Praxis vorkommen: Beitrag anlegen und einsortieren,
  bestehenden Inhalt ueber den Umweg Datei aendern, Bild hochladen und als
  Beitragsbild setzen, Instanz ueber die Domain waehlen, WooCommerce-Produkt
  aendern. Der zweite ist der wichtigste, weil er den Fallstrick weiter unten
  praktisch aufloest: `get-post --output`, lokal bearbeiten, `update-post
  --content-file` - so geht genau das zurueck, was vorher drin stand. Dazu ein
  Dreisatz fuer den ersten Kontakt mit einer unbekannten Site (`whoami`, aktives
  Theme, WooCommerce vorhanden?), der klaert, welche Teile des Skills dort
  ueberhaupt greifen. Die Aufrufzeile nennt jetzt die Voraussetzung (Python >= 3.9,
  stdlib only). Anlass: ein Abgleich mit den Anthropic-Empfehlungen zum
  Skill-Aufbau. (CR4641)

### 1.56.1

- **`wp-rest`: Profile liegen jetzt in `~/.claude/wp-rest.json` statt in der `.env`.**
  Das Schema `WP_<INSTANZ>_URL/_USER/_APP_PASSWORD` kam aus den vorhandenen Notizen
  und traegt bei mehreren Sites nicht: ein flacher Namensraum nimmt keine
  Verschachtelung auf (WooCommerce-Keys, Domain-Aliasse), und die Auffindung
  cwd/.env vor ~/.env laesst dasselbe Kommando je nach Arbeitsverzeichnis eine
  andere Site treffen - bei einem schreibenden Skill ein Risiko, nicht bloss eine
  Fehlermeldung. Die JSON folgt jetzt dem Muster von `jira`: `instances` als
  Objekt, `default`, pro Instanz `url`, `user`, `app_password`, optional
  `wc: {key, secret}` und `aliases`. Ueber die Aliasse (oder den Host der `url`)
  waehlt `--instance www.example.org` die Instanz, ohne dass der Profilname
  bekannt sein muss. Ein `.env`-Fallback bleibt bewusst aus, sonst gaebe es zwei
  Quellen mit Vorrangregel. (CR4641)

### 1.56.0

- **Neuer Skill `wp-rest`: WordPress-Inhalte ueber die REST-API pflegen.** Inhalte
  wurden bisher ohne festen Weg gepflegt - mal ueber einen PHP-/WP-CLI-Umweg mit
  vollem Dateisystemzugriff, mal ueber von Hand zusammengesetzte `curl`-Aufrufe,
  und das Wissen zum Zugang steckte verstreut in Notizen. Der Skill setzt
  stattdessen auf `/wp-json/wp/v2/` mit einem Application Password: kein SSH, kein
  sudo, kein PHP-Eval, einzeln widerrufbar und nur mit den Rechten seines
  Benutzers. Abgedeckt sind Beitraege, Seiten und wiederverwendbare Bloecke,
  Medien (Upload mit sprechendem Dateinamen als Slug, Alt-Text, Zuordnung),
  Kategorien und Schlagworte, Templates und Global Styles von Block-Themes sowie
  WooCommerce ueber `/wc/v3/`; ein `request`-Subcommand bleibt als Escape-Hatch
  fuer alles Uebrige. Mehrere Sites laufen ueber benannte Profile in der `.env`
  (`WP_<INSTANZ>_URL/_USER/_APP_PASSWORD`), analog zu `jira`. Zwei Fallstricke
  sind fest eingebaut: gelesen wird immer mit `context=edit`, weil
  `content.rendered` die Block-Kommentare verliert und beim Zurueckschreiben die
  Blockstruktur zerlegt - und Loeschen verlangt `--yes`, ohne das nur ein Dry-Run
  zeigt, was getroffen waere. Die Abgrenzung zu `wp-cli` steht in der SKILL.md:
  Cache, Plugins, Datenbank, Theme-Dateien und das Customizer-CSS von
  Classic-Themes kann die REST-API nicht. (CR4641)

### 1.55.0

- **`php-formatting`: neuer Abschnitt "Kommentare: Inhalt und Umfang".** Der Skill
  regelte bisher nur die Formatierung von Kommentaren (Leerzeilen um `/* */`), nichts
  zu ihrem Inhalt. Ein Kommentar steht jetzt ausdruecklich nur dort, wo er etwas
  traegt, das der Code nicht selbst sagt; Doc-Block am Klassen- oder Methodenkopf
  hoechstens zwei Zeilen, Inline-Kommentar einer. Beim Verschieben von Code gehoeren
  geerbte Kommentare auf denselben Pruefstand. PHPDoc-Annotationen (`@param`,
  `@return`, `@var`) sind ausgenommen, sonst widerspraeche die Regel dem Beispiel
  weiter unten im Skill. Anlass: ein siebenzeiliger Doc-Block an einer neuen Klasse,
  von dem nach dem Kuerzen zwei Zeilen uebrig blieben. (CR4639)

### 1.54.8

- **`kanboard`: `update-comment` nimmt jetzt auch `--file`.** Bisher gab es nur
  `--text`, womit ein laengerer Markdown-Kommentar nur ueber
  `--text "$(cat datei.md)"` zu aendern war - also durch die Shell, wo Backticks
  und `$` ausgewertet werden. `--text` und `--file` bilden nun wie bei
  `add-comment` eine sich ausschliessende Gruppe mit gleicher Semantik. (CR4638)

### 1.54.7

- **`wp-nf`: ein Feldwert liegt an vier Stellen, nicht an zwei.** Der Skill kannte
  `nf3_field_meta` und den Form-Cache. Dazu kommen die Legacy-Spalte
  `nf3_fields.default_value` und - auf mehrsprachigen Sites - der WPML-Quellstring
  in `icl_strings` (Kontext `ninja-forms-<form_id>`, Name `default-<field_id>`);
  beide schreibt die Model-API nicht mit, der Quellstring rendert ohne
  Uebersetzung sogar weiter. Ein Fix an HTML-Feldern war dadurch zur Haelfte
  wirkungslos, ohne dass die Verifikation "Meta plus Cache" das gezeigt haette.
  Abschnitt 2 fuehrt die vier Ablagen jetzt als Tabelle, Abschnitt 7 gibt sie
  nebeneinander aus und nennt die beiden Nachzieh-UPDATEs.
- **`wp-nf`: der Form-Cache ist PHP-serialisiert, nicht JSON.** `nf3_upgrades.cache`
  enthaelt `serialize()`-Ausgabe; ein `json_decode()` darauf liefert still `null`
  und laesst die Pruefung fuer jedes Feld eine Abweichung melden - ein Fehlalarm,
  der wie ein defekter Cache aussieht. `unserialize()` und die Key-Struktur
  (`id`, `fields`, `actions`, `settings`) stehen jetzt im Skill. (CR4633)

### 1.54.6

- **`kanboard`: Teilaufgaben und Kommentare bekommen eine ansprechbare Nummer.**
  Im UI haben beide keine sichtbare ID, eine referenzierte Zahl war dort also
  nicht auffindbar. `list-subtasks` und `get-comments` liefern jetzt je Eintrag
  ein Feld `ref` (`T1`, `K1`, …) in der Reihenfolge des UI, und SKILL.md schreibt
  die Schreibweise vor: `T3 "Log-Rotation umstellen" (812)` bzw.
  `K2 Michael, 09.09. 14:12: "…" (4471)`. Dazu die geprüften Randbedingungen -
  Sortierung nach `position` bzw. Erstellzeit, im UI pro Benutzer umkehrbar, und
  der Kommentar-Permalink `#comment-<id>`.

### 1.54.5

- **`swaks`: Entwurf vor dem Bau vorlegen.** Der Skill beschrieb Bau, Prüfung und
  Versand, sagte aber nicht, wann die Freigabe einzuholen ist. Der Abschnitt "Vor
  dem Versand prüfen" nennt das jetzt zuerst: bei Mail an Externe den Text im Chat
  zeigen, die `.eml` erst nach dem Go bauen. Vor der Freigabe gibt es ohnehin kein
  wörtliches Stück für `--expect-marker`. (CR4627)

### 1.54.4

- **`kanboard`: JSON-RPC-Aufrufe schicken jetzt eine User-Agent-Zeile.** Bisher
  gingen sie ohne, und im Access-Log des Kanboard-Servers stand nur ein `"-"` -
  Aufrufe des Skills waren dort von anderen POSTs auf `jsonrpc.php` nicht zu
  unterscheiden. Der Header lautet `azedo-skills kanboard`. Reine Kennzeichnung,
  am Verhalten der Aufrufe aendert sich nichts.

### 1.54.3

- **`envato`: `-o` lädt bei WordPress-Themes nicht mehr das falsche Archiv.** Die
  API liefert zwei URLs; `download_url` ist das All-Files-Paket mit Doku und
  Lizenzen, `wordpress_theme` das installierbare Theme-ZIP. Beim Download nach
  `-o` wurde `download_url` immer zuerst geprüft und ist bei Themes immer da -
  der Zweig für `wordpress_theme` war damit toter Code, und das Ergebnis ließ
  sich mit `wp theme install` nicht installieren. Das neue `--wp-theme` lenkt
  `-o` auf die zweite URL um, ohne Flag bleibt es beim bisherigen Verhalten.
  `SKILL.md` nennt den Unterschied jetzt unter "Item herunterladen", nicht nur
  als Randnotiz unter "Hinweise".

### 1.54.2

- **`swaks`: `--send` kennt jetzt `--cc` und `--bcc`.** Der Envelope entstand
  bisher allein aus `--to`; ein mitgegebenes `--bcc` fiel weg, weil der
  `--send`-Subparser mit `parse_known_args()` alles Unbekannte still verwarf. Die
  Mail ging damit raus, die stille Kopie zur Ablage nicht - und weil der Versand
  selbst gelingt, meldete nichts einen Fehler. `--send` setzt den Envelope nun aus
  `--to`, `--cc` und `--bcc` zusammen (doppelte Adressen fallen raus, Header
  kommen keine dazu) und lehnt unbekannte Flags mit Exit 2 ab, statt sie zu
  schlucken. Aufgefallen ist es erst mit dem Pflichtweg ueber `--send`: vorher
  schrieben die Snippets die Bcc-Adresse von Hand in den swaks-Envelope.
- **`swaks` und `mail-as-me`: Snippets und Hinweise nachgezogen.** `SKILL.md`,
  `references/bausteine.md` (neuer Abschnitt „Cc und Bcc") und
  `references/antworten.md` zeigen `--cc`/`--bcc` jetzt an **beiden** Aufrufen,
  ebenso der Versand- und der Antwort-Baustein in `mail-as-me`; die
  Versand-Checkliste nennt das Wiederholen der Flags als eigenen Punkt.

### 1.54.1

- **`lint-skills.py` prueft auch den Eintrag in `install.sh`.** Die Skill-Liste
  dort ist hartcodiert; fehlt ein Name, bekommt eine frische Installation keinen
  Symlink - auf einer Maschine, die den Skill laengst verlinkt hat, faellt das
  nie auf. Ein fehlender Eintrag ist jetzt ein Fehler, ein Name ohne
  zugehoeriges Verzeichnis eine Warnung. Beim Aufruf fuer einzelne Skills
  entfaellt die zweite Pruefung, weil der Rueckschluss dann nicht traegt.

### 1.54.0

- **Neues `scripts/lint-skills.py`** - prueft das Frontmatter aller Skills gegen
  die Anthropic-Empfehlungen und die Repo-Konventionen: Pflichtfelder, `name`
  gegen den Verzeichnisnamen, kebab-case, `description` unter 1024 Zeichen und
  als Block-Scalar notiert, keine `version` im Frontmatter, unbekannte
  Schluessel, Body ueber 500 Zeilen. Fehler setzen Exit 1, Warnungen nicht.
  Loest den Durchgang von Hand ab, der die Abweichung in 1.52.9 gefunden hatte -
  die geprueften Regeln sind statisch und brechen nur bei einem neuen Skill.
  Gegen acht Wegwerf-Skills mit je einem eingebauten Fehler durchgespielt.
- **`CHANGELOG.md`: 1.52.8 und 1.52.9 zusammengezogen.** Die beiden Eintraege
  liefen gegeneinander - 1.52.8 zog drei Versionsnummern nach, 1.52.9 entfernte
  das Feld. Der Befund steht jetzt bei 1.52.9, wo auch die Loesung steht; 1.52.8
  fuehrt nur noch die Festlegung zum Description-Stil, die Bestand hat.

### 1.53.1

- **`README.md` fuehrt wieder nur die aktuelle Version.** Der Changelog-Abschnitt
  hatte sich ueber 19 Versionen bis 1.50.0 zurueck angesammelt, entgegen der
  eigenen Regel im Release-Workflow. Vor dem Kuerzen geprueft: alle 19 stehen
  vollstaendig in der `CHANGELOG.md`, es geht nichts verloren.

### 1.53.0

- **`swaks`: `references/bausteine.md` geht jetzt ebenfalls über `--send`.** Die
  Datei bestand komplett aus rohen `swaks`-Aufrufen - genau den Beispielen, die
  zum Handaufruf mit maskiertem Passwort geführt hatten (CR4621, 1.52.7). Alle
  fünf Bausteine (Grundbefehl, mehrere Empfänger, HTML-Body, ein und mehrere
  Anhänge) sind auf `build_mail.py` plus `--send` umgestellt und gegen den
  Helper durchgespielt. Damit entfallen die `--header`-Zeilen für Zeichensatz
  und Encoding (setzt der Helper), das `@`-Präfix bei `--attach` und die
  `--attach-type`-Tabelle - den MIME-Type errät der Helper aus der Endung.
  Einen Inline-Body wie `swaks --body` gibt es nicht, der Text kommt aus einer
  Datei.
- **`swaks`: `references/antworten.md` erklärt den Versandweg statt ihn
  nachzubauen.** Der Abschnitt „Einfache Sonderfälle" hielt die
  `eval "$ENV"`-Vorbereitung für die Bausteine bereit; die braucht es nicht
  mehr. Der `localhost:25`-Fallstrick bleibt beschrieben, jetzt als Begründung
  dafür, warum `--send` der einzige Weg ist, der ohne den Passwort-Klartext
  auskommt.
- **`swaks`: SKILL.md zieht nach** - die Verweise auf „Sonderfälle mit
  Handaufruf" stimmten nach der Umstellung nicht mehr.

### 1.52.9

- **`metadata.version` ist aus allen Skills raus, `VERSION` gilt allein.** Die
  Angabe im Frontmatter war eine zweite Stelle fuer dieselbe Zahl und wurde bei
  Releases nicht mitgezogen - `einfache-sprache`, `humanizer-de` und `wie-bitte`
  standen deshalb auf 1.37.0, 5.2.0 und 1.46.0. Aufgefallen bei einem Durchgang
  durch das Frontmatter aller 32 Skills, der sonst nichts zu beanstanden fand:
  Pflichtfelder, Namensschema, Laengen und Zusatzschluessel sind konform, und
  keine `description` steht unquotiert mit einem `: ` im Text - der Fall, an dem
  strikte YAML-Parser abbrechen. Ein Nachziehen der drei Zahlen (1.52.8) haette
  sich beim naechsten Release wiederholt, also faellt das Feld weg; die Regel
  steht in der `CLAUDE.md`. Erhalten bleibt `upstream_version` in
  `humanizer-de`: sie nennt die Fassung des urspruenglichen Autors und veraltet
  durch unsere Releases nicht.

### 1.52.8

- **Stil der `description` festgelegt.** Die beiden Anthropic-Quellen
  widersprechen sich (dritte Person gegen Imperativ); massgeblich ist die
  neuere - also das hier ohnehin verwendete trigger-freudige Muster. Steht
  jetzt in der `CLAUDE.md`, damit die Frage bei jedem neuen Skill nicht neu
  aufgemacht wird.

### 1.52.7

- **`swaks`: Der Versand laeuft ausschliesslich ueber `build_mail.py --send`.**
  Die SKILL.md beschrieb `--send` zwar als Regelweg, liess daneben aber rohe
  `swaks …`-Beispiele stehen; wer die woertlich nahm, brauchte Zugangsdaten, die
  der Helper bewusst zurueckhaelt. `--show-config` und `--swaks-env` zeigen das
  Passwort maskiert als `<gesetzt>` - dieser Literalstring ging als Passwort an
  den Relay und die Sitzung endete mit `535 5.7.8 Error: authentication failed`,
  ohne dass Mail rausging. Das Anhang-Beispiel ist jetzt zweistufig ueber
  `--send`, der Handaufruf ist als Ausnahme fuer die Sonderfaelle aus
  `references/bausteine.md` gekennzeichnet, und an beiden Stellen steht, dass das
  maskierte `auth_password` eine Anzeige und keine Passwortquelle ist (CR4621).

### 1.52.6

- **`wiki`: Wikilinks auf lokale Nachbar-Wikis lösen jetzt auf.** Ein
  `[[<präfix>:<slug>]]` galt nur dann als gültig, wenn `<präfix>` in
  `.claude/wiki-remotes.json` stand - auf ein Wiki am anderen Server konnte man
  verlinken, auf das im Nachbarordner nicht. Der Linter prüft das Präfix nun
  zuerst gegen die Geschwister-Verzeichnisse unter `wiki/` und erst danach gegen
  die Remotes. Der lokale Fall ist dabei streng: anders als bei Remotes liegt das
  Ziel greifbar da, ein fehlender Slug ist also ein Fehler und keine
  Nachsicht-Regel. Aufgefallen in einem Projekt mit einem Wiki je Schulfach, wo
  der Verweis vom einen Fach aufs andere als toter Link gemeldet wurde (CR4616).
- **`wiki`: Testscript für die Präfix-Auflösung des Linters.**
  `scripts/test-lint-wiki.py` baut ein Wegwerf-Projekt mit zwei Nachbar-Wikis,
  einem Verzeichnis ohne `wiki/`-Unterordner und einer `wiki-remotes.json` und
  prüft die sieben Fälle, die der Punkt darüber auseinanderhält - darunter der,
  bei dem ein Präfix lokal **und** als Remote bekannt ist und die lokale,
  strengere Prüfung gewinnen muss. Gegen die Fassung davor laufend schlägt es in
  genau drei Fällen fehl; ein Test, der auch ohne die Änderung grün ist, belegt
  nichts (CR4616).
- **`wiki`: Doku zur Präfix-Auflösung nachgezogen.** `references/remote-wikis.md`
  beschrieb den Verweis über die Wiki-Grenze nur als Remote-Fall; der Abschnitt
  heißt jetzt „Auf Entities anderer Wikis verweisen" und führt die drei Stufen
  auf, inklusive der Frage, wer bei doppelt bekanntem Präfix gewinnt. Dazu die
  `lint`- und `query`-Abschnitte in `references/subcommands.md` und der Satz zum
  wikiübergreifenden Cross-Referencing in `SKILL.md`, der bis 1.52.5 nur
  eingeschränkt stimmte (CR4616).

### 1.52.5

- **`wiki`: Der Linter sieht jetzt auch `log.md` und `index.md`.** Beide liegen
  eine Ebene ueber `wiki/` und fielen damit aus `rglob("*.md")` - ihre Wikilinks
  wurden nie geprueft. Aufgefallen an einem erfundenen `[[wiki-schema-und-regeln]]`
  in `log.md`, das ein vollstaendiger Lauf als "Keine Probleme gefunden" quittierte.
  Tote Links dort laufen als **Warnung**, nicht als Fehler: `log.md` ist
  historisch, ein Eintrag von damals darf auf einen seither aufgeloesten Artikel
  zeigen. Als Ziel zaehlen beide Dateien weiterhin nicht, sonst meldeten sie sich
  selbst als verwaiste Seite (CR4614).

### 1.52.4

- **`wiki`: `log.md` wird von oben beschrieben.** Die Richtung stand nirgends,
  also wurde an beiden Enden geschrieben - im azedo-Wiki entstanden so von Juli
  bis September zwei Journale in einer Datei: 19 Tage nur im oberen Lauf, 9 nur
  im unteren, sieben Tage in beiden mit verschiedenen Eintraegen. Wer nur ein
  Ende las, sah die halbe Historie. `references/compilation-guide.md` legt jetzt
  fest: neuer Eintrag an den Anfang des heutigen Tagesabschnitts, neuer Tag ganz
  nach oben (CR4614).

### 1.52.3

- **`tcsh`: `&&` und `||` gehoeren nicht auf die `sh -c`-Liste.** Der Skill
  fuehrte bedingtes Chaining als tcsh-Luecke ("Invalid null command"). Auf
  fry, jailer und mom (tcsh 6.22.04 als `/bin/csh`) laeuft `cmd1 && cmd2`
  durch, samt Kurzschluss und auch nach Pipes und Redirects. Reproduzierbar ist
  stattdessen `Ambiguous output redirect.`, sobald `2>&1` im selben Befehl
  steht - daher vermutlich die Verwechslung. Betroffen waren die
  Entscheidungsmatrix und das Beispiel in `SKILL.md` sowie zwei Stellen in
  `references/syntax.md`. Die Stderr-Regeln und `$()` bleiben unveraendert,
  beides gegengeprueft (CR4614).

### 1.52.2

- **`wp-sync-dev`: `chown` gehoert ins Jail, nicht auf den Jail-Host.** Schritt 3
  zeigte fuer „Ziel Prod" eine Kette aus `chown` und `chmod` auf dem Jail-Host.
  Bei iocage bricht das `chown` mit `chown: <wwwuser>: illegal user name` ab -
  Web-User stehen nur in der Passwortdatenbank des Jails -, waehrend das `chmod`
  durchlaeuft: korrekte Rechte auf Dateien, die noch dem Owner der Quelle
  gehoeren. Die Anleitung trennt beides jetzt, mit dem Jail-Pfad fuer
  `iocage exec` und dem Host-Pfad fuer `chmod`/`find`; ezjail bleibt ein Aufruf
  (CR4614).

### 1.52.1

- **`kanboard`: Freitext kommt wahlweise aus einer Datei.** Laengere Kommentare
  und Beschreibungen mussten als `--text "$(cat datei.md)"` durch die Shell -
  mit dem ueblichen Risiko, dass Backticks, `$` und Anfuehrungszeichen unterwegs
  ausgewertet werden. `add-comment` bekommt `--file <pfad>` (Gegenstueck zu
  `set-handoff`), `create-task` und `update-task` bekommen
  `--description-file <pfad>`. Die Datei-Option schliesst die Text-Option jeweils
  aus; bei `add-comment` ist eine von beiden noetig (CR4614).

### 1.52.0

- **`swaks`: Der Versand hat einen eigenen Befehl.** Die vorgeschriebene
  Aufrufform hatte `swaks` nie am Befehlsanfang stehen (der Versandweg musste
  vorher per `eval "$ENV"` in die Shell), womit keine Bash-Freigabe darauf
  greifen konnte - der Versand wurde abgelehnt, nachdem Adressrecherche, Bau
  und `--verify` bereits gelaufen waren (CR4613).
  - `build_mail.py --send <eml> --to ... --from ...`: loest den Versandweg
    selbst auf, gibt ihn als `SWAKS_OPT_*` an die Umgebung des
    `swaks`-Prozesses und prueft danach alle drei Erfolgsbedingungen
    (Exit-Code, `queued as`, keine `^<.\*`-Zeile). Exit `0` heisst versendet,
    Exit `1` nennt den Befund im JSON und auf stderr; das swaks-Protokoll
    steht in `<eml>.swaks.log`.
  - Nebeneffekt: das SMTP-Passwort verlaesst den Prozess nicht mehr. `--swaks-env`
    bleibt fuer den Aufruf von Hand, die Warnung, seine Ausgabe nie ungefiltert
    anzuzeigen, steht jetzt in `references/versandweg.md`.
  - `SKILL.md` und `references/antworten.md`: Bau/`--verify` und Versand sind
    zwei getrennte Befehle, mit der Begruendung dazu (eine Freigabe greift auf
    den Befehlsanfang). Die Pruefkette von Hand bleibt als Alternative
    dokumentiert.

- **`swaks`: `--verify` unterscheidet den vertippten Marker von der falschen
  Mail.** Weicht `--expect-marker` nur in der Gross-/Kleinschreibung ab, sagt
  die Meldung das jetzt ausdruecklich, statt nur "nicht gefunden" zu melden -
  die Diagnose lief bisher ueber das Dekodieren des Text-Parts. Der Befund
  bleibt Exit `1`, die Blockade also bestehen.
- **`swaks`: Der Hinweis zu `--subject` war auf den falschen Befehl bezogen.**
  Er galt dem `swaks`-Aufruf, wurde aber auf `build_mail.py` gelesen, wo
  `--subject` umgekehrt Pflicht ist - der Bau brach mit Exit 2 ab. SKILL.md
  benennt jetzt beide Seiten.

- **`imap`: `contacts` sammelt die Adressen eines ganzen Threads.** Der
  Empfaengerkreis einer Antwort steht selten vollstaendig in der zuletzt
  eingegangenen Mail - eine Adresse aus dem Verteiler taucht oft nur in einer
  einzigen aelteren Nachricht auf, und die eigenen Antworten liegen im
  "Gesendet" eines anderen Kontos. In CR4613 mussten fuenf Adressen deshalb von
  Hand ueber die References-Kette rekonstruiert werden.
  - `imap contacts <uid>` bzw. `-m <message-id>` folgt `References` und
    `In-Reply-To`, wertet `From`, `Reply-To`, `To` und `Cc` aller gefundenen
    Mails aus und gibt je Adresse Name, Rollen und Trefferzahl aus. `--json`
    liefert zusaetzlich die gefundenen Mails und die offenen Message-IDs.
  - Gesucht wird ueber **alle** konfigurierten Konten, nicht nur das der
    Startmail; `-a`/`-f` grenzen wieder ein. Je Ordner geht ein SEARCH ueber
    alle offenen IDs (OR-Kette) statt einer je ID.
  - Nicht auffindbare IDs (die Kopien der Gegenseite) stehen als Warnung auf
    stderr, der Exit-Code bleibt `0`. Neu: `references/contacts.md`.
- **`swaks`: Die Kontaktaufloesung nennt beide Wege.** Bei einer Antwort
  `imap contacts`, bei einer neuen Mail an einen Namen die - **optionale** -
  `swaks-contacts.tsv`. Der Ablauf baute bisher auf einer Datei auf, die es
  nicht ueberall gibt; ihr Fehlen ist jetzt ausdruecklich kein Fehler.

- **`swaks`: `--swaks-env` maskiert das Passwort.** Es schrieb
  `SWAKS_OPT_auth_password='...'` unmaskiert auf stdout - beim Pruefen der
  Route landete das SMTP-Passwort damit in Transcript und Shell-History
  (CR4613, ein Maskierungsversuch war zuvor am sed-Muster gescheitert).
  - Default ist jetzt `<gesetzt>` wie bei `--show-config`, mit einem Hinweis
    obendrauf. Den Klartext gibt es nur mit `--reveal-password`.
  - Die maskierte Fassung ist eine Anzeige, kein `eval`-Input: wird sie doch
    evaluiert, weist der Relay die Sitzung mit `535` ab - laut und folgenlos.
  - Der Regelweg braucht sie ohnehin nicht mehr, der laeuft ueber `--send`.

### 1.51.6

- **`wiki`: Zerlegen ist jetzt ein eigener Refactor-Weg.** `refactor` kannte fuer
  einen zu langen Artikel nur Verschieben in eine Procedure und Kuerzen auf
  Satzebene - ein Sammelbecken, das mehrere Gegenstaende unter einem Namen
  fuehrt, kam als "bleibt lang, ist Substanz" heraus. Die Entflechtung von
  `freebsd-shell-pitfalls` (811 -> 241 Zeilen, vier neue Procedures) lief
  deshalb ausserhalb des Skill-Ablaufs.
  - `audit-wiki.py`: neues Signal `MEHRTHEMIG` (viele gleichrangige H2-Themen,
    wenig Unterbau, nur bei ohnehin zu langem Artikel). Kalibriert am
    azedo-Wiki im Stand vor der Entflechtung: von 190 Artikeln traf es genau
    `freebsd-shell-pitfalls`. Schrittnummern ("## 6. Datenbank") zaehlen nicht
    als Thema, sonst meldet jede nummerierte Checkliste. JSON zusaetzlich mit
    `h2_share` und `topic_titles`.
  - `pflege.md`: neue Kategorie `-> EIGENER ARTIKEL` mit Drei-Fragen-Kriterium
    und Abgrenzung zu `-> PROCEDURE`, Abschnitt "Zerlegen statt kuerzen" mit
    den Schritten beim Teilen (eingehende Verweise umhaengen, Verweisliste im
    Rumpf, Umbenennen, nicht mit dem Verdichten mischen).

### 1.51.5

- **`wiki`: `LOGBUCH` schlaegt nicht mehr bei Datum im Dateinamen an.** Unter
  `## Quellen` zaehlte jeder `raw/`-Pfad mit Datum im Namen als datierter
  Eintrag - also genau die Rohquellen, die der Abschnitt aufnehmen soll. Ein
  aufgeraeumter Artikel blieb dadurch dauerhaft im Audit, ohne dass sich etwas
  daran haette abstellen lassen.
  - `audit-wiki.py`: Datumsangaben in Code-Spans und Pfaden werden vor dem
    Zaehlen ausgeblendet; ein Logbuch-Eintrag traegt sein Datum im Fliesstext.

### 1.51.4

- **`wiki`: `## Quellen` ist keine Ablage mehr.** Der Abschnitt war Pflicht und
  gleichzeitig von der Historie-Messung ausgenommen - Skill und Wiki-CLAUDE.md
  leiteten Herleitung und ueberholte Zustaende dorthin, das Audit sah den Haufen
  nicht. Ergebnis waren Session-Listen ("Session 2026-07-05: ...") in 186 von 254
  Artikeln des azedo-Wikis, also Arbeitsprotokolle, die der Aufnahmefilter
  eigentlich ausschliesst.
  - `audit-wiki.py`: neues Signal `LOGBUCH` (datierte Aufzaehlungspunkte unter
    `## Quellen`, ab dem dritten); `HISTORIE` rechnet jetzt ueber den ganzen
    Artikel statt nur ueber den Fliesstext.
  - `SKILL.md`: Herleitung wird gestrichen statt nach `## Quellen` verlagert;
    ein Beleg bleibt als Nebensatz im Fachabsatz.
  - `pflege.md`: `HISTORIE` wird gestrichen statt umgelagert, neue Kategorie
    `LOGBUCH`, Muster "Quellen als Session-Liste".
  - `frontmatter-schemas.md`: `## Quellen` optional, nur echte Rohquellen.

### 1.51.3

- **`wp-sync-dev`/`telegram`/`envato`: `disable-model-invocation: true` gesetzt**,
  Natursprache-Trigger-Beispiele aus der Description entfernt. Alle drei
  lassen sich ab jetzt nur noch per explizitem `/wp-sync-dev`, `/telegram`
  bzw. `/envato` laden, nicht mehr ueber die Description vom Modell selbst.

### 1.51.2

- **`sec-audit-transcripts`/`whoami`: redundanten Trigger-Text aus der Description
  entfernt.** `disable-model-invocation: true` im Frontmatter setzt bereits
  durchsetzend um, was der Text ("NUR auf ausdruecklichen Aufruf laden ...")
  nur beschrieb - das Flag entfernt den Skill komplett aus dem Kontext des
  Modells, die Description wird bei gesetztem Flag gar nicht erst geladen.

### 1.51.1

- **`sec-audit-transcripts apply` akzeptiert jetzt auch Mustertreffer.** Bisher
  scannte `apply --fingerprint` nur mit `with_patterns=False` - ein per
  Mustersuche gefundenes, von Hand bestaetigtes Geheimnis (z.B. ein
  DB-Passwort in einem `sed`-Rotationsbefehl, nie als known-secret
  registriert) hatte dadurch nie eine Chance, seinen Fingerprint
  wiederzufinden. `scan --emit-cleanup` bleibt bewusst known-secret-only -
  ein Mustertreffer durchlaeuft immer erst die menschliche Bewertung
  (Kategorie B), automatisch geloescht wird kein Mustertreffer. Gefunden bei
  CR4589 bei der Pruefung der 48 bis dahin ungeprueften Mustertreffer -
  darunter zwei echte DB-Passwoerter (wwwseiersberg, corrisdwh) und ein
  Netzwerk-Passwort (swpoemusik).

### 1.51.0

- **`sec-audit-transcripts fix-perms` deckt jetzt die Scan-Ziele ab.** Bisher
  fasste `fix-perms` nur vier feste Pfade an (`~/.claude`, `~/.env`,
  `~/.muttrc`, `sec-audit-transcripts/`), waehrend `scan` 13 Ablagen
  durchsucht - `projects/`, `file-history/`, `paste-cache`, `/tmp/claude-*` und
  mehr blieben unangetastet. Neu: rekursiver Durchlauf ueber dieselben
  `DEFAULT_TARGETS`, Verzeichnisse auf 0700, Dateien auf 0600. Gefunden bei
  CR4589 - `tool-results/bs9gj3kf0.txt` mit einem Zertifikats-Private-Key war
  `0644` world-readable, 141 Dateien betroffen.
- **`fix-perms` bricht nicht mehr bei `PermissionError` ab.** Dateien, die
  einem anderen User gehoeren (z.B. root-Artefakte fremder Jail-Sessions unter
  `/tmp/claude-*`), werden jetzt als Fehler gesammelt und am Ende gemeldet
  (Exit-Code 3) statt den Lauf mittendrin abzubrechen und bereits behobene
  Aenderungen unvermerkt zu lassen.

### 1.50.1

- **`sec-audit-transcripts`: nur noch auf ausdruecklichen Aufruf**. Die
  Description lud den Skill bislang auch bei Fragen wie "steht ein Passwort im
  Transkript" von selbst - er lauscht jetzt ausschliesslich auf
  `/sec-audit-transcripts`, analog zu `whoami`.

### 1.50.0

- **Neuer Skill `sec-audit-transcripts`.** Sucht bekannte Geheimniswerte aus den
  lokalen Quellen (`~/.muttrc`, `~/.env`, `~/.claude/*.json`, `~/.ssh/id_*`) in
  allen Ablagen von Claude Code und meldet nur Fundstelle, Rolle und einen
  HMAC-Kurzhash - nie den Wert. Geprueft wird nicht nur
  `~/.claude/projects/**/*.jsonl`, sondern auch `history.jsonl` (haeufigster
  Fundort, weil Zugangsdaten beim Einrichten getippt werden), `file-history/`,
  `shell-snapshots`, `paste-cache`, `session-env`, `sessions`, `plans`,
  `backups`, `cache`, `feedback`, `todos` und `/tmp/claude-*`. Subcommands
  `scan/sources/fix-perms/ack/unack/list/apply`, Exit-Codes 0/1/2/3 fuer den
  unbeaufsichtigten Lauf, Zustandsdatei mit Fingerprints gegen die ewige
  Wiedervorlage.
- **Der Guard gegen den Lauf bei offener Session hielt sich selbst fuer die
  Session.** `pgrep -a -f claude` fand nicht nur Claude Code, sondern auch die
  aufrufende `sh` - das Bereinigungs-Script liegt unter `~/.claude/…` und trug
  das Wort damit im eigenen Pfad. Auf FreeBSD bedeutet `-a` „Vorfahren nicht
  ausschliessen" (nicht wie unter Linux „Kommandozeile mitdrucken"), und ein
  Vorfahr ist die eigene Shell. Der Klammer-Trick `[c]laude` half hier nicht,
  weil das Wort nicht im Muster steht, sondern im Pfad. Gesucht wird jetzt nach
  `libexec/claude`, dem Pfad der echten Binary.

### 1.49.12

- **`wiki`: Vollstaendigkeit als Gegengewicht zu den Kuerzungsregeln.** Die
  Schreibregeln zogen alle in eine Richtung - filtern, kuerzen, ersetzen -, und
  ein Artikel, der nur das halbe Verfahren beschreibt, verstiess gegen keine
  davon. Der neue Unterabschnitt „Kuerzen heisst Woerter streichen, nicht
  Sachverhalte" haelt fest, dass Bedingung, Sonderfall und Folge vollstaendig
  hineingehoeren, sobald der Aufnahmefilter den Sachverhalt durchgelassen hat.
- **Interne Personennamen in den Aufnahmefilter.** Die Liste „Grundsaetzlich
  nicht aufgenommen" nannte Kundendaten, aber nicht die Kanboard-/CRIS-Usernamen
  von Kolleginnen und Kollegen. Aufgefallen beim Anlegen von
  `wiki/cris/wiki/modules/verwarnungen-penaltycard.md`: zwei Innendienst-Usernamen
  standen als Beleg im Body, obwohl die Kartennummern denselben Zweck erfuellen.

### 1.49.11

- **`kanboard move-task` mit fremdem `--project` scheitert nicht mehr still.**
  Kanboard fuehrt `moveTaskPosition` nicht ueber Projektgrenzen hinweg aus und
  antwortet nur mit `false`; das Script gab daraufhin `{"success": false}` mit
  Exit-Code 0 aus, ohne zu sagen, was fehlt. Weicht das aufgeloeste `--project`
  vom Projekt des Tasks ab, delegiert `cmd_move_task()` jetzt an
  `cmd_move_project()` - der Weg, der `moveTaskToProject` und das anschliessende
  Setzen von Spalte/Swimlane samt Offen/Geschlossen-Status bereits korrekt macht.
  Aufgefallen beim Verschieben eines Tasks von Corris nach CRIS: zwei stille
  Fehlversuche, bevor `move-project` half.
- **Abgrenzung in der Doku nachgetragen.** `SKILL.md` fuehrt `move-project` jetzt
  bei den haeufigsten Aufrufen und sagt, dass `move-task` die Spalte innerhalb des
  Projekts wechselt; `references/tasks.md` beschreibt die neue Umleitung und dass
  die Ausgabe dann die von `move-project` ist.

### 1.49.10

- **`handoff` auf den aktuellen Upstream-Stand nachgezogen** (`386d4ff` -> `6654f6b`).
  Inhaltlich betrifft das eine Zeile: der Abschnitt „Empfohlene Skills" benennt jetzt,
  fuer welche Skills der naechste Agent **das Skill-Tool aufrufen** soll, statt sie nur
  vage zu „verwenden" - die schaerfere Formulierung sagt dem Nachfolger, was er
  konkret tun soll. Fixes oder neue Faehigkeiten gab es upstream nicht.
- **`agents/openai.yaml` bewusst ausgelassen.** Der Upstream legt sie als
  Codex-Metadaten an, sie setzt aber `allow_implicit_invocation: false` - dieselbe
  Einschraenkung, die das Entfernen von `disable-model-invocation` beim Vendorisieren
  aufgehoben hat. Wer sie beim naechsten Sync mitnimmt, dreht die Anpassung
  unbemerkt zurueck; im Herkunftsblock steht deshalb, dass die Datei fehlt und warum.

### 1.49.9

- **`handoff`: die `description` im Frontmatter brach strikte YAML-Parser ab.** Sie
  stand als unquotierter Plain-Scalar da und enthaelt `Trigger: /handoff.` - ein
  Doppelpunkt mit folgendem Leerzeichen mitten im Wert, den ein strikter Parser als
  verschachtelten Mapping-Key liest (`Nested mappings are not allowed in compact
  mappings`). Claude Code parst tolerant und zeigte nichts; ein anderes Harness, das
  dieselben Skills ueber `~/.agents/skills/` einbindet, uebersprang den Skill still
  und fiel auf eine aeltere Kopie zurueck - der Fehler faellt also erst dort auf, wo
  niemand ihn sucht. Jetzt Block-Scalar (`description: >`) wie in den uebrigen 30
  Skills; `handoff` war als vendorisierter Fork der einzige Ausreisser. Ein Lauf ueber
  alle SKILL.md bestaetigt: kein weiterer Skill betroffen.
- Konvention in `CLAUDE.md` unter „Neuer Skill" festgehalten, damit der naechste Fork
  nicht dieselbe Stelle trifft.

### 1.49.8

- **`kanboard`: vierte Sicherheitsregel - zustandsaendernde Subcommands einzeln
  absetzen.** Aufgelaufen ist das an einer Befehlskette aus `add-comment`,
  `move-task` und `close-task` in einem einzigen Shell-Aufruf: der Kommentar
  scheiterte an einem falsch erinnerten Parameternamen, die beiden folgenden Aufrufe
  liefen weiter, und der Task war geschlossen, bevor seine Begruendung darin stand.
  Die bestehende Regel, `close-task` nur auf ausdruecklichen Wunsch auszufuehren,
  setzt voraus, dass beim Schliessen stimmt, was vorher passiert sein sollte - eine
  Kette, die ueber einen Fehlschlag hinweglaeuft, hebelt sie aus. Die Doku war
  korrekt, der Parametername stand richtig in der Referenz; gefehlt hat die Regel,
  vor dem Schliessen ueberhaupt hinzusehen.

### 1.49.7

- **`kimai`: das Viertelstunden-Raster galt nur fuer `log`, `create-timesheet`
  buchte die uebergebenen Rohzeiten.** Die Regel stand ausschliesslich in der
  SKILL.md, und zwar erst in deren zweiter Haelfte - wer bis zur
  Subcommand-Referenz las, bekam sie nicht zu sehen und buchte etwa 07:49-08:19
  statt 08:00-08:30. Das Script rundet `--begin` jetzt selbst auf und verschiebt
  ein gesetztes `--end` um dieselbe Differenz, sodass die Dauer erhalten bleibt;
  die Verschiebung geht auf stderr, still passiert sie nie. Wichtig ist das
  Aufrunden, weil der Anker der naechsten Buchung das Ende der vorherigen ist -
  ein einziger krummer Eintrag versetzt sonst den Rest des Tages.
- `--no-snap` bucht die Rohzeiten unveraendert, fuer den Fall, dass eine krumme
  Zeit die richtige ist.
- **Ausserdem umgebaut, weil die Regel vorher an der falschen Stelle stand:** Der
  Befehlskatalog liegt jetzt in `references/timesheets.md`, `references/stammdaten.md`
  und `references/import-hours.md`; die SKILL.md fuehrt stattdessen einen Abschnitt
  „Zeitregeln" **vor** der Befehlsreferenz. Anker, Viertelstunden-Raster und
  Overlap-Guard standen bis dahin doppelt - einmal beim `log`-Subcommand, einmal unter
  „Hinweise" - und waren schon auseinandergelaufen. Jetzt eine Fassung, und sie steht
  dort, wo sie gelesen wird, bevor der erste Befehl abgesetzt ist. Die SKILL.md schrumpft
  damit von 313 auf 175 Zeilen (Progressive Disclosure, wie beim `kanboard`-Skill).

### 1.49.6

- **`mainwp`: bei `delete-site-v1` gibt es keinen Dry-Run, obwohl das Schema
  einen fuehrt.** Die Sicherheitsregel des Skills verlangt vor destruktiven
  Operationen zuerst `--dry-run` -- genau dort ist sie nicht erfuellbar. Alle
  drei Wege enden ohne Vorschau: ohne `--confirm` blockt das Script die als
  destruktiv markierte Ability vorab, mit `--confirm` antwortet die API
  `400 mainwp_invalid_input: Cannot specify both dry_run and confirm`, und
  `--dry-run` am Wrapper zeigt nur den Request, ohne die API aufzurufen. Wer die
  Regel woertlich befolgt, dreht sich zwischen zwei Fehlermeldungen im Kreis und
  haelt am Ende die eigene Aufrufform fuer falsch. Der neue Abschnitt „Site aus
  dem Dashboard entfernen" nennt stattdessen die Vorabkontrolle, die hier den
  Dry-Run ersetzt: ID per `list-sites-v1 --param search=` bestaetigen, dann
  loeschen. Die Sicherheitsregel traegt die Ausnahme jetzt selbst, weil
  `--dry-run` (Wrapper) und `dry_run` (Schema) zwei verschiedene Dinge sind.
- Ausserdem festgehalten, dass `delete-site-v1` nur den Dashboard-Eintrag
  entfernt und die Site samt `mainwp-child` unangetastet laesst -- was beim
  Stilllegen eines Auftritts der gewuenschte Umfang ist, beim Abbau aber nur
  ein Schritt von mehreren.

### 1.49.5

- **`wiki`: die Scripts waren nur ueber einen Pfad erreichbar, den die SKILL.md
  nie nannte.** Die `references/` riefen `lint-wiki.py` und `audit-wiki.py`
  bereits korrekt als `python3 "$SKILL_DIR/scripts/…"` auf, die SKILL.md selbst
  fuehrte `$SKILL_DIR` aber nirgends ein und nannte die beiden Scripts als
  nackte relative Pfade. Wer nur die SKILL.md gelesen hatte, loeste sie
  projekt-relativ auf (`.claude/skills/wiki/scripts/…`) und bekam
  `No such file or directory` -- was wie ein fehlendes Script aussieht, nicht
  wie ein falscher Pfad. `wiki` war der einzige Skill mit Scripts und **null**
  `$SKILL_DIR`-Erwaehnungen; die uebrigen 18 fuehren die Variable oben ein.
  Jetzt steht auch hier eine Tabelle, die `$SKILL_DIR` (Skill, global
  installiert) von `<WIKI_ROOT>` (Daten, projekt-relativ) trennt, samt der
  Fehlermeldung, an der man den verwechselten Pfad erkennt.
- **Verschaerft wurde die Verwechslung durch den WIKI_ROOT-Absatz**, der
  „**relativ zum Projekt-Root** … kein absoluter Home-Pfad" einschaerft. Das
  gilt den Wiki-Daten, liest sich aber wie eine Regel fuer den ganzen Skill --
  der Absatz sagt jetzt dazu, dass die Scripts ausserhalb des Projekts liegen.

### 1.49.4

- **README: Abschnitt „Skills umbauen".** Die beiden Fehlerarten aus 1.49.2 und
  1.49.3 waren beide Folge desselben Umbaus (1.48.0) und beide still - kein
  Fehler beim Laden, der Verweis lief erst im Einsatz ins Leere. Der Abschnitt
  hält fest, was nach einer Aufteilung in `references/` zu prüfen ist: Anker auf
  Dateiform umstellen, relative Pfade um eine Ebene korrigieren, Beispiele beim
  Verdichten übernehmen statt neu formulieren. Dazu die vier Verweisarten für
  den Nachlauf und die erwartbaren Fehlalarme.

### 1.49.3

- **Die Aufteilung in `references/` hat Querverweise gebrochen.** Beim Verschieben
  in 1.48.0 sind Anker und relative Pfade stehen geblieben, wo sie standen. Zehn
  Verweise zeigten auf Abschnitte, die inzwischen in einer anderen Datei liegen
  (`#remote-wikis-read-only`, `#schreibregeln`, `#aufnahmefilter…`,
  `#ziel-wiki-bestimmen`, `#dichtegebot…`, `#handoff`), und die beiden `@`-Zeiger
  auf `compilation-guide.md` und `frontmatter-schemas.md` lösten aus
  `references/` heraus auf `references/references/…` auf - damit waren die zwei
  Dateien praktisch unauffindbar. Jetzt tragen alle Verweise den Dateinamen
  (`remote-wikis.md#…`, `../SKILL.md#…`). Dieselbe Stelle in `kanboard`
  (`task-inhalte.md` auf `#kimai-prefixing`) und der Verweis von
  `imap/references/find-fetch.md` auf den `mail-as-me`-Skill (`../` statt
  `../../`) sind mitkorrigiert.

### 1.49.2

- **`wiki`: `query` und `harvest` waren als Script-Aufruf dokumentiert.** Die
  Uebersicht in `SKILL.md` zeigte `python3 "$SKILL_DIR/scripts/wiki" query …` -
  diese Datei gibt es nicht, im Skill liegen nur `lint-wiki.py` und
  `audit-wiki.py`. Beide Subcommands fuehrt das Modell selbst aus. Wer dem
  Codeblock folgte, bekam `can't open file … : No such file or directory` und
  damit einen Fehler an der Stelle, an der der Skill eigentlich seinen
  haeufigsten Fall erklaert. Jetzt steht dort die Slash-Form plus der
  ausdrueckliche Hinweis, dass es fuer `query`/`harvest` kein Script gibt und
  der Ablauf in `references/subcommands.md` steht.

### 1.49.1

- **`whoami` wird nur noch auf ausdrücklichen Aufruf geladen.** Die Beschreibung
  nannte bisher Beispielsätze wie "welche Session bist du" oder "gib mir deine
  Adresse" und lud den Skill damit auch ungefragt. Das ist hier unerwünscht: der
  Skill beantwortet eine Frage, die man stellt, wenn man sie stellen will. Die
  Beispielsätze sind raus, stattdessen steht ausdrücklich drin, dass nur `/whoami`
  triggert.

### 1.49.0

- **Neuer Skill `whoami`** - gibt aus, welche Claude-Session hier läuft, und vor
  allem ihre **bridge-Session-ID**. Die ist die einzige stabile Adresse, unter der
  eine Session von einer anderen Maschine aus per `SendMessage` erreichbar ist,
  taucht aber weder in der `ListAgents`-Ausgabe noch in der `SendMessage`-Doku als
  Adressform auf. Anlass: beim Austausch zwischen zwei Sessions auf verschiedenen
  Maschinen ließ sich die Gegenstelle nicht sauber adressieren - der Anzeigenamen
  hatte sich innerhalb einer Stunde geändert, der Name, unter dem sich die Session
  selbst kannte, war von außen unbekannt, und die Ref aus der Auflistung galt nur
  dort. Am Ende wurde die einzige idle Zeile auf Verdacht angeschrieben; es hat
  funktioniert, war aber Glück und kein Verfahren.
- Die eigene Session wird über den **Prozessbaum** ab der eigenen PID aufgelöst,
  nicht über "die zuletzt geänderte Datei in `~/.claude/sessions/`". Bei mehreren
  gleichzeitig laufenden Sessions erwischt eine solche Heuristik gelegentlich die
  falsche - der Prozessbaum kann das nicht.
- `--id` gibt nur `bridge:session_...` aus (zum Kopieren), `--json` hängt den rohen
  Datensatz an. Ist die Session nicht gebridgt, sagt das Script das ausdrücklich,
  statt eine leere Adresse zu liefern. Die ID einer *fremden* Session kann der Skill
  nicht ermitteln, und benennt das - deren Datei liegt auf deren Maschine.
- **Versionszeilen vervollständigt.** `privatebin/privatebin` trug als einziges
  eigenes Skript keine, jetzt `# version 1.45.0` (sein Einführungsrelease).
  `mail-as-me/extract.py` benutzte `__version__ = "1.29.0"` statt der Kommentarform
  der übrigen Skripte; nirgends im Code referenziert, deshalb auf die einheitliche
  Form gebracht. Damit tragen alle 25 eigenen Skripte die Version, in der sie
  zuletzt angefasst wurden. Die sieben vendorisierten `humanizer-de`-Skripte bleiben
  bewusst ohne - dort gehört die azedo-Repo-Version nicht hinein.

### 1.48.1

- **`allowed-tools` für die sieben Referenz-Skills.** `tcsh`, `wp-cli`, `wp-nf`,
  `wp-pys`, `php-formatting`, `handoff` und `wie-bitte` bringen kein eigenes
  Script mit - sie sind Anleitungen. Sie deklarieren jetzt, was sie tatsächlich
  anfassen: meist nur `Bash`, bei `php-formatting` nur Lesen und Bearbeiten,
  bei `wie-bitte` gar nichts. Das schützt nicht gegen Absicht - ein Skill mit
  `Bash` kann ohnehin alles -, verhindert aber, dass ein Nachschlage-Skill
  nebenbei Dateien schreibt, und macht im Frontmatter sichtbar, womit man es zu
  tun hat.
- Bei den Skills mit eigenem Script bleibt das Feld bewusst leer: sie brauchen
  `Bash`, um ihr Script zu starten, und damit wäre die Einschränkung ohne
  Wirkung. `einfache-sprache` und `humanizer-de` behalten die Listen ihres
  Upstreams.

### 1.48.0

- **Die fünf größten SKILL.md sind aufgeteilt (Progressive Disclosure).** Eine
  SKILL.md wird beim Auslösen vollständig geladen - bei `imap`, `swaks`, `wiki`,
  `kanboard` und `tcsh` waren das zusammen 130 KB, obwohl der weitaus größte Teil
  reiner Nachschlagestoff ist: Subcommand-Referenzen, Optionslisten,
  Syntaxtabellen. Dieser Teil liegt jetzt in `references/`-Dateien daneben und
  wird nur gelesen, wenn er gebraucht wird. Zusammen 129.695 -> 63.405 Bytes,
  rund 16.600 Token, die bei einem gewöhnlichen Aufruf nicht mehr anfallen
  (wiki -73 %, kanboard -54 %, imap -52 %, tcsh -44 %, swaks -35 %).
- **Die Trennlinie ist Entscheidungsstoff gegen Nachschlagestoff.** Im Hauptteil
  bleibt, was gelesen werden muss, *bevor* gehandelt wird: bei `swaks` die
  vollständige Pflichtprüfung nach dem Versand, bei `imap` Batch- und
  Triage-Ablauf samt Regeldatei, bei `wiki` die Ziel-Auflösung und die
  Schreibregeln, bei `tcsh` Entscheidungsmatrix, Quoting-Regeln und die bekannten
  Fallen. Ausgelagert ist, was man erst zum Formulieren des konkreten Aufrufs
  braucht. `swaks` fällt deshalb am wenigsten ab - dort *ist* die Prüfregel die
  Substanz.
- **`kanboard`: die Sicherheitsregeln stehen jetzt gebündelt im Hauptteil.**
  Vorher verteilten sie sich auf die Blöcke der einzelnen Subcommands - also
  genau dorthin, was nach der Auslagerung nicht mehr zwingend gelesen wird.
  Betroffen sind die drei, bei denen ein Fehlgriff wehtut: `close-task` gegen
  `move-task --column erledigt`, die `--force`-Semantik von `remove-task` und
  `remove-project --force`.
- Verifiziert: keine einzige Textzeile und keine Überschrift ist beim Umbau
  verlorengegangen, alle 48 kanboard-Subcommands bleiben dokumentiert. Bei `tcsh`
  sind die Abschnitte neu durchnummeriert (vorher blieben nach der Auslagerung
  die Nummern 1, 5, 6 stehen); in `wiki/SKILL.md` zeigt ein Verweis auf die
  Remote-Wikis jetzt auf die ausgelagerte Datei statt auf einen Anker, den es
  nicht mehr gibt.

### 1.47.0

- **Skill-Descriptions auf ihre Aufgabe zurückgeschnitten.** Die Description ist
  der einzige Text, der dauerhaft im Kontext steht - sie entscheidet nur, *ob*
  ein Skill geladen wird. Alles, was erst *danach* gebraucht wird, gehört in den
  Body. Aus zwölf Descriptions sind deshalb Implementierungsdetails
  (Krypto-Verfahren, API-Hostnames, Kernbefehle, stdlib-only, unterstützte
  Betriebssysteme), Config-Pfade und mehrfach umformulierte Trigger-Sätze
  entfernt worden: `imap`, `jira`, `wiki`, `privatebin`, `pushover`, `telegram`,
  `mail-as-me`, `swaks`, `google-search-console`, `einfache-sprache`, `lit`,
  `image-optimize`. Summe über alle Skills 15.527 -> 12.449 Bytes, rund 770
  Token weniger pro Request.
- **Verwechselbare Paare grenzen sich jetzt gegenseitig ab.** Wo zwei Skills
  dieselben Wörter benutzten, nennt jede Description den Nachbarn beim Namen:
  `pushover` (nur ausgehend) gegen `telegram` (kann auf eine Antwort warten),
  `mail-as-me` (formulieren, immer zuerst) gegen `swaks` (versenden),
  `google-search-console` (Weg zur Website) gegen `google-analytics` (Verhalten
  auf der Website), `wp-cli` (Basis) gegen die Spezial-Skills daneben. Auslöser
  war die Beobachtung, dass eine Mail direkt in `swaks` getextet den Stil des
  Empfängers spiegelt - genau das, was die Engine-Regel in `mail-as-me`
  verhindern soll.
- **`swos` und `ripgrep` haben erstmals Frontmatter.** Beide hatten keinen
  YAML-Block; Name und Beschreibung wurden aus der ersten Überschrift
  abgeleitet, steuerbar war daran nichts. `swos` lädt sich jetzt nur bei
  eindeutiger SwOS-Identität von selbst (SwOS, SwOS-Lite, CSS106/326/610,
  RB260) und ausdrücklich *nicht* bei den mehrdeutigen Nachbarbegriffen
  MikroTik, Switch, VLAN, PoE - die meinen genauso oft RouterOS.
- **`ripgrep`: neuer Abschnitt „Verfügbarkeit prüfen".** `rg` gehört auf FreeBSD
  nicht zum Basissystem. Der Skill prüft jetzt erst `which rg`, fragt auf
  Systemen ohne `rg` nach, bevor ein Paket nachinstalliert wird, und weicht bis
  dahin auf `grep` aus - mit einer Übersetzungstabelle für die gängigen
  Optionen. Bisher stand dort nur „use it instead of grep", was auf einem Host
  ohne `rg` ins Leere lief.
- **Die `trigger:`-Arrays sind aufgelöst.** Vier Skills (`wp-cli`, `wp-nf`,
  `wp-pys`, `tcsh`) führten im Frontmatter eine Liste von Auslöse-Phrasen.
  Claude Code liest das Feld nicht - es ist kein Teil der Spezifikation, die
  Phrasen kamen also nirgends an. Sichtbar wurde der Schaden an `wp-cli`: 129
  Bytes Description, während 16 brauchbare Phrasen im toten Feld lagen. Die
  verwertbaren sind in die jeweilige Description gewandert, die Arrays sind
  weg. `wp-cli` und `wp-pys` sind dadurch bewusst *länger* geworden - dafür
  greifen sie überhaupt.
- **Kunden-Projekt-Keys aus dem Arbeitsbaum entfernt.** In `jira/` und
  `kanboard/` standen echte Jira-Projekt-Keys und Vorgangs-IDs in Beispielen,
  Hilfetexten und der Beispiel-Config - 49 Stellen in sieben Dateien, entgegen
  der eigenen Regel für dieses öffentliche Repo. Ersetzt durch sprechende
  Platzhalter (PROJ für die DC-Instanz, OPS/SUPPORT/WEB für die Cloud-Instanz),
  sodass das Instanz-Routing im Beispiel erkennbar bleibt. Zwei
  Changelog-Sätze, die eine Vorgangs-ID als Beleg trugen, sind umformuliert
  statt ersetzt. **Die Historie bleibt öffentlich einsehbar** - das hier
  verhindert nur, dass es weiter wächst.

### 1.46.1

- `imap quote` zerlegt den `References`-Header jetzt auch an Kommas. Nach
  RFC 5322 ist das Feld eine reine Folge von Message-IDs mit Whitespace
  dazwischen; manche Mailclients setzen trotzdem Kommas. Das bisherige
  `.split()` liess `<a>,<b>` als ein Token stehen, und das Komma wanderte
  unbemerkt in den `References`-Header der Antwort.
- Folge des Fehlers war nicht sichtbar: der Versand quittiert normal, erst beim
  Empfaenger haengt die Antwort nicht mehr am Thread. Aufgefallen beim Antworten
  auf eine Mail von einem Mobilclient, dessen Header ein Komma enthielt.
- `SKILL.md` weist `references` und `reply.references` nun ausdruecklich als
  normalisiert aus - der Wert kann unveraendert in den Header, ohne dass die
  aufrufende Seite ihn noch einmal saeubern muss.

### 1.46.0

- **Neuer Skill `wie-bitte`** - erklaert die zuletzt gegebene Antwort noch einmal,
  in Einfacher Sprache. Anlass: eine Antwort, die nicht angekommen ist, wird auf
  Nachfrage meist nur laenger, nicht verstaendlicher - dieselben Fachbegriffe,
  dieselbe Satzform, ein Absatz mehr.
- Reiner Referenz-Skill (nur SKILL.md, kein Script). Fester Aufbau in drei
  Teilen: ein Satz Kontext, die Aussage, die Folge fuer den Nutzer; hoechstens
  acht Saetze.
- Sprachregeln auf Stufe B1 des Skills `einfache-sprache` (Satzlaenge,
  Nominalstil, Passiv), aber **ohne** dessen Messapparat: keine Kennwerte, keine
  Linter, keine Befundliste. Bei Texten unter ~10 Saetzen sind die Kennwerte
  laut `einfache-sprache` ohnehin nicht belastbar.
- Fachbegriffe bleiben stehen und bekommen einen Halbsatz Erklaerung, statt
  ersetzt zu werden - sonst laesst sich spaeter nicht mehr danach fragen oder
  suchen.
- `disable-model-invocation: true`: nur ueber `/wie-bitte`. Ohne das griffe der
  Skill bei Saetzen wie "das versteht kein Mensch", die zu `einfache-sprache`
  gehoeren.
- Gilt immer der **letzten eigenen Antwort**, nie einem mitgeschickten Text; ein
  Argument benennt nur die Stelle, die nicht getragen hat.
- Angelehnt an `wait-what` aus `mattpocock/skills` (MIT), siehe
  `wie-bitte/LICENSE` und den Abschnitt "Herkunft & Lizenz" in der SKILL.md.

### 1.45.0

- **Neuer Skill `privatebin`** - teilt Text, Logausschnitte, Configs und ganze
  Dateien als Ende-zu-Ende-verschluesselte Paste und gibt den Link zurueck.
  Anlass: grosse oder sensible Inhalte landeten bisher als Klartext-Block im
  Chat, im Ticket oder in einer Mail, wo sie dauerhaft liegen bleiben und sich
  nicht zurueckholen lassen. Ein Paste-Link laeuft von selbst ab.
- Vier Kommandos: `create` (Text aus `--text`/`--file`/stdin, Datei per
  `--attach`), `read` (entschluesselt eigene wie fremde Paste-Links, holt
  Anhaenge mit `--save-attachment`), `delete` und `history`.
- Pro Aufruf steuerbar: `--expire`, `--burn`, `--password`, `--discussion`,
  `--format` (plaintext/markdown/syntaxhighlighting), `--instance`.
- Die Verschluesselung passiert **lokal** im Skill (PrivateBin-Format v2:
  AES-256-GCM, PBKDF2-HMAC-SHA256, raw deflate, Base58-Schluessel im
  URL-Fragment). Der Server bekommt nur Chiffrat zu sehen, der Schluessel
  verlaesst den Rechner nie ueber HTTP. Einzige Nicht-stdlib-Abhaengigkeit ist
  `cryptography`.
- **Lokale History** (`~/.claude/privatebin-pastes.log`, Modus 0600, letzte 25
  Eintraege): ohne sie gibt es das Delete-Token nur ein einziges Mal, in der
  Antwort auf das Anlegen - eine Paste waere danach bis zum Ablauf
  unwiderruflich. Sie haelt darum die volle URL samt Schluessel und das Token;
  `--no-history` schaltet das fuer einzelne Pastes ab, `delete` raeumt den
  Eintrag selbst weg.
- Das Rate-Limit der Instanz (typisch 10 s zwischen zwei Pastes derselben IP)
  wird einmal selbsttaetig abgewartet und der Versuch wiederholt, statt den
  Aufrufer scheitern zu lassen.
- Instanz-URL und optionale Basic-Auth-Zugangsdaten kommen aus
  `~/.claude/privatebin.json` (Vorlage `privatebin.json.example`); mehrere
  Instanzen sind moeglich, `read` waehlt sie anhand der uebergebenen URL.
- **`google-analytics`, `google-search-console`, `privatebin`:** einheitlicher
  Hinweis, wenn `cryptography` fehlt. Bisher stand dort pauschal
  `pip install --user cryptography` - das geht auf FreeBSD am Port vorbei und
  scheitert bei Homebrew-Python an der externally-managed-Sperre (PEP 668), also
  genau auf den beiden Plattformen, auf denen die Skills laufen. Jetzt nennt die
  Meldung den Weg der laufenden Plattform samt passender Python-Version.

### 1.44.13

- **`imap`: neuer Befehl `append <datei.eml>`** - legt eine lokale `.eml` in
  einen Ordner, Default die Sonderrolle `sent`. Das ist der fehlende Gegenpart
  zum Versand: `swaks` spricht SMTP und sonst nichts, es gibt **keine** Kopie in
  "Gesendet". Die einzige Spur war bisher die Bcc-Kopie im Posteingang - wer die
  Mail spaeter sucht, sucht im falschen Ordner und findet nichts.
- Abgelegt wird **die Datei, die versendet wurde**, nicht ein zweiter Bau: bei
  jedem Lauf entstehen Message-ID und `Date` neu, ein Nachbau waere eine andere
  Mail.
- **Wiederholbar:** liegt dieselbe Message-ID schon im Zielordner, schreibt
  `append` nichts und meldet `duplicate: true`. Ein zwischen Versand und Ablage
  abgebrochener Lauf laesst sich also einfach wiederholen, ohne einen zweiten
  Eintrag zu erzeugen (`--allow-duplicate` hebt das auf).
- Default-Flag ist `\Seen` - eine selbst versendete Mail ist nicht ungelesen und
  soll im Ordner nicht wie eingegangene Post aussehen. Weiter: `--flags`,
  `--date`, `--dry-run`, und ein Vorab-Check auf `From`/`To`, damit nicht die
  Body-Datei statt der fertigen `.eml` im Postfach landet. Der Zielordner wird
  nicht angelegt.
- `Account.append()` nennt jetzt die vergebene UID (APPENDUID, RFC 4315) im
  Ergebnis - der einzige Beleg, unter dem sich die Kopie spaeter wiederfindet.
  Das gilt auch fuer die kontouebergreifenden Kopien, die dieselbe Methode nutzen.
- **`swaks`, `mail-as-me`:** die Ablage nach dem Versand steht jetzt als Schritt
  im Ablauf, mit dem Hinweis, sie **nach** dem erfolgreichen Versand zu machen -
  eine Kopie in "Gesendet" zu einer abgewiesenen Mail ist eine Falschaussage im
  Postfach, und zwar die unauffaelligste Sorte.
- **`swaks`:** der Beispiel-`smtp_url` im Kommentarblock von `build_mail.py`
  trug eine echte Adresse und ist jetzt ein Platzhalter.

### 1.44.12

- **`swaks`: `--verify` prueft die fertige `.eml`, bevor sie an swaks geht.**
  Geprueft werden Pruefsumme (`--expect-sha256`), Text- und HTML-Part, Markup im
  HTML-Part und ein woertlicher Marker aus dem freigegebenen Entwurf
  (`--expect-marker`, gegen den **dekodierten** Text-Part - ein `grep` auf die
  rohe `.eml` scheitert an der quoted-printable-Kodierung). Exit != 0 heisst:
  nicht senden.
- **Anlass waren zwei Faelle mit demselben blinden Fleck.** Eine parallel
  laufende Session ueberschrieb eine fertig gebaute `.eml` unter dem festen Pfad
  `.tmp/reply/mail.eml`; versendet wurde daraufhin fremder Inhalt unter korrektem
  Betreff und korrektem Empfaenger. Und ein zweites Mal ging dieselbe Textdatei
  an `--text-file` **und** `--html-file`, worauf die Mail beim Empfaenger in einer
  einzigen Zeile ankam. Beide Male quittierte swaks mit `250 Ok` - der
  Rueckgabewert bezieht sich auf die uebertragenen Bytes, nicht auf die gebauten
  und nicht auf ihre Lesbarkeit.
- **`--html-file` ist jetzt optional**: fehlt es, baut `build_mail.py` den
  HTML-Part aus dem Text (Leerzeilen werden `<p>`, Umbrueche `<br>`). Zeigt es auf
  dieselbe Datei wie `--text-file` oder enthaelt die Datei kein einziges Tag,
  warnt der Helper auf stderr und wandelt ebenfalls um, statt rohen Text als
  HTML durchzureichen.
- **`--sha-file`** schreibt die Pruefsumme der gebauten DATA in eine Datei; sie
  steht zusaetzlich auf stderr. Von dort geht sie an `--verify --expect-sha256`.
- **`swaks`, `mail-as-me`: Versand-Dateien in ein eigenes Verzeichnis pro
  Versand** (`mktemp -d` unter `.tmp/`) statt in feste Pfade. Der feste Pfad war
  der Kollisionspunkt; der gemeinsame `.tmp/` bleibt fuer Artefakte, die
  absichtlich sessionuebergreifend liegen bleiben.
- **Erfolgsmeldung praezisiert:** "versendet" braucht Queue-ID, uebertragene
  Datei mit sha256 und Groesse, die Envelope-Empfaenger inklusive Bcc und die
  Fundstelle der Kopie. swaks legt **nichts** in "Gesendet" ab - einzige Spur ist
  die Bcc-Kopie im Posteingang, und wer das nicht dazusagt, schickt den Nutzer
  spaeter in den falschen Ordner.

### 1.44.11

- **`wiki`: Der Lint-Check „Datum in Ueberschrift" erkennt jetzt auch die deutsche
  Schreibweise (`15.08.2026`).** Bisher matchte nur ISO (`2026-08-15`), womit
  Ueberschriften wie „Rollout-Stand (15.08.2026)" unbeanstandet durchliefen - der
  Check meldete also genau die Haelfte der Faelle und wirkte dabei vollstaendig.
  Das deutsche Muster verlangt ein vierstelliges Jahr, damit Versions- und
  Abschnittsnummern (`8.2.33`) nicht als Datum gelesen werden.

### 1.44.10

- **`kimai`: `log` setzt Slots nur noch auf das Viertelstunden-Raster.** `begin`
  wird auf die naechste Viertelstunde aufgerundet (`:00`, `:15`, `:30`, `:45`) -
  auch ein explizit gesetztes `--begin`. Bisher uebernahm der Auto-Anker das Ende
  des Vorgaengers unveraendert; ein einziger schiefer Eintrag (Ende 15:48) schob
  damit den gesamten restlichen Tag auf krumme Minuten (15:48, 16:03, 16:18 …).
  Ein verschobenes `--begin` wird auf stderr gemeldet, nie stillschweigend.
- **Overlap-Guard greift nur noch im Automatikfall.** Mit `--begin` ist eine
  Ueberlappung jetzt erlaubt und wird gebucht: wer die Startzeit selbst setzt,
  platziert den Eintrag bewusst, und parallele Arbeit am selben Tag ist ein
  realer Fall. Ohne `--begin` bricht der Befehl bei einer Kollision weiterhin ab
  (deckt auch den Race zwischen parallelen Sessions).
- Neue Hilfsfunktion `ceil_quarter()`; Sekunden und Mikrosekunden fallen dabei
  weg. Bereits ausgerichtete Zeiten bleiben unveraendert.

### 1.44.9

- **`wiki`: TIEF punktet nur noch zusammen mit dem Befund.** Gegenstueck zu
  1.44.7: dort meldete ein Befund ohne Aussage, hier verschob ein Signal die
  Rangfolge, ohne je sichtbar zu werden. `struct_pts` lief unabhaengig vom
  Befund und trug bis zu 5,2 Punkte bei.
- **Wie tot das Signal ist, zeigt die Messung ueber alle 205 Artikel des
  azedo-Wikis:** die h3-Schwelle steht bei 15, das wikiweite Maximum bei 13
  (Median 0); die H4-Schwelle bei 5, waehrend im **ganzen Wiki genau ein** H4
  existiert. Kein einziger Artikel loest den Befund aus. Zudem folgt h3 im
  Wesentlichen der Laenge (h3=13 bei 459 Zeilen, h3=0 bei kurzen Artikeln) --
  gemessen wird also, was LANG schon misst.
- Wirkung: die Menge der auffaelligen Artikel bleibt bei 24, aber **17 davon
  verlieren Punkte** und die Rangfolge aendert sich an fuenf Stellen.
  `wp-brute-force-scan-defense` faellt von Platz 11 auf 14 -- es hatte 3,2 Punkte
  aus acht H3 bezogen, ohne dass das irgendwo stand.
- **Nicht** entfernt und **nicht** an den Schwellen gedreht: die Evidenz stammt
  aus einem Infra-Wiki mit flacher Konvention. Ein Projekt-Wiki kann anders
  aussehen, und die Kopplung kommt ohne diese Annahme aus -- dort greift TIEF
  unveraendert weiter.

### 1.44.8

- **`wiki`: der Default ohne Praefix wird abgeleitet statt fest verdrahtet.**
  `/wiki <subcommand>` ohne Wiki-Namen zielte laut SKILL.md immer auf `azedo`.
  Dieser Name ist genau in dem Projekt richtig, in dem er gesetzt wurde, und in
  jedem anderen falsch: in einem Projekt mit `wiki/cris/` lief `/wiki audit`
  gegen ein Wiki, das es dort weder lokal noch als Remote gibt.
- **Neue Regel (Schritt 1):** `wiki/` auflisten. Genau ein lokales Wiki → das ist
  der Default; mehrere → Namen nennen und nachfragen; keins → auf `init`
  hinweisen. Der Name richtet sich damit nach dem Projekt, nicht nach dem Skill.
- Fuer Schritt 3c aendert sich nichts: ein **ausdruecklich genanntes** Wiki, das
  es nicht gibt, bleibt ein Abbruch mit Hinweis. Abgeleitet wird nur der
  weggelassene Name, nie ein falsch geschriebener.
- Nebenbei die Formulierung „Default-Wiki" im `lint`-Abschnitt entfernt, die
  denselben festen Namen ein zweites Mal behauptet hat.

### 1.44.7

- **`wiki`: DOMINANT ist kein eigenstaendiger Ausloeser mehr — fuer keinen Typ.**
  1.44.6 hatte den Befund bei `type: procedure` an einen zweiten Grund gekoppelt.
  Die Gegenprobe ueber alle 205 Artikel des azedo-Wikis zeigte, dass der Typ nie
  die eigentliche Trennlinie war, sondern die Laenge: von den zehn Artikeln, die
  die Rohbedingung ohne LANG oder HISTORIE erfuellen, liegt der laengste bei
  **62 %** seiner Typ-Schwelle. DOMINANT war dort also kein einziges Mal aus
  eigener Kraft ein echter Befund. Die Procedures fielen nur zuerst als Gruppe
  auf, weil ihre Schwelle mit 271 Zeilen am hoechsten liegt.
- **Neue Regel:** `dom_counts = is_long or is_historic`, ohne Typ-Sonderfall. Ein
  Schwerpunkt ist fuer sich kein Mangel; er erklaert bei einem ohnehin zu langen
  oder historienlastigen Artikel, *wo* der Ballast sitzt. Der Code wird dadurch
  kuerzer als in 1.44.6, nicht laenger.
- **Nicht** an den Schwellen gedreht (30 % Anteil, 80 Zeilen): das verschoebe die
  Fehlalarm-Grenze, ohne das Prinzip zu treffen — bei sechs Abschnitten ist ein
  30-%-Block schlicht Arithmetik.
- Wirkung im azedo-Wiki: 26 -> 24 auffaellige Artikel (`zoidberg-azedo-at` 83
  Zeilen, `openvpn-seiersberg` 93 Zeilen). Kein Artikel kam hinzu, kein Score
  verschob sich.

### 1.44.6

- **`wiki`: `audit` meldet DOMINANT bei Procedures nur noch mit zweitem Grund.**
  Der Befund („ein Abschnitt frisst den Grossteil der Datei") traf bisher jeden
  Entity-Typ gleich. Bei einer `procedure` ist der Schritte-Block aber die
  Bauform und nicht der Mangel: fuenf corris-Procedures mit 104-141 Zeilen
  belegten die Audit-Liste allein deswegen - gegen eine Laengen-Schwelle von 250,
  ohne LANG, HISTORIE oder PROZEDURAL.
- **Nachgerechnet statt geschaetzt:** An `changemaker-voucher-monitoring`
  durchgespielt lag aller kuerzbare Ballast (Fallzahlen, Einzelfall-Beispiel,
  Messwerte) *ausserhalb* des Ablaufs. Nach dem Umbau stieg der Anteil von 51 auf
  52 Prozent und der Score von 15,4 auf 15,7 - der Artikel wurde besser und im
  Audit schlechter. Den Score zu senken ginge nur durchs Zerlegen der Anleitung.
- **Neue Regel:** Bei `type: procedure` zaehlen Befund *und* Punkte nur, wenn
  zusaetzlich LANG oder HISTORIE zutrifft. Eine wirklich aufgeblaehte Procedure
  bleibt damit sichtbar, die kompakte Anleitung verschwindet aus der Liste. Im
  azedo-Wiki faellt die Zahl der auffaelligen Artikel von 34 auf 26; alle acht
  entfallenen waren reine DOMINANT-Faelle. Kein Artikel kam hinzu.

### 1.44.5

- **`imap`: Das Batch-Beispiel fuehrte in eine Berechtigungssperre.** Als
  kanonische Form stand dort `echo '[…]' | … batch -`. In Agent-Umgebungen mit
  Berechtigungspruefung greift die Freigabe fuer den Skill aber nur, wenn der
  Aufruf am **Anfang** des Befehls steht -- eine Pipe, ein Heredoc oder ein
  verkettetes `&&` davor laesst die Regel ins Leere laufen. Wer der Doku folgte,
  lief also zuverlaessig in eine Ablehnung, deren Meldung nach einem
  Skill-Fehler aussieht statt nach einer Berechtigungsfrage.
- **Jetzt zwei Schritte:** Aktionsliste als Datei nach `.tmp/`, dann der
  `batch`-Aufruf als eigenstaendiger Befehl darauf. Mit der Begruendung
  daneben, sonst wird die kuerzere Pipe beim naechsten Bearbeiten wieder
  eingebaut.
- **`--dry-run` gehoert jetzt in den Triage-Ablauf.** Schritt 6 war „nach
  Freigabe: ein `batch`-Aufruf". Der Probelauf zeigt, wohin die Sonderrollen
  aufloesen und welche UID in welchem Ordner getroffen wird -- weil UIDs
  ordner-lokal sind, ist das die letzte Gelegenheit, eine falsch adressierte
  Aktion zu bemerken.

### 1.44.4

- **`wiki`: `refactor` hat einen zweiten Durchgang auf Satzebene.** Der
  Subcommand verschob bisher nur Abschnitte. Ein Artikel kann danach
  strukturell fertig sein und trotzdem ein Fuenftel zu lang bleiben -- die
  Fuelle steckt dann in den Saetzen, nicht im Aufbau. Wer nur den ersten
  Durchgang macht, verteilt sie bloss auf mehr Dateien.
- **Fuenf mechanisch erkennbare Muster, mit Vorher/Nachher im Vorschlag.**
  Dieselbe Aussage dreimal (Behauptung, Umkehrung, Handlungsanweisung),
  Fremdcode als Beweis fuer einen Satz, Erzaehlrahmen vor dem Inhalt, ein
  Hinweis der doppelt im selben Artikel steht, und Quellen, die einen Vorfall
  nacherzaehlen statt ihn zu belegen. Der Vorschlag zeigt die Ersetzung am
  konkreten Satz, damit sie freigegeben oder abgelehnt werden kann.
- **Mit angesagter Grenze.** Gekuerzt wird der Weg zur Aussage, nie die Aussage;
  Behauptung, Folge und Beleg bleiben. Und der Durchgang raeumt keinen
  `LANG`-Befund ab -- realistisch sind 10-20 % der Zeilen. Das steht jetzt im
  Skill, damit nicht weiter gekuerzt wird, bis die Zahl stimmt.

### 1.44.3

- **`wiki`: `audit` wertet „Session" nur noch mit Datum als Historie-Marke.**
  Das Muster suchte Logbuch-Zeilen der Form „Session 2026-08-09:", traf aber
  jedes blosse Vorkommen des Wortes. In einem Infra-Wiki ist „Session" jedoch
  Fachvokabular -- SSH-Session, ephemere Console-Session, haengende Session.
  `daemon-neustart-in-jails` kam so auf 20 Marker, von denen 17 der Gegenstand
  des Artikels selbst waren; ein Artikel ueber Sessions war damit dauerhaft
  falsch geflaggt und der Befund nicht abstellbar.

### 1.44.2

- **`wiki`: neuer Subcommand `harvest` -- der Aufnahmefilter wird sichtbar.**
  „Gibt es relevante Erkenntnisse fuers Wiki" und „aktualisiere das Wiki" sind
  die haeufigsten Einstiege und hatten bis jetzt keinen eigenen Subcommand; sie
  landeten in `compile`, das fuer Quellen aus `raw/` gedacht ist und nichts
  filtert. `harvest` sammelt Kandidaten, schickt jeden durch den Aufnahmefilter
  und legt eine Tabelle vor -- geschrieben wird erst nach Freigabe.
- **Die verworfenen Kandidaten stehen mit Grund in der Vorlage.** Das ist der
  eigentliche Zweck: ohne sie ist nicht erkennbar, ob etwas geprueft und
  aussortiert oder schlicht uebersehen wurde. Ein Filter, dessen Ausschuss
  niemand sieht, ist kein Filter.
- **`lint` warnt bei Datumsangaben in Ueberschriften.** Eine Ueberschrift
  benennt einen Gegenstand, kein Ereignis; „Umbau <Datum>" oder „Stand <Datum>"
  markiert eine mitgeschriebene Sitzung, und solche Abschnitte wachsen monoton,
  weil die naechste Sitzung den naechsten anlegt statt den alten zu ersetzen.
  Im azedo-Wiki schlaegt die Regel derzeit 49-mal an. Datumsangaben im
  Fliesstext bleiben unbehelligt, Code-Bloecke sind ausgenommen.
- Die Meldung zitiert die **Rohzeile**, nicht die code-bereinigte: `strip_code()`
  haette `datei.php` aus der Ueberschrift geschnitten und die Warnung unlesbar
  gemacht.

### 1.44.1

- **`wiki`: Schreibregeln für jedes Schreiben ins Wiki -- Aufnahmefilter und
  Dichtegebot.** Der `compilation-guide` regelte bisher Struktur (Entity-Typen,
  Links, Index) und Herkunft (source-first), aber weder was aufnahmewürdig ist
  noch wie dicht geschrieben wird. Damit lautete die Vorgabe faktisch „nimm auf,
  was in der Quelle steht" -- und bei einer Session-Erkenntnis ist das alles.
- **Aufnahmefilter, vier Fragen, alle müssen Ja sein:** gilt es in drei Monaten
  noch, kostet es jemanden Zeit der es nicht weiss, lässt es sich *nicht* in
  einer halben Minute am Gegenstand selbst ablesen, steht es nicht schon in einem
  anderen Artikel. Bewusst gegenstandsneutral formuliert, weil der Skill auch
  Code- und Doku-Wikis bedient: „Gegenstand" statt „System", Beispiele aus beiden
  Welten.
- **Dichtegebot: ein Befund ist Behauptung, Folge und Beleg.** Der Weg zur
  Erkenntnis gehört nicht dazu. Registermarker wie „Aufgefallen ist…",
  „Sichtbar wurde…", „Ausschlaggebend war…" leiten eine Erzählung ein und sind
  als Prüfliste aufgenommen; Messwerte und Herleitung gehören unter `## Quellen`,
  Aufzählungen werden Liste oder Tabelle. Gilt ausdrücklich auch für `log.md` --
  ein Eintrag ist ein Zeiger, nicht die Zusammenfassung der Sitzung.
- **Kein Datum in einer Überschrift.** Wer „Umbau <Datum>" oder „Stand <Datum>"
  als Überschrift braucht, schreibt ein Logbuch statt eines Artikels. Im
  azedo-Wiki traf das Muster auf über zwanzig Stellen zu; im Artikel, der den
  Anlass gab, auf fünf Überschriften.
- Dazu zwei Regeln gegen die häufigste Ursache aufgeblähter Artikel:
  **aktualisieren heisst ersetzen** (die Vorfassung hält die Versionsverwaltung,
  sie gehört nicht danebengestellt) und **ein Befund an genau eine Stelle** --
  die Entscheidung Gegenstand oder eigenes Verfahren fällt beim Schreiben, sonst
  muss sie später per `refactor` nachgeholt werden.

### 1.44.0

- **`wiki`: neues Script `audit-wiki.py` und die Subcommands `audit` und
  `refactor`.** Anlass war die Service-Entity `mail-azedo-at` mit 899 Zeilen -- das
  Vierfache des p90 ihres Typs, mit 30 Codeblöcken und 39 Historie-Markern im
  Fliesstext. Solche Artikel wachsen unbemerkt, weil jede einzelne Ergänzung
  vernünftig aussieht; auffällig wird erst die Summe, und die sieht niemand beim
  Schreiben.
- **Der Massstab ist typrelativ, nicht absolut.** Eine feste Zeilengrenze wäre
  entweder für `access` (Median 29) oder für `procedure` (Median 135) falsch.
  `audit` rechnet deshalb je Entity-Typ ein p90 über das ganze Wiki und misst
  jeden Artikel daran; Untergrenzen je Typ fangen den Fall ab, dass in einem
  jungen Wiki alles kurz ist. Filter (`--type`, `--path`) verschieben die
  Baseline nicht -- sie wird immer über den vollen Bestand gerechnet.
- **Datierte Belege sind keine Historie.** Der Abschnitt `## Quellen` bleibt bei
  der Historie-Messung aussen vor, und `refactor` unterscheidet ausdrücklich
  „Zustand, der nicht mehr gilt" (streichen) von „zeitlose Begründung mit Datum
  als Beleg" (bleibt). Ohne diese Trennung würde ausgerechnet
  `freebsd-shell-pitfalls` mit seinen Verifikationsdaten zum Löschkandidaten.
- **Score-Skala nach dem ersten Umbau korrigiert.** Aus `mail-azedo-at` wanderten
  118 Zeilen in eine Procedure -- der Score bewegte sich um 0,1 Punkte nach
  **oben**. Zwei Konstruktionsfehler: die Umfangs-Punkte waren beim 3-fachen der
  Baseline gedeckelt, und über dem Deckel liegen genau die Artikel, an denen man
  arbeitet (4,5x und 3,9x gaben denselben Wert). Und die Historie-Dichte ist ein
  Verhältnis: wer historienarme Zeilen entfernt, treibt sie hoch. Der Umfang
  skaliert jetzt logarithmisch (ausgereizt erst beim 8-fachen), die Historie
  gewichtet Dichte und absolute Menge 60:40. Derselbe Umbau ergibt damit 68,3 →
  65,1. Die Rangfolge an der Spitze bleibt unverändert; im Mittelfeld rücken
  Artikel nach vorn, die viele Marker auf viel Text tragen, statt weniger auf
  wenig.
- **Fünfte Kategorie `→ TASK` in `refactor`.** Beim ersten echten Durchlauf
  (Service-Entity `mail-azedo-at`) liess sich ein Abschnitt in keine der vier
  Kategorien einordnen: eine Arbeitsliste von neun noch offenen Hosts. Das ist
  weder Ist-Zustand noch Historie noch Duplikat, sondern eine offene Aufgabe --
  sie gehört ins Ticketsystem und veraltet im Wiki still, weil niemand sie
  nachpflegt, wenn die Arbeit getan ist.
- `audit` liefert **Rohwerte statt nur einen Score** und ist bewusst von `lint`
  getrennt: der Linter meldet Fehler und liefert Exit 1, `audit` bewertet und
  liefert immer 0. Ein Audit-Befund ist ein Kandidat, kein Auftrag. `refactor`
  läuft pro Entity, nie im Batch, und schreibt erst nach Freigabe -- dann aber
  vollständig (Zielartikel, Wikilink, `index.md`, `log.md`, `lint`).

### 1.43.2

- **`mainwp`: Die SKILL.md nannte eine Ability, die es nicht gibt.**
  `update-plugins-v1` und `update-all-plugins-v1` zogen sich als Beispiel durch
  mehrere Abschnitte -- beide antworten mit `404 rest_ability_not_found`. Updates laufen
  über `run-updates-v1`, und dessen Parameter heißen anders als dokumentiert:
  `site_ids_or_domains` (Array aus IDs oder Domains), `types` und
  `specific_items`. Der Abschnitt heißt jetzt „Updates einspielen" und beschreibt
  auch die Antwort (`updated`/`errors`/`summary`, ab 200 Sites stattdessen
  `queued`/`job_id`/`status_url`).
- **Ein leeres Array bedeutet bei `run-updates-v1` „alle" -- und ein weggelassener
  Parameter ist ein leeres Array.** Der Aufruf ohne `--param` spielt damit alle
  verfügbaren Updates auf allen Sites ein. Dass der Wrapper das abfängt, stimmte
  ebenfalls nicht: er verlangt `--confirm` nur bei `destructive: true` oder wenn
  der Ability-Name eines von fünf Verben enthält (`delete`, `remove`,
  `disconnect`, `deactivate`, `suspend`). Updates erfüllen weder das eine noch das
  andere und laufen ungebremst durch. Beides steht jetzt dort, wo die
  Update-Befehle stehen, und der Sicherheitsabschnitt nennt die Bedingung, statt
  einen Schutz zu behaupten, den es nicht gibt.
- Das Beispiel `--param status=active` nannte einen Enum-Wert, den
  `list-sites-v1` nicht kennt (zulässig sind `any`, `connected`, `disconnected`,
  `suspended`, `available_update`). Korrigiert auf `connected`, mit dem Hinweis,
  dass die API ungültige Enum-Werte immerhin selbst mit `400
  ability_invalid_input` abweist -- ein falscher Ability-Name dagegen erst beim
  Aufruf auffällt.

### 1.43.1

- **`wp-cli`: Bei Multisites liest WordPress etliche Optionen aus `wp_sitemeta`, nicht
  aus `wp_options`.** Betroffen sind unter anderem `auto_update_plugins`,
  `auto_update_core_major` und `auto_update_core_minor`. `wp option get` liefert dort
  trotzdem einen Wert -- der Aufruf schlägt nicht fehl, er antwortet falsch. Beide
  Ebenen können gleichzeitig existieren und sich widersprechen; bei einer Erhebung
  über mehrere Installationen wurde deshalb zweimal der falsche Zustand berichtet und
  eine Änderung landete auf der wirkungslosen Ebene. Abschnitt 6 hat jetzt die Regel
  samt Gegenprobe (`wp config get MULTISITE`, dann
  `wp network meta get|update 1 <option>`), der Options-Abschnitt verweist darauf.
- **`mainwp`: `list-sites-v1` liefert keine Versionen.** Zurück kommen nur `id`, `url`,
  `name`, `status` und `client_id` -- `wp_version` und `php_version` gibt es
  ausschließlich über `get-site-v1`, also einen Aufruf je Site. Der dortige Parameter
  heißt `site_id_or_domain`, nicht `site_id`; die SKILL.md nannte den falschen Namen.
  Neu dokumentiert: die Felder beider Abilities und ein Muster für die Erhebung über
  alle Sites (`xargs -P 6`, Antworten in getrennte Dateien, weil paralleles Schreiben
  in eine Datei das mehrzeilige JSON vermischt).
- **`mainwp`: Abilities nur über den Wrapper aufrufen.** Bei einem direkten Request an
  die Abilities-API kommen die Query-Parameter nicht an. Die Paginierung läuft dann
  still über dieselbe Default-Seite und liefert Dubletten statt der nächsten Seite --
  ohne Fehlermeldung, die Ausgabe sieht plausibel aus.

### 1.43.0

- **`image-optimize`: `analyze` meldete ohne GraphicsMagick die JFIF-Density statt
  der Auflösung.** Der Fallback las die Maße aus `file(1)`, und dessen Ausgabe nennt
  bei JFIF-JPEGs `density 96x96` vor der echten Größe -- eine Regex über das erste
  Zahlenpaar greift also daneben. Betroffen war genau der Wert, an dem die
  Entscheidung „muss skaliert werden?" hängt: mit 96x96 sieht jedes Bild klein genug
  aus, ein `resize` täte stillschweigend nichts, und es gab keinen Hinweis auf das
  fehlende Werkzeug.
- Maße kommen jetzt aus `gm identify`/`magick identify` und sonst aus einem eigenen
  Header-Parser (stdlib `struct`) für PNG, JPEG, GIF, WebP, BMP und TIFF; bei JPEG
  über den SOF-Marker statt über Fließtext. `file(1)` entfällt als Quelle. Gegen
  `gm` geprüft: 107 Dateien über alle Formate, keine Abweichung.
- `analyze` schreibt die verwendete Messquelle in die erste Zeile und meldet
  unbestimmbare Maße als Problem, statt sie als 0 durchzureichen. `web` bricht mit
  Exit-Code 1 ab, wenn ein Bild skaliert werden müsste, aber kein Bildwandler da ist
  -- vorher lief die Pipeline scheinbar erfolgreich durch und ließ das zu große Bild
  liegen.
- **Neu: `convert`-Subcommand** für Formatwechsel (`--to jpg|png|webp|gif|tiff`).
  Bei JPEG als Ziel wird Transparenz auf einen Hintergrund gelegt (`--background`,
  Default weiß), sonst kommt der transparente Bereich schwarz heraus. Schutz gegen
  Datenverlust: Quelle == Ziel und vorhandene Zieldateien werden übersprungen
  (`--force` überschreibt), das Original bleibt liegen (`--remove-source` entfernt es).
  Zielen zwei Quellen auf denselben Namen (`foto.png` und `foto.tif` auf `foto.jpg`),
  ist das ein Fehler statt eines Überschreibens -- auch mit `--force`, das
  vorhandenen Dateien gilt und nicht der eigenen Ausgabe des Laufs.
- JPEGs werden von `optimize` und `web` progressiv geschrieben, `--baseline` schaltet
  zurück. Bei Fotos in Webgröße spart das nochmals Bytes; `jpegoptim` ersetzt eine
  Datei ohnehin nur, wenn das Ergebnis kleiner ist.
- Resize und Convert akzeptieren ImageMagick 7 als Ersatz für GraphicsMagick --
  angesprochen wird dabei `magick`, nie das abgekündigte `convert`.
- `check_tool()` prüft über `shutil.which()` statt einen `--version`-Aufruf zu starten;
  die Werkzeugsuche läuft einmal statt einmal pro Bild.

### 1.42.4

- **`imap`: `quote --format html` verlor den Nullabstand der Outlook-Absaetze.**
  Outlook setzt jede Zeile -- und jede Tabellenzelle -- als eigenes
  `<p class="MsoNormal">` und holt den fehlenden Abstand aus einer Regel im
  `<head>` (`p.MsoNormal { margin:0cm }`). Die faellt mit dem Stylesheet weg, das
  beim Entschlacken bewusst entfernt wird; ohne sie greift die Browser-Vorgabe
  `margin: 1em 0`, also vor und nach jeder Zeile eine Leerzeile. Bei einer
  zitierten Tabelle stand damit zwischen je zwei Zellen ein voller Absatzabstand.
- `inline_mso_margins()` traegt den Wert jetzt inline nach, und zwar nur an
  Elementen mit einer `Mso*`-Klasse -- fremde Stylesheets kommen nicht zurueck,
  ersetzt wird allein die eine Regel, auf die Outlook sich verlaesst. Ein
  vorhandenes `style` bleibt erhalten und gewinnt, weil `margin:0` davorgesetzt
  wird. Mails, die ihre Abstaende ohnehin inline mitbringen, bleiben unberuehrt.

### 1.42.3

- **`imap`: das Zusammenziehen von Leerzeilen lief still ins Leere.** An drei Stellen
  stand `re.sub(r"\n{3,}", "\n\n", …)`, also „hoechstens eine Leerzeile" -- der
  Ausdruck trifft aber nichts, solange der Body noch CRLF fuehrt: in
  `\r\n\r\n\r\n` steht zwischen den Umbruechen jeweils ein `\r`. Vereinheitlicht
  wurden die Zeilenenden erst spaeter in `quote_text`, da war das Kollabieren
  laengst vorbei. Beides liegt jetzt in einer gemeinsamen Funktion
  `collapse_blank_lines()`, Normalisierung zuerst.
- Unauffaellig war das, weil `unflow()` die Zeilenenden selbst vereinheitlicht: bei
  `format=flowed`-Mails -- Thunderbird und damit alles selbst Geschriebene -- stimmte
  das Ergebnis. Nur bei nicht-flowed-Sendern (Outlook) blieben die doppelten
  Leerzeilen stehen, am deutlichsten beim Zitieren einer Tabelle: deren leere Zellen
  ergeben im `text/plain`-Teil je eine Leerzeile, der Zitatblock riss dort auseinander.
  Betrifft `quote` ebenso wie `read` und `fetch`, die ueber dieselbe Textaufbereitung
  laufen.

### 1.42.2

- **`swaks`: ohne geladenen Versandweg nimmt swaks stillschweigend `localhost:25`.**
  Die einfachen Beispielblöcke (Grundbefehl, Freitext-Body, HTML, Anhänge) führten
  nach 1.42.0 kein `--server` mehr, wiesen aber auch nicht auf das nötige
  `eval "$ENV"` hin. Fehlt beides, meldet swaks nur
  `*** MX Routing not available: requires Net::DNS.  Using localhost as mail server`
  und sendet weiter — auf einem Host mit eigenem Postfix also unauthentifiziert über
  Port 25, mit genau der Relay-Beschränkung, die externe Empfänger abweist. Ein
  eigener Abschnitt „Einfache Sonderfälle" stellt das voran; der Hinweis zum
  fehlenden MX-Routing sagt jetzt, was daraus folgt, statt zu beruhigen.
- Ablaufschritt 7 nennt alle drei Prüfbedingungen (bisher nur zwei), Überschrift und
  Verweise auf „Ergebnis prüfen" vereinheitlicht, Frontmatter nachgezogen: der
  Versandweg kommt aus der muttrc, nicht mehr aus `swaks.json`.

### 1.42.1

- **`swaks`: abgelehnte einzelne Empfänger werden erkannt.** Die Prüfung aus 1.42.0
  (`rc=0` und `queued as`) meldet Erfolg, obwohl ein Teil der Empfänger nie erreicht
  wurde: stehen mehrere Adressen im Envelope und lehnt der Relay nur **eine** ab,
  läuft swaks trotzdem in die DATA-Phase, bekommt für die übrigen ein
  `250 … queued as` und endet mit **Exit-Code 0**. Nachgestellt mit einem
  simulierten Gegenüber (ein Empfänger angenommen, einer mit `454` abgelehnt).
  Dritte Bedingung ist deshalb, dass keine mit `*` markierte Antwortzeile im
  Protokoll steht — unverschlüsselt `<**`, in einer TLS-Sitzung `<~*`, beide
  treffbar mit `^<.\*`; im Erfolgsfall ist die Zeilenzahl null.
- Das ist genau der Fall hinter CR4519: der eigene Kopie-Empfänger wurde
  angenommen, der externe abgewiesen. Die Kopie landete im Postfach und sah aus wie
  ein erfolgreicher Versand — der Empfänger merkte den Ausfall, der Absender nicht.

### 1.42.0

- **`swaks`: Versand über den Submission-Port mit SMTP-Auth statt Port 25 ohne
  Anmeldung.** Der bisherige Weg trug nur, solange die Quell-IP im Relay
  privilegiert war (`mynetworks`). Von einer dynamischen Leitung aus nimmt der Relay
  Mail an eigene Domains weiter an, weist externe Empfänger aber mit
  `454 4.7.1 Relay access denied` ab — der Absender merkt davon nichts, der
  Empfänger schon. `build_mail.py --swaks-env` löst den Weg jetzt auf und gibt ihn
  als `SWAKS_OPT_*`-Variablen aus; `swaks` braucht danach weder `--server` noch
  Auth-Optionen, und das Passwort steht in der Prozessumgebung statt in der
  Kommandozeile, wo jedes `ps` es mitliest.
- **Zugangsdaten kommen aus der muttrc**, derselben Datei wie beim `imap`-Skill —
  weiterhin keine zweite Credential-Datei. Gelesen wird `set smtp_url`
  (`smtp://` = STARTTLS/587, `smtps://` = implizites TLS/465) und das Passwort in
  der Reihenfolge URL → `set smtp_pass` → `imap_pass` desselben Hosts. Backticks
  werden ausgewertet, ein Keystore statt Klartext ist also möglich. Nennt die URL
  einen Benutzer, findet sich aber kein Passwort, bricht der Aufruf ab, statt
  unauthentifiziert zu senden.
- **Ohne muttrc-`smtp_url` bleibt alles wie bisher**: `server` aus `swaks.json`,
  Port 25, ohne Auth. Der Fallback ist damit die Ausnahme und nicht mehr der
  Normalfall.
- **Das Sende-Ergebnis wird geprüft, nicht gelesen.** Die `&&`-Kette sicherte bisher
  nur den Bau der `.eml` ab; der Reject stand danach als eine Zeile unter dreißig im
  Protokoll. Der Ablauf schreibt die Ausgabe jetzt mit und prüft **Exit-Code und**
  `queued as` — beides, weil der Exit-Code allein den Fall „`@` bei `--data`
  vergessen" übersieht (swaks quittiert mit `250 Ok` und verschickt den Pfad als
  Body) und die Queue-ID allein nur zusammen mit `rc=0` etwas aussagt. Gemessene
  Codes: 23 bei Ablehnung auf `MAIL FROM`, 24 auf `RCPT TO`.
- **`--show-config` zeigt zusätzlich den ermittelten Versandweg** (Server, Port, TLS,
  Anmeldung, Herkunft) mit maskiertem Passwort. Zum Ausprobieren einer Route ohne
  Zustellung: `--quit-after RCPT`.

### 1.41.0

- **`imap`: neuer Subcommand `find` — Message-ID zu Konto, Ordner und UID auflösen.**
  Eine als Text oder Markdown einkopierte Mail nennt Ordner, Betreff und Message-ID,
  aber nie die UID — die vergibt der Server je Ordner. Bisher blieb dafür der Umweg
  über `folders` + `list` samt Handabgleich von Betreff und Datum, inklusive Raten,
  welches Konto mit dem Anzeigenamen aus dem Mailclient gemeint ist. `find -m <id>`
  sucht ordnerweise (INBOX zuerst, dann alphabetisch) und ohne `--account` über alle
  Konten; Ausgabe ist `<konto>/<ordner>/<uid>` plus Absender und Betreff zur
  Gegenprobe, im `--json` dieselben Felder wie bei `list`. Spitze Klammern sind
  optional, ein vorangestelltes `Message-ID:` wird abgeschnitten. `--all` sucht über
  den ersten Treffer hinaus weiter und findet damit auch Kopien in Archiv oder
  Zweitkonto.
- **Kein Treffer ist bei `find` ein Fehler (Exit-Code 1)**, anders als eine leere
  Inbox: gesucht wird nach einer bestimmten Mail, die es geben soll. Mit Exit-Code 0
  liefe eine Pipeline still mit fehlendem Zitat weiter.
- **`quote --message-id` als Alternative zur UID.** Konto, Ordner und UID kommen dann
  aus dem Treffer; `-a`/`-f` grenzen die Suche nur noch ein. Damit ist der häufigste
  Fehlgriff konstruktiv ausgeschlossen: UIDs sind **ordner-lokal**, `quote 207 -a
  <konto>` ohne `-f` zitiert INBOX/207 — die es meist gibt, nur ist es eine andere
  Mail, und der Aufruf läuft ohne Fehlermeldung durch. Die Beispiele in `SKILL.md`
  führen `-f` deshalb durchgängig mit, samt eigenem Eintrag unter Fallstricke.
- **`mail-as-me`: Betreff und Empfänger kommen aus `quote --json`**, nicht aus dem
  Auftrag und nicht abgeschrieben. `subject` bekommt ein `Re: ` vorangestellt (außer
  es trägt bereits `Re:`/`AW:`), Reply-All ist `from + to + cc` minus der eigenen
  Adressen aus `config.json.send`. Ein abgetippter Betreff verliert genau die Zeichen,
  an denen der Client den Thread erkennt; Empfänger aus dem Auftrag verlieren still
  den Mitleser im `Cc`. Das Snippet im Skill rechnet beides aus.
- **`mail-as-me`: Faktencheck ist ein eigener Ablaufschritt** (neu Schritt 3, vor dem
  Entwurf) statt einer Zeile in der Anti-Pattern-Liste fürs Formulieren. Geprüft wird,
  welche Tatsachenbehauptung und welche Machbarkeitszusage in die Mail soll und ob sie
  belegt ist — belegt heißt nachgesehen, nicht plausibel. Auslöser war ein Entwurf,
  der eine Datenübernahme zusagte, ohne dass geprüft war, ob im Quellsystem überhaupt
  Werte stehen (sie standen nicht). Ein Audit findet diese Klasse nicht: die Zusage
  liest sich sauber. Die Ausführungszeile hat dafür ein sechstes Feld, mit derselben
  Unterscheidung wie beim Quote (`keine Zusage` heißt, es gab nichts zu prüfen;
  `nicht gelaufen` heißt, es gab etwas und geprüft wurde nicht).

### 1.40.0

- **`imap`: neuer Subcommand `quote` — Zitatblock für eine Antwort.** Bisher entstand
  das Zitat einer Mail nur dann, wenn es im Einzelfall von Hand getippt wurde — mit
  dem Ergebnis, dass Attributionszeile, Präfixe und Umbruch bei jeder Antwort etwas
  anders aussahen. `quote <uid>` erzeugt den Block deterministisch: Attributionszeile
  `Am <dd.mm.yy> um <HH:MM> schrieb <Name>:` mit lokaler Zeitangabe, `> ` je Zeile,
  Leerzeilen als `>` allein, bereits zitierte Zeilen eine Ebene tiefer (`>> `), Umbruch
  bei `--width` Zeichen inklusive Zitatzeichen (Default 72, `0` schaltet ihn ab).
  Anhänge werden nicht zitiert, `BODY.PEEK` gilt unverändert.
- **`format=flowed` (RFC 3676) wird vor dem Umbruch aufgelöst.** Thunderbird und andere
  Clients brechen Absätze weich um; jede Fortsetzungszeile endet auf ein Leerzeichen.
  Wer diese Umbrüche für echt hält und den eigenen darauf setzt, erzeugt einen Sägezahn:
  aus einer 71 Zeichen langen Quellzeile wird bei Breite 70 eine volle Zeile plus ein
  einzelnes Restwort. `quote` führt die weichen Umbrüche daher zuerst zu Absätzen
  zusammen (inkl. `delsp`, Space-Stuffing und Zitatebene) und bricht danach neu um.
  Der Signatur-Trenner `-- ` endet ebenfalls auf ein Leerzeichen, ist laut RFC aber
  kein weicher Umbruch und bleibt stehen.
- **`--format html` übernimmt den HTML-Part der Originalmail** in einem
  `<blockquote type="cite">`, damit Formatierung, Links, Listen und die verschachtelten
  Zitate der Vorgeschichte erhalten bleiben. Genommen wird nur der Inhalt von `<body>`;
  `<head>`, Skripte und Stylesheets fallen weg. Ohne HTML-Part wird der Textkörper
  escaped und mit `<br>` nachgebaut.
- **`--json` liefert das Threading gleich mit.** Neben `attribution` und `quote` stehen
  die Kopfdaten der Originalmail und ein `reply`-Objekt mit fertigem `In-Reply-To` und
  `References` (bestehende Kette plus die `Message-ID` der Originalmail, RFC 5322 3.6.4).
  Ohne diese Header startet eine Antwort beim Empfänger einen neuen Thread statt am
  bestehenden zu hängen — das musste zuletzt nachträglich in die fertige `.eml` gepatcht
  werden. Message-IDs werden dabei bewusst nicht RFC-2047-dekodiert, sie sind Adressen
  und keine anzeigbaren Texte; die übrigen Kopffelder sind dekodiert und entfaltet,
  ein langer Betreff steht damit ohne Zeilenumbruch in einem Feld.
- **`swaks`/`build_mail.py`: Antworten korrekt zusammensetzen.** Neu sind
  `--quote-text-file` und `--quote-html-file` (Zitatblock **unter** Body und Signatur,
  Top-Posting) sowie `--in-reply-to` und `--references`. Bisher gab es für die
  Threading-Header keine Option; bei einer Antwort musste `In-Reply-To` zuletzt
  nachträglich per Script in die fertige `.eml` gepatcht werden. Ohne diese Header
  startet eine Antwort im Client des Empfängers einen neuen Thread — was beim Versand
  nicht auffällt, sondern erst beim Gegenüber, und dort nur als "die Antwort ist
  untergegangen".
- Der Quote geht in **beide** Parts. Fehlt die HTML-Fassung, wird sie aus dem Text
  escaped nachgebaut; `--quote-html-file` **ohne** `--quote-text-file` bricht ab, sonst
  hätte ein Part das Zitat und der andere nicht — je nachdem, welchen der Client
  anzeigt, fehlte dem Empfänger der Bezug. Eine angegebene, aber **leere** Quote-Datei
  bricht ebenfalls ab: sie entsteht, wenn `imap quote` fehlschlägt und die Ausgabe
  trotzdem umgeleitet wurde, und die Antwort ginge sonst still ohne Zitat raus.
- **`mail-as-me`: der `imap quote`-Aufruf ist bei jedem Reply Pflicht**, analog zum
  humanizer-de-Audit. Selbst getippte `> `-Präfixe zählen ausdrücklich nicht als
  erledigter Schritt. Die Ausführungszeile hat dafür ein fünftes Feld
  (`Quote: <konto>/<uid>` bzw. `kein Reply`), damit ein vergessener Aufruf sichtbar
  wird statt still durchzugehen; `kein Reply` und `nicht gelaufen` sind dabei zwei
  verschiedene Aussagen. Neuer Abschnitt zu Zitat-Position (Top-Posting), Threading
  und `Re:`-Präfix.

### 1.39.5

- **`image-optimize`: `resize --output` nimmt jetzt ein Zielverzeichnis.** Bisher war
  `--output` ausschließlich ein Dateipfad. Wer mehrere Bilder übergab und als Ziel ein
  Verzeichnis nannte, lief pro Datei in `gm convert: Unable to open file (<pfad>)` -
  das Script meldete davor aber brav "Resizing: ..." für jede Datei und endete mit
  Exit-Code 0. Es sah nach einem erfolgreichen Lauf aus, geschrieben wurde nichts.
  Aufgefallen beim Verkleinern von Produktbildern für eine Mail; der Workaround war
  eine Schleife mit je einem Aufruf und explizitem Zieldateinamen.
- Ein Pfad gilt als Verzeichnis, wenn er als solches existiert oder auf `/` endet; die
  Ergebnisse landen darin unter ihrem Originalnamen, ein fehlendes Verzeichnis wird
  angelegt. Ein Datei-`--output` mit mehr als einer Eingabedatei bricht jetzt mit
  Exit-Code 2 und klarer Meldung ab, statt die Bilder nacheinander auf denselben
  Namen zu schreiben - vorher hätte am Ende das letzte Bild dort gestanden.
- **Fehler von `gm` bestimmen jetzt den Exit-Code.** Fehlgeschlagene Dateien werden
  gezählt, am Ende steht die Zahl auf stderr und der Lauf endet mit 1. Damit heißt
  Exit 0 wieder, dass tatsächlich alles geschrieben wurde - die Voraussetzung dafür,
  den Aufruf in einem Script zu verketten. Vor jeder stderr-Meldung wird stdout
  geleert, damit die Zeilen in einem Logfile in der richtigen Reihenfolge stehen.
- Nicht geändert: ohne `--output` überschreibt `resize` weiterhin die Originale. Bei
  fremdem Bildmaterial ist das die heikle Variante, die SKILL.md rät jetzt an zwei
  Stellen zum Zielverzeichnis. Bilder, die ohnehin klein genug sind, werden wie bisher
  übersprungen und dabei nicht ins Zielverzeichnis kopiert; das steht jetzt in der
  Skip-Meldung. Der Subcommand `web` kennt kein `--output` und bleibt unverändert.

### 1.39.4

- **`swaks`: `--data` ohne `@` verschickt den Dateipfad als Body.** Die Schreibweise
  `--data <datei>` liest die Datei nicht, sondern nimmt den Pfad als Body-Text. Es
  gibt keine Fehlermeldung: swaks quittiert mit `250 Ok`, und zugestellt wird eine
  Mail ohne Betreff, ohne die gebauten Header, mit dem Dateinamen als einzigem
  Inhalt. Beim Empfänger sieht das nach Spam oder kompromittiertem Konto aus, und
  zurückholen lässt es sich nicht. Die SKILL.md nannte `--data @<datei>` bisher nur
  in den Beispielen, ohne den Fehlerfall zu benennen — er steht jetzt als eigener
  Hinweis bei den Multipart-Fallstricken, gleich neben dem verwandten Fall „leerer
  Body durch direktes Pipen".
- Dazu die Gegenprobe, die den Fehler nachträglich sichtbar macht: die `size=`-Angabe
  der Queue-ID im Maillog des Relays gegen die Größe der `.eml` halten. Ein paar
  hundert Bytes statt einiger KB heißt, das `@` hat gefehlt. Aufgefallen ist der
  Fehler genau so — vorher war am Verbose-Output nur die Zeile mit dem Dateinamen
  auffällig, und die geht zwischen den Base64-Blöcken einer korrekten Mail unter.

### 1.39.3

- **`lit`: `xattr -d com.apple.quarantine` war ungeschützt dokumentiert.** Bei einem
  Download per `curl` setzt macOS gar keine Quarantäne (nur `com.apple.provenance`),
  der Befehl bricht dort mit `No such xattr` und Exit-Code 1 ab. In einem Script mit
  `set -e` scheitert die Installation damit an der Stelle, an der alles in Ordnung
  ist. Beide Vorkommen (Binary und `libpdfium.dylib`) sind jetzt mit
  `2>/dev/null || true` abgesichert, dazu ein Satz, dass der Schritt nur nach einem
  Browser-Download nötig ist.
- **PATH-Hinweis steht jetzt vor dem ersten `lit`-Aufruf statt danach** — und nennt
  macOS. Bisher war nur FreeBSD erwähnt (`/etc/login.conf`), wo `~/bin` meist schon
  drinsteht. Auf macOS kommt der Default-PATH aus `path_helper` über `/etc/paths`
  und `/etc/paths.d/`, und weder `~/bin` noch `~/.local/bin` steht dort. Folge: nach
  einer vollständig korrekten Installation scheiterte ausgerechnet der Vorabcheck
  `command -v lit` aus dem Kopf der SKILL.md. Empfohlen wird `~/.zshenv` statt
  `.zshrc`, weil letzteres nur interaktive Shells liest — `zsh -c …`, cron, launchd
  und `ssh host '…'` sähen den Eintrag sonst nicht.
- **pdfium-Wheel: PyPI ist unabhängig von den `python-v*`-Release-Tags.** Zu 2.13.0
  führt das Repo nur `node-`, `wasm-` und `crates-`-Tags, das jüngste `python-v*` ist
  2.12.0 — wer die Tags als Bestandsliste liest, hält das Wheel für nicht vorhanden,
  obwohl es auf PyPI liegt. Das Snippet fragte schon immer die PyPI-API, jetzt steht
  auch der Grund dabei.
- Aufgefallen beim Handaufbau nach dieser Anleitung auf macOS 15 / Apple Silicon
  (`VER=2.13.0`, `PLAT=darwin-arm64`, `WHEELPLAT=macosx_11_0_arm64`); die
  Installation selbst lief durch.

### 1.39.2

- **`google-analytics`: echte Property-ID aus den Beispielen entfernt.** Die SKILL.md
  zeigte durchgehend `525022788` — eine reale Kunden-Property — und das Repo ist
  öffentlich. Zugriff gibt eine Property-ID niemandem, der Service Account entscheidet;
  preisgegeben war die Kundenbeziehung. Ersetzt durch `123123123`, in der SKILL.md wie im
  `--property`-Hilfetext des Scripts. Die Historie ist davon unberührt (die ID kam mit
  v1.10.0 herein) — bereinigt ist der aktuelle Stand.
- **`_find_sa_file()` prüft den Override.** Der Default-Pfad wurde per `os.path.exists()`
  geprüft, ein per `GA4_SERVICE_ACCOUNT` gesetzter Pfad dagegen ungeprüft
  zurückgegeben — bei Tippfehler in der Variablen endete derselbe Sachverhalt (Datei
  fehlt) statt in der Fehlermeldung in einem `FileNotFoundError`-Traceback aus
  `_load_sa()`. Jetzt bricht der Aufruf mit dem gemeinten Pfad in der Meldung ab, statt
  still auf den Default auszuweichen; ein stiller Fallback würde den Tippfehler
  maskieren und Abfragen gegen die falsche Property-Sammlung laufen lassen.

### 1.39.1

- **`google-analytics`: `--display-name` verträgt keine Bindestriche.** GA4 lässt im
  Anzeigenamen einer Custom Dimension nur Buchstaben, Ziffern, Unterstrich und Leerzeichen
  zu und quittiert alles andere mit `400 INVALID_ARGUMENT`. Im Deutschen ist der
  Bindestrich die naheliegende Schreibweise, der Fehler trifft also verlässlich beim ersten
  Versuch — beim Anlegen der Dimensionen für spendenservice war „Klick-Ziel" prompt der
  erste Aufruf. Das Beispiel in der SKILL.md zeigte genau diese ungültige Schreibweise vor.
- `create-custom-dimension` prüft den Wert jetzt vorab und bricht mit Hinweis auf die
  erlaubten Zeichen ab, statt in den API-Fehler zu laufen — dieselbe Linie wie beim
  Duplikatschutz. Die Prüfung läuft **vor** der Duplikat-Abfrage, ein ungültiger Name
  kostet damit keinen API-Aufruf. Geprüft wird auf bekannt-ungültige Zeichen statt gegen
  eine ASCII-Whitelist: Umlaute gehen durch, damit die Prüfung nichts ablehnt, was die API
  womöglich annimmt.
- **Widersprüchliche Rechte-Angabe bereinigt.** Die Setup-Passage verlangte pauschal
  *Betrachter*, während der mit 1.39.0 ergänzte Abschnitt für die schreibenden Subcommands
  *Bearbeiter* nennt. Beide Stellen sagen das jetzt gleich.
- Der Versionsstempel im Script stand noch auf `1.12.0` — mit 1.39.0 war die Datei
  geändert, der Header aber nicht mitgezogen worden. Jetzt wieder auf der Repo-Version.

### 1.39.0

- **`google-analytics`: Custom Dimensions anlegen und Datenaufbewahrung setzen.** Neue
  Subcommands `list-custom-dimensions`, `create-custom-dimension` und `data-retention`.
  Auslöser war ein Reporting, in dem die Event-Parameter eines Tracking-Plugins nicht
  auftauchten: Das Plugin füllt die GA4-Built-in-Dimensionen nicht, sondern hängt eigene
  Parameter an — und ohne registrierte Custom Dimension liefert die Data API dafür nur
  Event-Name und Anzahl. Die Parameter werden erhoben, sind aber nicht abfragbar.
- **Die Registrierung wirkt nicht rückwirkend.** Für alles vor der Anlage bleibt es bei
  `(not set)`; ein Backfill gibt es nicht. Das ist der Grund, den Schritt vorzuziehen, statt
  ihn an das Ende eines Auswertungsprojekts zu stellen — jeder Tag ohne Registrierung ist ein
  Tag ohne Detail. Im Skill steht es deshalb direkt beim Subcommand, nicht im Kleingedruckten.
- **Scope pro Subcommand.** `_get_access_token()` forderte fest `analytics.readonly` an;
  jetzt nimmt es den Scope als Parameter, und nur die beiden schreibenden Operationen
  verlangen `analytics.edit`. Der Token-Cache ist entsprechend pro Scope geführt statt global
  — sonst hätte ein readonly-Token einen edit-Aufruf mit `403` scheitern lassen, je nachdem
  welcher Aufruf zuerst kam. Dasselbe Muster nutzt `google-search-console` bereits.
- `create-custom-dimension` fragt vorab die vorhandenen Dimensionen ab und meldet „Bereits
  vorhanden", statt in den API-Fehler zu laufen. Beim Ausrollen desselben Sets über mehrere
  Properties ist ein Abbruch mitten in der Schleife teurer als die eine GET-Abfrage.
- Dokumentiert sind die Grenzen, die man sonst erst im fertigen Report bemerkt: 50
  event-scoped Dimensionen pro Property; nichts registrieren, wofür GA4 bereits eine
  Built-in-Dimension hat (Landing Page, Stunde, Wochentag, Monat, Kampagnen-/UTM-Felder),
  weil es nur das Limit belastet; Parameter mit hoher Kardinalität landen in `(other)`. Dazu
  die Aufbewahrung: GA4 steht standardmäßig auf **2 Monate**, womit Auswertungen unabhängig
  von allen Dimensionen zwei Monate zurückreichen — auch diese Umstellung wirkt nur vorwärts.

### 1.38.2

- **`ripgrep`: Capture-Group-Beispiel gegen die Argument-Substitution geschützt.**
  Das Beispiel `rg "(\w+)@(\w+)" -r "$2::$1"` meint rg-Capture-Groups, der
  Skill-Loader sieht darin aber Positionsparameter: bei `/ripgrep suche nach mustern`
  kam es als `-r "mustern::nach"` an — ein Beispiel, das etwas anderes zeigt als es
  soll. Ohne Argumente aufgerufen blieb es korrekt, deshalb fiel es nie auf.
  Geschrieben wird es jetzt `-r "${2}::${1}"`; die geschweifte Form ist in rg gültig
  und ohnehin die von der rg-Doku empfohlene, weil `$1x` sonst als Gruppenname `1x`
  gelesen wird.
- **Verhalten der Substitution ausgemessen** (Wegwerf-Skill mit drei Argumenten):
  `$0` ist das **erste** Argument, nicht der Programmname — die Zählung beginnt bei
  null. Nicht belegte Parameter bleiben stehen, ein Fehler zeigt sich also erst ab
  genügend Argumenten. `"$@"` und `$ARGUMENTS` verhalten sich erwartbar, und
  **geschweifte Klammern schützen**: `${1}` wird nicht ersetzt. Restliche Skills des
  Repos, die projektlokalen und die Fremd-Skills sind geprüft und sauber.

### 1.38.1

- **`lit`: Wrapper-Snippet ohne Positionsparameter.** Der Wrapper leitete sein
  Verzeichnis aus `dirname` des eigenen Scriptnamens ab. Beim Laden einer SKILL.md
  ersetzt der Skill-Loader aber die Positionsparameter `$0` bis `$9` durch die
  Aufrufargumente — aus `dirname "$0"` wurde im geladenen Skill `dirname "Bericht"`,
  also das erste Wort dessen, was der Nutzer beim Aufruf mitgegeben hat. Wer den
  Wrapper von dort kopierte, bekam kaputten Code; im Repo sah er korrekt aus.
  Aufgefallen beim ersten echten Aufruf des Skills mit Argument.
  - Der Wrapper setzt den Pfad jetzt fest auf `$HOME/bin`. Ein Absatz daneben nennt
    den Grund, damit die naheliegende `dirname`-Fassung nicht wieder eingebaut wird.
  - `"$@"` ist **nicht** betroffen und bleibt erhalten — nur einstellige
    Positionsparameter werden ersetzt. Gilt für jede SKILL.md, nicht nur für diese.

### 1.38.0

- **Neuer Skill `lit`: Dokumente nach Markdown mit liteparse.** `lit` ist ein
  Rust-CLI (Apache-2.0), das den Textlayer eines PDFs samt Struktur — Überschriften,
  Listen, Tabellen, Links — nach Markdown, Text oder JSON ausgibt. Kein Cloud-Dienst,
  keine ML-Modelle, Tesseract-OCR einkompiliert. Ein PDF mit intaktem Textlayer
  braucht Millisekunden.
  - Der Skill triggert **nicht** bei jeder PDF-Erwähnung, sondern nur auf
    ausdrückliche Umwandlung ("mach aus dem PDF eine MD-Datei", "wandle die Datei in
    Markdown um") oder `/lit`. Das gerenderte Lesen einer Seite bleibt damit
    unangetastet, und der Skill konkurriert nicht mit dem PDF-Skill der
    document-skills.
  - **Installation für FreeBSD, Linux und macOS** ist Teil des Skills. Auf FreeBSD
    gibt es weder Paket noch Port; dort läuft das Linux-Binary über den Linuxulator
    (`linux_base-rl9` genügt, Tesseract wird nicht gebraucht, weil einkompiliert).
    Auf Linux und macOS tut es auch `npm i -g @llamaindex/liteparse`.
  - Dokumentiert ist der Fallstrick, der beim Aufsetzen eine Stunde gekostet hat:
    `libpdfium` wird per `dlopen` nachgeladen, steht deshalb in keiner
    ELF-Abhängigkeit und liegt dem Release-Tarball nicht bei. Die verbreiteten Builds
    von `bblanchon/pdfium-binaries` passen **nicht** — ab Chromium-Zweig 7999 fehlt
    ihnen `FPDFText_GetCharCode`, der Aufruf scheitert dann beim Symbol-Lookup statt
    beim Laden. Die passende Bibliothek steckt im PyPI-Wheel derselben Version; ein
    Snippet im Skill holt sie ohne Hash-Pfad-Abtippen heraus.
  - Empfehlung `--no-ocr` als Default, belegt an einer bildlastigen Broschüre: ohne
    OCR saubere Überschriften-Struktur, mit OCR dieselbe Passage als Tabelle mit
    Aufzählungszeichen-Artefakten. `is-complex` ist als Entscheidungshilfe
    unbrauchbar — es meldete dort 14/14 Seiten OCR-bedürftig, obwohl `--no-ocr`
    vollständigen Text lieferte.
  - Weitere verifizierte Eigenheiten: `| head` löst einen SIGPIPE-Panic mit
    Fehler-Exit aus (in Scripts `-o <datei>` nehmen); der erste OCR-Lauf einer Sprache
    lädt die `traineddata` nach; Office-Formate brechen ohne LibreOffice hart ab.
  - Die Abschnitte zur Kontext-Disziplin (einmal in eine Datei parsen und dann diese
    durchsuchen statt je Suche neu zu extrahieren, `grep -C` statt grep-dann-sed,
    Screenshots nur als letztes Mittel) folgen dem Upstream-Skill von LlamaIndex.

### 1.37.3

- **`imap`: Subcommand `fetch` -- mehrere Mails mit einem Login.** Für schreibende
  Aktionen gab es `batch` (ein Login je Konto), für lesende nur `read <uid>` -- und das
  öffnet **pro Aufruf** eine eigene Verbindung samt Login. Beim Neuaufbau eines
  Schreibstil-Korpus waren 232 Mails aus einem `Sent`-Ordner zu holen; über `read` wären
  das 232 Logins in kurzer Folge gewesen, also genau die Login-Serie, vor der die SKILL.md
  bei `batch` warnt. Behelf war ein Wegwerf-Script, das die `Account`-Klasse aus dem Skill
  importiert -- der Skill selbst konnte es nicht.
  - `fetch --uids 1,2,3` oder `--uid-file <datei>` (`-` liest stdin; Kommas, Zeilenumbrüche
    und `#`-Kommentare erlaubt, Dubletten fallen weg). Ausgabe wie `read`, inklusive
    `--headers`, `--raw` und `--max-chars`.
  - Eine Session **und** ein FETCH je 50 UIDs: 120 Mails (15 MB) aus einem `Sent`-Ordner in
    0,6 s statt 120 Anmeldungen.
  - `-o <verzeichnis>` schreibt je UID eine Datei (`<uid>.eml` bei `--raw`, sonst
    `<uid>.txt`). Die Rohfassung kommt dabei **byte-genau** aus dem FETCH, nicht über die
    Textaufbereitung -- gegengeprüft gegen `RFC822.SIZE` des Servers.
  - **Vorhandene Dateien werden übersprungen**, nicht überschrieben und nicht
    durchnummeriert: der Dateiname ist die UID, ein zweiter Lauf meint dieselbe Mail. Ein
    abgebrochener Stapelabruf ist damit wiederholbar, ohne den Korpus mit Dubletten zu
    füllen (`--overwrite` erzwingt). Bewusst anders als `save-attachment`, wo der Name vom
    Absender kommt und `scan.pdf` jedes Mal etwas anderes meint.
  - Eine unbekannte UID bricht den Lauf nicht ab, sondern erscheint in `missing` -- bei
    einem Stapel ist eine zwischenzeitlich verschobene Mail der Normalfall.
  - `BODY.PEEK` gilt unverändert; am Server gegengeprüft (Mail vorher auf ungelesen
    gesetzt, nach dem `fetch` weiterhin ungelesen).
  - Intern: die Textausgabe von `read` liegt jetzt in `format_message()` und die
    Aufbereitung einer Rohnachricht in `Account.render()`, beides von `read` und `fetch`
    gemeinsam genutzt. `read` verhält sich unverändert.

### 1.37.2

- **`kanboard`: Subcommand `remove-task`.** Für Kommentare, Anhänge, Teilaufgaben und
  Task-Links gab es je ein `remove-*`, für den Task selbst nicht — ein doppelt angelegter
  Task musste per direktem JSON-RPC-Aufruf (`removeTask`) am Skill vorbei entfernt werden.
  - `remove-task <task_id>` löscht **nicht** sofort: ohne `--force` zeigt der Befehl nur
    Titel, Projekt und Spalte des getroffenen Tasks und bricht mit `success: false` und
    Exit-Code 1 ab. Diese Vorschau ist der Zweck der Zweistufigkeit — eine vertippte ID
    löscht sonst still den falschen Task, und anders als beim Schliessen gibt es kein
    Gegenstück zum Zurückholen. Gleiches Muster wie `remove-project` (1.36.2).
  - Abgegrenzt in der SKILL.md: Löschen ist die Ausnahme für Duplikate und Fehlanlagen,
    der Normalfall bleibt `move-task --column erledigt`.
- **`kanboard`/`kimai`: Config-Quelle korrekt beschrieben.** Beide SKILL.md nannten nur
  `.env` im Arbeitsverzeichnis bzw. die `*_ENV`-Variable — dass beide Skripte sonst auf
  `~/.env` zurückfallen, stand nirgends. Aufgefallen in einem Projekt ohne eigenes `.env`,
  in dem der Skill trotzdem lief. Der Fallback ist gewollt (eine Konfiguration für alle
  Projekte) und jetzt samt Reihenfolge dokumentiert.
  - Dabei ein **Unterschied im Verhalten** belegt, den beide Beschreibungen verdeckten:
    `kimai` prüft ein projektlokales `.env` zusätzlich auf seine eigenen Schlüssel und
    fällt sonst auf `~/.env` zurück; `kanboard` entscheidet allein nach Existenz der Datei
    und bricht bei einem fremden `.env` mit `KANBOARD_URL not set in <pfad>` ab. Beides
    gegengeprüft (Verzeichnis mit einem `.env`, das nur `DB_PASSWORD` führt: kimai
    antwortet, kanboard bricht ab). Nur dokumentiert, nicht angeglichen — die Angleichung
    wäre eine Verhaltensänderung und gehört in einen eigenen CR.

### 1.37.1

- **`imap`: Anhänge auflisten und herausschreiben** (`attachments`, `save-attachment`). Der
  Skill konnte Anhänge bisher nur *anzeigen* — zum Herausschreiben musste `read --raw` in ein
  ad-hoc Python-Snippet mit `email.message_from_file` und `walk()` gepipet werden. Für einen
  Fall, der bei jeder Mail mit Beleg wiederkehrt, war das ein handgeschriebener MIME-Parser zu
  viel.
  - `attachments <uid>` listet Index, Name, MIME-Typ und Grösse; `save-attachment <uid>`
    schreibt per `--name`, `--index` oder `--all`. Ohne `--output` landen die Dateien in
    `.tmp/` des **Arbeits**verzeichnisses, konsistent zu `kanboard download-file`.
  - **Rein lesend.** `BODY.PEEK` gilt unverändert, auch das Speichern setzt `\Seen` nicht.
    Ein zusätzlicher Roundtrip entsteht nicht: `BODY.PEEK[]` holt die Nachricht ohnehin
    vollständig, die Anhänge wurden bisher nur weggefiltert — dieselbe Argumentation wie bei
    `--headers`/`--raw` in 1.35.1. Dafür teilen sich `body()` und `attachments()` jetzt ein
    gemeinsames `peek_raw()`.
  - **Der Dateiname kommt vom Absender und darf nicht bestimmen, wohin geschrieben wird.**
    Dekodiert wird nach RFC 2231 (`filename*=utf-8''...`) und RFC 2047 (`=?utf-8?B?...?=`),
    danach fallen Pfadanteile und Steuerzeichen weg; ein Anhang `../../../.ssh/authorized_keys`
    wird als `authorized_keys` im Zielverzeichnis abgelegt. Der zusammengesetzte Pfad wird
    zusätzlich gegen das Zielverzeichnis gegengeprüft, statt einer einzelnen Funktion zu
    glauben. Namenlose Teile bekommen `anhang-<index>.<ext>` aus dem MIME-Typ, angehängte
    Mails (`message/rfc822`, ohne dekodierbare Nutzlast) werden als `.eml` geschrieben.
  - **Eine vorhandene Datei wird nie überschrieben** (`Rechnung-1.pdf`). Anhänge heissen
    reihenweise `scan.pdf` oder `image001.png` — stilles Überschreiben wäre hier der Normalfall.
  - **Inline-Teile sind standardmässig ausgeblendet**, sonst besteht die Liste einer normalen
    Geschäftsmail aus vier Signatur-Logos und einer Rechnung. Der Index zählt trotzdem über
    *alle* Teile, damit er stabil bleibt; die entstehenden Lücken erklärt die Ausgabe selbst.
    `--include-inline` zeigt sie. Ein ausdrücklich per `--name`/`--index` benannter Teil wird
    immer geliefert — der Filter gilt nur für `--all`.
  - `read --json` führt im Feld `attachments` jetzt zusätzlich `index`, `size` und `inline`,
    sodass eine bereits gelesene Mail für `save-attachment --index` nicht erneut aufgelistet
    werden muss. Die SKILL.md bekommt den Abschnitt „Anhaenge" samt Rezept Mail → Kanboard-Task
    (`attach-file` verlangt einen absoluten Pfad — den liefert `saved[].path`).
- **`imap`: `read --raw | head` hinterlässt kein `BrokenPipeError` mehr auf stderr.** Die
  Absicherung aus 1.35.1 fing nur den Fall, dass die Pipe *während* der Ausgabe bricht. Passt
  die Nachricht komplett in den Puffer — bei einer Mail von ~37 KB und einem 64-KB-Pipe-Puffer
  der Normalfall —, schreibt Python sie erst beim Interpreter-Exit, und der Fehler entsteht
  nach dem letzten `except`: Python meldet ihn dann als „Exception ignored" ungefiltert auf
  stderr. Behoben durch ein `finally` mit `sys.stdout.flush()`, das den Fehler dorthin holt,
  wo er fangbar ist; beendet wird über `os._exit`, weil der reguläre Exit den Puffer sonst ein
  zweites Mal auf die tote Pipe schreibt. Kosmetisch, aber irreführend: die Meldung sah nach
  einem Fehler des Skripts aus, obwohl ein früh beendetes `head` der Normalfall ist.

### 1.37.0

- **Neuer Skill `einfache-sprache`.** Gegenstueck zu `humanizer-de`: der eine nimmt einem Text
  die KI-Handschrift, der andere die Verstaendnishuerden. Ausgangspunkt ist der
  Wikipedia-Artikel „Einfache Sprache"; die inhaltliche Klammer sind DIN 8581-1 (2024-05,
  Einfache Sprache im Deutschen) und DIN ISO 24495-1 (2024-03, Grundsaetze verstaendlicher
  Sprache). Der Volltext beider Normen ist kostenpflichtig und wird nicht wiedergegeben - die
  Zielwerte des Skills sind eigene, aus der oeffentlich dokumentierten Praxis abgeleitete
  Korridore, und der Skill sagt das auch so.
  - **Drei Zielstufen** statt einer Vereinfachungs-Einstellung: `PLAIN` (Fachpublikum, senkt den
    Wortschatz bewusst *nicht* ab), `B1` (Standard), `A2` (Formulare, Merkblaetter). Jede Stufe
    bringt eigene Zielwerte fuer Satzlaenge, Nebensaetze, Passivanteil, Absatzlaenge und die
    Lesbarkeitsindizes mit. Fremdwoerter sind in `PLAIN` kein Befund: wer einem Admin
    `Zertifikat` durch `Sicherheits-Ausweis` ersetzt, macht den Text schlechter.
  - **Messung statt Gefuehl:** `readability_lint.py` rechnet Wiener Sachtextformel 1-4, LIX und
    Flesch in der deutschen Fassung nach Amstad, jeweils mit Ampel gegen die Stufe. Die
    Formeln messen Oberflaechenkomplexitaet, nicht Verstaendlichkeit - deshalb steht in
    `references/lesbarkeitsmasse.md` die Regel, den Text nie zu aendern, um einen Wert zu
    aendern.
  - **Drei Regel-Linter** liefern die Stellen, auf die kein Index zeigt: `sentence_lint.py`
    (Satzlaenge, Nebensatzdichte, Vorgangs- vs. Zustandspassiv, Konjunktiv, Genitivketten,
    Weite der Verbklammer, doppelte Verneinung), `lexicon_lint.py` (Nominalstil-Dichte,
    Funktionsverbgefuege, Amtsdeutsch, Fremdwoerter, lange Komposita, nicht eingefuehrte
    Abkuerzungen, gemischte Begriffsvarianten) und `structure_lint.py` (Absatzlaenge,
    Ueberschriften, im Fliesstext versteckte Aufzaehlungen, Anrede- und Datumskonsistenz).
    Ersatzvorschlaege stehen in `scripts/data/wortlisten.json`, damit Doku und Code nicht
    auseinanderlaufen.
  - `einfache_sprache_audit.py` fasst alles zusammen, sortiert die Befunde nach Hebelwirkung und
    kann mit `--vergleich <alt>` zwei Staende nebeneinanderstellen. Der Vergleich sagt
    ausdruecklich, was er *nicht* zeigt: ob beim Kuerzen eine Frist verloren ging.
  - **Inhaltstreue als Leitplanke.** Zahlen, Betraege, Fristen, Bedingungen und Rechtsfolgen
    bleiben unveraendert; Rechtsbegriffe werden erklaert statt ersetzt (`unverzueglich` heisst
    juristisch *ohne schuldhaftes Zoegern*, nicht *sofort* - genau solche Ersetzungen sind der
    Weg, wie eine Vereinfachung einen Text falsch macht). Passiv ohne im Text genannten
    Handelnden wird als offener Punkt gemeldet, nicht geraten.
  - **Abgegrenzt gegen Leichte Sprache** (A1, Netzwerk Leichte Sprache, DIN SPEC 33429:2025-03).
    Der Unterschied ist nicht die Satzlaenge, sondern die Pruefung durch eine Gruppe aus der
    Zielgruppe - das kann kein Werkzeug leisten. Verlangt jemand Leichte Sprache, sagt der Skill
    das, statt eine Annaeherung als Konformitaet auszugeben.

### 1.36.2

- **`kanboard`: Subcommand `remove-project`.** Projekte liessen sich anlegen, aber nicht
  loeschen — ein leer gebliebenes Projekt musste per direktem JSON-RPC-Aufruf entfernt werden,
  am Skill vorbei.
  - `remove-project --project <name|id>` ruft `removeProject`. Weil der Aufruf nicht umkehrbar
    ist und **alle** Tasks des Projekts mitnimmt, zaehlt der Befehl offene und geschlossene
    Tasks vorher (`getAllTasks` mit `status_id` 1 und 0) und bricht ab, solange welche
    vorhanden sind: `success: false` samt beider Zahlen, Exit-Code 1. Erst `--force` fuehrt
    aus. Ein leeres Projekt geht ohne Zusatzflag durch.
  - Im Erfolgsfall weist die Ausgabe darauf hin, dass `setup` faellig ist — `instance.json`
    kennt das Projekt sonst weiter und `--project <name>` liefe auf eine tote ID.
  - Der Versionskommentar im Script stand noch auf 1.33.0 und ist auf den Repo-Stand
    nachgezogen.

### 1.36.1

- **`handoff`: Kollision zwischen Task und lokalem Dokument fuehrt jetzt zur Rueckfrage.** 1.36.0
  liess bei aktivem CR immer den Task gewinnen und wies nur auf eine daneben liegende Datei hin.
  Das greift zu kurz: ein gepflegtes lokales Handoff-Dokument kann der bessere Ort bleiben, und
  ob es dort bleibt oder in den Task wandert, ist eine Entscheidung des Benutzers, keine des
  Skills.
  - Die Fallunterscheidung laeuft jetzt ueber zwei Merkmale (CR aktiv ja/nein, passendes lokales
    Dokument ja/nein) und ist als Matrix dargestellt. Neu ist Fall 2: **CR aktiv *und* Dokument
    vorhanden → fragen**, bevor geschrieben wird — lokal fortschreiben oder in den Task migrieren.
  - **Migrieren heisst verschieben, nicht kopieren.** Der geschriebene Stand wird per
    `get-handoff` zurueckgelesen und gegen die Datei geprueft, danach wird die Datei entfernt
    (unter Versionskontrolle per `git rm`, damit die Historie bleibt). Ohne diesen Schritt
    entstuenden genau die zwei auseinanderdriftenden Fassungen, die die Regel vermeiden soll.
  - Die uebrigen Faelle sind unveraendert, nur neu durchnummeriert (1 Task-Feld, 3 Dokument
    fortschreiben, 4 neue Datei); die Verweise in „Dateiname und Argument" und im
    Plugin-Fallback zeigen entsprechend nach.

### 1.36.0

- **`handoff`: Ablageort folgt jetzt einer Regel statt dem Zuruf.** Bisher war die lokale
  `.md`-Datei der Default und die Ablage im Handoff-Feld eines Tasks die Ausnahme, die der
  Benutzer eigens verlangen musste. In der Praxis war das die falsche Vorgabe: Gibt es zur
  Session einen klar umrissenen Task, ist der Task der Ort, an dem der naechste Bearbeiter
  zuerst nachsieht — die Datei daneben wird zur zweiten Fassung, die auseinanderdriftet.
  Ausloeser war eine Session, in der der Handoff erst lokal entstand und anschliessend von
  Hand in den Task verschoben werden musste.
  - Neuer Abschnitt „Ablageort bestimmen" mit drei Faellen, erster passender gewinnt:
    (1) aktiver CR-Kontext → Handoff-Feld des Tasks, ohne Rueckfrage, keine lokale Datei;
    (2) kein CR, aber ein thematisch passendes Handoff-Dokument liegt schon im Projekt →
    dieses fortschreiben statt ein zweites danebenzulegen; (3) weder noch → neue lokale
    Datei wie bisher.
  - **Mehrere aktive CRs** sind bewusst kein Automatismus: welcher Task der richtige ist,
    laesst sich nicht entscheiden → nachfragen, statt zu raten oder in alle zu schreiben.
  - Liegt bei aktivem CR zusaetzlich eine lokale Datei zum selben Thema, gewinnt weiterhin
    der Task — der Benutzer wird aber auf die Datei hingewiesen, damit nicht unbemerkt zwei
    Fassungen bestehen bleiben.
  - Eine ausdrueckliche Ansage des Benutzers schlaegt die Reihenfolge.
  - „Dateiname und Argument" gilt jetzt ausdruecklich nur fuer die lokale Ablage; beim
    Task-Feld dient das Argument allein als Fokusbeschreibung. Der Plugin-Fallback
    (`Method not found`) zeigt auf Fall 3 statt auf einen „Default", den es nicht mehr gibt.

### 1.35.1

- **`imap`: Rohheader und Rohnachricht in `read` (CR4471).** `read` lieferte einen festen Satz
  aufbereiteter Felder (`from`, `to`, `cc`, `subject`, `date`, `attachments`, `body`); alles andere
  fiel weg — insbesondere `Bcc`, die `Received`-Kette, `Authentication-Results`, `Return-Path`,
  `List-*`. Ausloeser war eine Umstellung des Mailversands auf den Pipe-Modus `-t`: zu pruefen war,
  ob der `Bcc`-Header in der zugestellten Mail stehen bleibt und die Adresse damit an den
  To-Empfaenger leakt. Mit dem Skill liess sich das nicht beantworten, die Pruefung lief ueber ein
  Wegwerf-Script mit `imaplib` und `BODY.PEEK[HEADER]`.
  - Neu `read --headers`: **alle** Header in Originalreihenfolge, Mehrfach-Header wie `Received`
    einzeln (sonst waere die Zustellkette nicht mehr lesbar). Zeilenfaltung wird aufgeloest,
    sonst bleibt der Wert unangetastet — bewusst **kein** RFC-2047-Decoding, weil bei einer
    Header-Analyse der Rohwert die Aussage ist. Im `--json` als Feld `headers`
    (Liste aus `[name, value]`).
  - Neu `read --raw`: komplette ungeparste Nachricht, die Wahl bei MIME-Problemen. In der
    Textausgabe ersetzt `--raw` die Aufbereitung.
  - **Kein** zusaetzlicher IMAP-Roundtrip: `BODY.PEEK[]` holte die vollstaendige Rohnachricht
    ohnehin, das Rueckgabe-Dict filterte sie nur weg. `BODY.PEEK` und damit der unangetastete
    Ungelesen-Status gelten unveraendert, ebenso bleibt der Befehl rein lesend.
  - `BrokenPipeError` wird abgefangen: `read --raw | head` ist der Normalfall und beendet sich
    jetzt still statt mit einem Traceback.

### 1.35.0

- **Kunden-, Personen- und Infrastrukturdaten aus dem public Repo entfernt (CR4461).** 1.34.7 hatte
  nur die Mailadressen erwischt; ein vollstaendiger Durchgang foerderte deutlich mehr zutage.
  - **Credentials:** `pushover/SKILL.md` fuehrte **zwei echte Pushover-User-Keys** im Klartext
    (Adressbuch-Beispiel und `recipients add`) — der eigene und der einer Kollegin. Beide gegen
    `~/.pushover-recipients` als produktiv verifiziert, ersetzt durch `uAAA…`/`uBBB…`. Die Keys
    stehen weiter in der Git-Historie und muessen in der Pushover-App neu ausgestellt werden; ein
    Doku-Fix allein reicht dafuer nicht.
  - **Personen:** Klarname und Login einer Kollegin (`kanboard/SKILL.md` -> `Karin Musterfrau`),
    der Alias einer Kollegin an 11 Stellen (`pushover`, `README.md`) -> `kollege`, Klarname eines
    Kunden-Accounts (`jira/SKILL.md` -> `Max Mustermann`), `imap_user` (`imap/SKILL.md` ->
    `<username>`), ein Vorname in `swaks`/`mail-as-me`. Bei den `pushover`-Trigger-Phrasen im
    Frontmatter bewusst ein Platzhalter-**Name** statt einer namenlosen Umschreibung: was das
    Triggering traegt, ist das Muster „push + Empfaenger + Nachricht", nicht die Zeichenkette.
  - **Kunden:** Jira-Instanzen und -Profile (Kunden-Hosts ->
    `jira.example.com`/`example.atlassian.net`, Profile -> `dc`/`cloud`), ein Kundenprojekt samt
    Domain, wwwuser und Jail-Pfad (`wp-nf`), Empfaenger-Beispiele (`mail-as-me`), ein Gateway
    (`swos`). Im `CHANGELOG.md` zusaetzlich die **Sicherheitsarchitektur** eines Kunden
    (SSO-Portal, MFA-Produkt) — inhaltlich heikler als der blosse Name.
  - **Eigene Infrastruktur:** DEV-Host, Jail-Name, Vhost-Pfade und Dateigruppe (`wp-sync-dev`),
    Dashboard-Host (`mainwp`), IMAP-Hosts (`imap`), Beispielserver (`wp-cli`), die beiden
    Whitelist-IPs (`wiki/SKILL.md`).
  - **Konkrete Vorgangs-IDs** (Issue-, Kommentar-, Attachment-IDs, eine Atlassian-accountId) durch
    formatgleiche Platzhalter ersetzt, damit die Beispiele die Syntax weiter zeigen.
  - Changelog-Eintraege ab 1.30 wurden **umformuliert** statt ersetzt — ein Suchen-und-Ersetzen
    haette Saetze wie „Ausloeser: <Kundenname> laeuft auf Cloud" unverstaendlich oder falsch gemacht.
    Aeltere Eintraege nur bei den harten Identifiern angefasst.
  - `CLAUDE.md`: neuer Abschnitt **„Das Repo ist public"** mit den fuenf verbotenen Kategorien, der
    Ersatzstrategie und zwei Pruef-Greps fuer vor dem Push.
- **`swaks`: Versand-Defaults kommen aus `.claude/swaks.json` (CR4461).** Der Skill hatte fuer
  Empfaenger, Absender und Server keine Config-Quelle — die Werte standen als Prosa in der
  `SKILL.md`, `build_mail.py` verlangte `--to`/`--from` als Pflichtargumente.
  - Neue Config mit `to`, `from`, `server`, `message_id_domain`; Aufloesung projektlokal
    `.claude/` **vor** global `~/.claude/`, also dieselbe Reihenfolge wie bei den Signaturen
    (`resolve_sig()` ist zu `resolve_claude_file()` verallgemeinert und wird von beiden genutzt).
  - `--to`/`--from` sind jetzt **optional**: Kommandozeile schlaegt Config. Fehlt beides, bricht
    der Helper mit einer Meldung ab, die Datei und Schluessel nennt — statt eine unadressierte
    Mail zu bauen.
  - `--show-config` gibt die aufgeloeste Config aus (vor argparse abgefangen, damit die Abfrage
    ohne `--subject`/`--text-file`/`--html-file` funktioniert). Daraus holt der Aufrufer den
    `server` fuer die swaks-Zeile, den der Helper selbst nicht braucht.
  - Die Message-ID-Domain war hartkodiert und kommt jetzt aus `message_id_domain`; ohne Eintrag
    faellt sie auf die Domain des Absenders zurueck. Bei abweichendem `--from` gewinnt weiterhin
    die Config — die Message-ID gehoert zum sendenden System, nicht zum From-Header.
  - `install.sh` meldet eine fehlende `~/.claude/swaks.json`, legt sie aber **nicht** an: eine mit
    `example.org` vorbelegte Config wuerde Mail an eine Platzhalter-Adresse zustellen statt
    hoerbar zu scheitern. Vorlage `swaks/swaks.json.example`.
- **`wetter`: Kontaktadresse im User-Agent aus Config oder Environment (CR4461).** Die Adresse war
  hartkodiert und ging bei **jedem** Aufruf an GeoSphere, die Warn-API und Nominatim. Jetzt
  `WETTER_CONTACT` (Vorrang) -> `contact` aus `~/.claude/wetter.json` -> Fallback ohne Kontakt.
  Bewusst **kein** Abbruch ohne Config: Nominatim verlangt nur eine identifizierende
  User-Agent-Zeile, die Kontaktadresse ist eine Empfehlung fuer nennenswertes Abrufvolumen — der
  Skill bleibt auf einem frischen Rechner voll funktionsfaehig. Die `SKILL.md` fragt einmalig
  danach (nur beim Geocoding per **Ortsname**, bei Koordinaten geht kein Request an Nominatim);
  eine Ablehnung wird als leerer `contact` festgehalten, damit die Frage nicht wiederkommt.
  Vorlage `wetter/wetter.json.example`.
- **`wp-sync-dev`: DEV-Umgebung kommt aus dem Infra-Wiki.** Die Prod-Seite war laengst
  parametrisiert (`<jailer>`, `<jailname>`, `<wwwuser>`, `<domain>`), die DEV-Seite hartkodiert.
  Jetzt symmetrisch ueber `<dev-host>`, `<dev-jail>` und `<dev-group>`, die per
  `/wiki query "DEV-Webhost"` aus der Server-Entity kommen — dort sind sie samt Jail-IP, Pfaden
  und Zugang ohnehin gepflegt, das Duplikat im Skill war reine Redundanz.
- **`jira`: Doku nennt keine Profilnamen mehr.** Die Profile heissen pro Rechner anders; ein
  Beispiel `-i cloud` waere gegen eine bestehende Config ins Leere gelaufen. Beispiele nutzen
  `-i <instanz>`, dazu der Hinweis, die vorhandenen Namen per `instances` aufzulisten statt sie
  aus der Doku zu raten. Bestehende `~/.claude/jira.json` bleiben unveraendert gueltig.

### 1.34.7

- **Echte Mailadressen aus der Doku entfernt.** `mail-as-me/SKILL.md` fuehrte die private Adresse
  des Repo-Eigentuemers achtmal im Klartext (Beispiel-`config.json` und swaks-Aufruf), der
  `CHANGELOG.md`-Eintrag 1.32.1 zweimal, `jira/SKILL.md` eine echte Kundenadresse in zwei
  Beispielbefehlen. Alle drei Stellen sind reine Doku-Beispiele: die Versand-Identitaet liest
  `mail-as-me` zur Laufzeit aus `config.json.send` des Profils, der Jira-Aufruf bekommt die Adresse
  als Argument mit. Ersetzt durch `ich@example.org` bzw. `vorname.nachname@example.org`; die
  Formulierungen drumherum kommen ohne Personenbezug aus.
- Der swaks-Default-Absender bleibt in `mail-as-me/SKILL.md` und im Changelog stehen — das ist der
  tatsaechliche swaks-Default, ein Platzhalter wuerde die Aussage falsch machen. `swaks/SKILL.md`
  nennt die eigene Adresse weiterhin als dokumentierten Default-Empfaenger: der Skill hat dafuer
  keine Config-Quelle (`build_mail.py` verlangt `--to`/`--from`), die Angabe steht nur in der Prosa.

### 1.34.6

- **`mail-as-me`: Absender und Bcc kommen aus dem Profil (CR4459).** Gesendet wird ueber
  `swaks`, und dessen Defaults sind die von Claude — eine Mail in der eigenen Stimme ging
  deshalb von `claude@azedo.at` raus, solange `--from` nicht bei jedem Versand haendisch
  mitgegeben wurde; dasselbe fuer die Bcc-Kopie an sich selbst. `config.json` traegt jetzt
  einen Block `send` mit `from` und `bcc` (beide optional: ohne `from` gilt der
  swaks-Default, ohne `bcc` geht keine Kopie raus, mehrere Adressen kommasepariert). Beim
  Versand eines Entwurfs aus `draft`/`rewrite` wird er ohne Rueckfrage angewendet — eine
  Vorgabe des Nutzers im Auftrag hat Vorrang. `from` geht an Header **und** Envelope, `bcc`
  **nur** in den Envelope-`--to` von swaks (`build_mail.py --bcc` setzt bewusst keinen
  Header; fehlt die Adresse im Envelope, kommt trotz `--bcc` nichts an). Das `setup`-Interview
  fragt die beiden Adressen mit ab, der swaks-Skill verweist bei mail-as-me-Entwuerfen auf
  den Profil-Block statt auf seine eigenen Defaults.

### 1.34.5

- **`kimai`: `import-hours` konfiguriert sich aus der Eingabedatei (CR4455).** Projekte, User und
  Stundensaetze standen hartcodiert in `cmd_import_hours` — und weil das Repo auf GitHub liegt,
  mussten die echten Projektnamen durch Platzhalter ersetzt werden. Da die Dict-Schluessel zugleich
  die JSON-Schluessel der Eingabedatei sind, zwang das die private Eingabedatei zu denselben
  Fantasienamen; die echten Namen brachen den Import mit "Unbekanntes Projekt" ab.
  Die Eingabedatei traegt jetzt `user`, `raten` (`extern`/`kimai`) und `projekte`
  (`id`, `activity_id`, optional `name`); der Skill kennt weder Projekte noch Raten noch
  Mitarbeiter. `user` darf ein Username sein (Aufloesung ueber `instance.json`) oder eine
  numerische ID. Fehlende Felder brechen mit einer benannten Meldung ab statt still einen
  fremden Stundensatz anzuwenden. **Breaking:** bestehende Eingabedateien brauchen die drei
  neuen Bloecke.

### 1.34.4

- **`wiki`: Lint ignoriert Code-Bereiche bei der Wikilink-Pruefung (CR4440).** Ein Shell-Beispiel
  mit POSIX-Zeichenklasse — `grep -E "class[[:space:]]+timthumb"` in `apache-fry` — wurde als
  toter Wikilink `[[:space:]]` gemeldet. Betroffen ist jede Zeichenklasse in einem Code-Block
  oder Inline-Code, also genau die Stellen, an denen Befehle wortgetreu dokumentiert werden
  sollen. `find_wikilinks()` entfernt jetzt vorher Code-Fences (``` und ~~~, auch unterminiert
  bis Dateiende) und Inline-Code; die Index-Pruefung nutzt dieselbe Regel, damit ein `[[slug]]`
  im Code-Beispiel des Index nicht als Index-Eintrag zaehlt. Links in Frontmatter und Fliesstext
  zaehlen unveraendert. Regressionslauf ueber das azedo-Wiki (139 Artikel): unveraendert sauber.

### 1.34.3

- **`jira`: Kommentare bearbeiten, @-Mentions im Body, Nutzersuche (CR4444).** Aufgefallen an einem
  Ticket, in dem eine Mention ueber ein Ad-hoc-Skript direkt gegen die REST API gesetzt werden
  musste, weil der Skill weder bestehende Kommentare aendern noch Erwaehnungen erzeugen konnte.
  - **`comment-edit <ISSUE> --id <commentId> --body ...`** ueberschreibt einen bestehenden
    Kommentar (`PUT issue/{key}/comment/{id}`, Cloud ADF / DC Plaintext, `--body -` liest stdin).
    Damit die id ohne `--json` auffindbar ist, steht sie jetzt in der Kopfzeile von `comments`:
    `[2026-07-27 22:50] MMuster (id 20001):`.
  - **`@[<schluessel>]` im Body wird zur echten Erwaehnung** — Cloud als ADF-`mention`-Knoten, DC
    als Wiki-Markup `[~username]`. Gilt fuer jeden geschriebenen Body (`comment`, `comment-edit`,
    `describe`, `transition --comment`); enthaelt ein Text keine `@[...]`, laeuft auch kein
    zusaetzlicher API-Call. Schluessel ist eine E-Mail (exakter Treffer auf `emailAddress`), eine
    accountId/ein Username (direkt uebernommen) oder ein Anzeigename.
  - **Mehrdeutigkeit bricht ab, statt zu raten.** Auf einer der Cloud-Instanzen liefert `@[Max Mustermann]`
    drei aktive Accounts gleichen Namens (nur einer mit sichtbarer E-Mail) — der Skill listet die
    Kandidaten mit accountId und E-Mail und schreibt nichts. Ein Schluessel ohne Treffer bricht
    ebenso ab; unaufgeloester `@[...]`-Text landet nie im Ticket. Umgekehrt gilt: verbirgt Cloud die
    E-Mail in der Antwort, matcht die Suche sie trotzdem — bleibt genau ein Kandidat, wird er
    genommen.
  - **`users --query <suchbegriff>`** schlaegt die noetigen Kennungen nach (Cloud
    `user/search?query=` -> accountId, DC `user/search?username=` -> Username), mit Anzeigename,
    E-Mail und Inaktiv-Markierung.
  - **Nicht-JSON-Antworten melden sich lesbar** statt mit `JSONDecodeError`-Traceback: liefert die
    Instanz auf 200 eine HTML-Login-/SSO-Seite (bei der DC-Instanz derzeit auf **allen**
    Endpoints, auch `myself` — abgelaufener PAT), nennt der Fehler Content-Type und Ziel-URL. Der
    DC-Pfad dieses Release ist daher nur gegen Cloud verifiziert.

### 1.34.2

- **`mail-as-me`: humanizer-de-Audit ist verbindlich, plus Ausfuehrungsnachweis (CR4439).**
  Schritt 4 von `draft`/`rewrite` war als "Self-Audit ... via humanizer-de" formuliert und
  liess sich als manueller Abgleich gegen die Anti-Pattern-Liste in `referenz.md` lesen. Genau
  das ist beim Entwurf an einen Kunden passiert: der Skill wurde nie aufgerufen, der Fehler fiel
  erst auf Nachfrage auf. Schritt 4 verlangt jetzt den **Aufruf** des Skills `humanizer-de`
  (Modus Sachlich, Zweig Nur Audit) und haelt fest, dass der manuelle Abgleich ihn nicht ersetzt.
  Umgekehrt gilt genauso: die Linter finden die inhaltliche Klasse nicht (Zeitkolorit im
  Einstieg, Abstraktum statt Sachverhalt, Nebenbefunde ohne Handlungsrelevanz, doppeltes
  Hedging), deshalb bleibt die `referenz.md`-Checkliste als zweiter Durchgang daneben stehen.
  - **Neuer Abschnitt "Ausfuehrungszeile".** Jeder gezeigte Entwurf beginnt mit einer Zeile
    ueber die tatsaechlich gelaufenen Schritte (Profil, Register + Herkunft, geladene Beispiele,
    humanizer-de-Modus + Ergebnis). Ein uebersprungener Schritt wird damit sofort sichtbar,
    statt unbemerkt zu bleiben. Nicht Gelaufenes wird ausgeschrieben (`humanizer-de: nicht
    gelaufen`), nicht weggelassen; die Zeile ist Arbeitsprotokoll und geht nicht mit der Mail
    raus.
  - **Verworfen:** ein PreToolUse-Hook, der `swaks` blockt, wenn kein humanizer-de-Lauf
    stattfand. Er traefe auch reine Dateiversendungen ohne Textentwurf.

### 1.34.1

- **`imap`: persoenliche Triage-Regeln aus `~/.claude/imap-triage.md`.** Wie eine Inbox
  einzuordnen ist, ist Praeferenz und keine Skill-Logik: welche Absender Rauschen sind, was einen
  Push wert ist, was ohne Rueckfrage weggeraeumt werden darf. Der Skill liest die Datei jetzt
  **vor** jeder Triage (Schritt 1 des Ablaufs); fehlt sie, gilt der Default unveraendert und es
  wird auch nicht nach ihr gefragt. Widerspricht sie einer Regel im Skill, gewinnt die Datei --
  ausser bei den Sicherheitszusagen des Skripts (`BODY.PEEK`, `delete` = Papierkorb, nie
  `expunge`).
  - **Autonomie-Ausnahme praezisiert:** Der Skill raeumt weiterhin nichts ohne Zustimmung auf.
    Einzige Ausnahme sind Kategorien, die die Regeldatei **namentlich** als automatisch erlaubt
    kennzeichnet -- das ist die stehende Freigabe des Nutzers, kein Freibrief fuer den ganzen
    Posteingang.
  - **Neuer Abschnitt "Alert-Mails gegenpruefen".** Monitoring- und Reminder-Mails beschreiben
    einen vergangenen Zustand; vor Meldung oder Push wird der Ist-Zustand geprueft
    (`nc -z <host> 22` beim sshd-Alert, `openssl s_client` beim Zertifikats-Reminder). Das aendert
    die Bewertung regelmaessig: ein "Wildcard laeuft morgen ab" ist harmlos, wenn der Host laengst
    ein Let's-Encrypt-Zertifikat ausliefert. Umgekehrt werden Alert-Paare erst nach einem
    Monitoring-Intervall bewertet -- monit schickt die Recovery typisch nach ~2 Minuten, vorher
    gilt ein Failed-Alert zu Unrecht als offener Befund.

### 1.34.0

- **Neuer Skill `imap`: Posteingang-Triage ueber mehrere Konten.** Gegenstueck zu `swaks` — der
  bestehende Skill versendet, dieser liest und raeumt auf. stdlib-only Python, kein Daemon, kein
  MCP-Server. Verifiziert gegen zwei Konten auf getrennten Servern: einmal Dovecot, einmal
  Cyrus IMAP 2.5.17.
  - **Zugangsdaten aus der muttrc**, keine zweite Credential-Datei. Ausgewertet wird eine
    Teilmenge der muttrc-Syntax: `set`, `account-hook`, `source` (auch `source "cmd |"`) und
    Backtick-Substitution — damit funktioniert auch `imap_pass=\`pass show ...\`` aus einem
    Keystore. Konten ohne vollstaendige Angaben werden uebersprungen statt geraten. Kontoname ist
    das erste Label des Hostnamens (`mail.example.at` -> `mail`).
  - **Lesend:** `accounts`, `folders` (Ordner, Separator, Sonderordner, Capabilities), `list`
    (Envelopes ohne Body, `--unseen`/`--since`/`-n`, ohne `--account` ueber alle Konten) und
    `read` (Textkoerper, HTML wird entschlackt). Gelesen wird durchgehend mit **`BODY.PEEK`**, der
    Ungelesen-Status bleibt also unangetastet.
  - **Schreibend:** `move`, `copy`, `spam`, `delete`, `seen`/`unseen`, `flag`/`unflag`, jeweils mit
    `--dry-run`. `delete` verschiebt in den Papierkorb und expunged **nie**. Als Ziel sind
    Sonderrollen (`junk`, `trash`, `archive`, `sent`, `drafts`) erlaubt, die per SPECIAL-USE beim
    Server aufgeloest werden; findet sich nichts, bricht der Aufruf ab, statt einen Ordner anzulegen.
  - **`batch`** fuehrt eine JSON-Liste von Operationen mit **einem Login je Konto** aus statt einem
    je Mail — schneller und ohne Login-Serie in den Auth-Logs, die die Brute-Force-Erkennung
    streift. Das ist der vorgesehene Weg fuer alle Aktionen, nachdem der Nutzer den Vorschlag
    freigegeben hat.
  - **Kontouebergreifend** kennt IMAP kein `MOVE`: die Mail wird geholt und per `APPEND` im Ziel
    eingefuegt (mit Flags und `INTERNALDATE`), die Quelle wird **erst nach** erfolgreichem `APPEND`
    geraeumt. Schlaegt er fehl, bleibt die Quelle unangetastet — im schlimmsten Fall ein Duplikat,
    nie ein Verlust. Vorherige Message-ID-Pruefung macht einen abgebrochenen Lauf wiederholbar.
    Bare LF wird vor dem `APPEND` verlustfrei auf CRLF normalisiert, sonst weist Cyrus Mails
    zurueck, die Dovecot klaglos gespeichert hat.
  - **Capabilities werden nach dem Login erneut geholt.** imaplib behaelt die aus dem Greeting;
    Dovecot meldet `MOVE` und `UIDPLUS` aber erst im authentifizierten Zustand — ohne den
    zusaetzlichen `CAPABILITY`-Call waere der Skill unnoetig in den COPY-Fallback gelaufen und
    haette Mails in der Quelle als geloescht markiert liegen gelassen. Der Fallback nutzt
    **`UID EXPUNGE`**, nicht das nackte `EXPUNGE`, das alle als geloescht markierten Mails des
    Ordners mitnehmen wuerde.
  - **Triage-Ablauf in der SKILL.md festgeschrieben:** erst Zusammenfassung (Antwort noetig /
    Kenntnisnahme / Unsicher), dann Vorschlag (Spam / Ablage / Loeschen), dann **warten**. Keine
    schreibende Aktion ohne ausdrueckliche Zustimmung; Zweifelhaftes bleibt liegen.

### 1.33.0

- **`kanboard`: CR<->Jira-Verknuepfung ueber `jira:<KEY>`-Tag.** Analog zum bestehenden
  `kimai:<shortcut>` merkt ein Tag `jira:<KEY>` (z.B. `jira:OPS-100`) das zum CR gehoerende
  Jira-Issue; `cr` hebt es als eigenes Feld `jira` heraus, sodass der `jira`-Skill ohne erneute
  Key-Angabe darauf arbeiten kann. Neuer Subcommand `set-jira <task_id> --key <KEY>` (ersetzt einen
  vorhandenen `jira:*`-Tag, normiert auf Grossschreibung). Bewusst **kein** Commit-Prefix — der CR
  bleibt der einzige Commit-Anker, keine Kollision. SKILL.md: Tag-Konvention, `cr`-Feld und
  Write-back-Regel dokumentiert (CR4435).
- **`jira`: Jira-Cloud-Unterstuetzung (`*.atlassian.net`) neben Data Center.** Ausloeser: eine der genutzten
  Instanzen laeuft auf Cloud (`*.atlassian.net`), der Skill sprach bisher nur DC (REST v2, PAT-Bearer)
  und konnte Cloud gar nicht erreichen (CR4435).
  - **Auto-Erkennung** des Instanz-Typs: Host `*.atlassian.net` oder `"type": "cloud"` in der
    Config schaltet auf den Cloud-Pfad; die Subcommands (`search`/`issue`/`comments`/`transitions`/
    `comment`/`transition`) bleiben identisch.
  - **Cloud-Pfad:** REST API v3, **Basic-Auth** `base64(email:API-Token)` (Cloud braucht daher
    `email` **und** `token` in der Config), Suche ueber `/rest/api/3/search/jql` mit
    Token-Paginierung (`--token`, da der alte `/search`-Endpoint 2025 fuer Cloud entfernt wurde;
    kein `total` mehr). DC-Pfad (v2, Bearer, `--start`) unveraendert.
  - **ADF-Bruecke:** Cloud liefert/erwartet Bodies als ADF (JSON). Beim **Lesen** werden
    Beschreibung und Kommentare zu Plaintext verflacht (Absaetze, Zeilenumbrueche, `@`-Mentions ohne
    Doppel-`@`, Emojis); beim **Schreiben** (Kommentar, Transition-Kommentar) wird Plaintext zu ADF
    gewandelt (ein Absatz je Zeile). DC-Bodies weiter 1:1 Plaintext.
  - Config-Refactor: `resolve_instance` liefert jetzt ein `Instance`-Objekt (name/host/is_cloud/
    fertiger Auth-Header), `api_call` waehlt v2/v3 danach. `instances` zeigt `[dc]`/`[cloud]`.
  - **Neue Subcommands** `assign`, `describe`, `subtask`, `attach`:
    - `assign` (`--to me` / `--to <accountId|Username>` / `--unassign`) ueber `PUT
      /issue/{key}/assignee`; DC vs. Cloud waehlt automatisch das Identifikator-Feld (`name` vs.
      `accountId`), `me` wird via `myself` aufgeloest.
    - `describe <key> --body <text|->` setzt die Beschreibung (Cloud -> ADF, DC -> Plaintext).
    - `subtask <parent> --title <t> [--owner]` legt eine Unteraufgabe an; der Subtask-Issuetype
      wird per createmeta ermittelt (Cloud „Unteraufgabe", DC „Sub-task" o.ae.). `--owner` wird
      **nach** dem Create per separatem Assignee-Call gesetzt, da Jira den Assignee beim Create je
      nach Screen-Config (v.a. Cloud) still ignoriert.
    - `attach <key> --file <pfad>` haengt eine Datei an (multipart, `X-Atlassian-Token: no-check`).
    - `attachments <key>` listet die Anhaenge (id, Name, Groesse, Typ, Datum, Autor).
    - `download <key> [--id <att-id>] [--output <pfad>]` laedt einen oder alle Anhaenge eines Issues.
      Folgt dem 302 auf den Media-/S3-Host und entfernt dabei den `Authorization`-Header (sonst
      Ablehnung); gleichnamige Anhaenge bekommen beim Sammel-Download die ID vorangestellt (kein
      stilles Ueberschreiben).
  - Live gegen eine Cloud-Instanz verifiziert: Login, Projekt-Discovery, Suche mit Routing,
    Issue-/Kommentar-Anzeige inkl. Umlaute/Emojis/Mentions, Transition-Dry-Run. **Schreib-Pfad
    komplett live bestaetigt** an einem eigens angelegten Test-Ticket: Kommentar (ADF, mehrzeilig), `assign` (alle
    Varianten), `describe`, `subtask` (inkl. `--owner`), `attach`, `attachments` und `download`
    (Inhalt byte-identisch verifiziert). Nur `transition` mit `--yes` bislang nur als Dry-Run.

### 1.32.4

- **`mail-as-me`: „nie spiegeln"-Regel als prominente Grundregel + konkretes Anti-Beispiel; Trigger
  geschaerft.** Ausloeser: Bei „schreib eine Mail wie ich" wurde der Skill mehrfach uebersprungen und
  direkt in swaks getextet — Ergebnis war die schweizerische Grussformel „Hoi" (Spiegelung eines
  `example.com`-Empfaengers) statt des korrekten oesterreichischen „Hallo Karin," (CR4437).
  - Neue Sektion **„Grundregel: eigene Stimme, nie spiegeln"** ganz oben mit dem wiederkehrenden
    Fehlgriff als konkretem Anti-Beispiel: CH/DE-Empfaenger (`example.com`, `example.ch`) bekommen
    trotzdem „Hallo {Vorname}," — nie „Hoi"/„Grüezi"/„Grüessech"/„Grüess di"/„Servus". Die abstrakte
    de-AT/Nicht-spiegeln-Regel stand bisher nur verstreut in den `draft`/`rewrite`-Schritten.
  - **Trigger-Beschreibung** um „schreib eine Mail wie ich" ergaenzt und mit der Anweisung versehen,
    bei „wie ich"/„in meinem Stil"-Mails **immer zuerst** `mail-as-me` aufzurufen und die Mail nicht
    direkt in swaks zu texten. Reine Doku-/Trigger-Aenderung, keine Code-Aenderung an `extract.py`.

### 1.32.3

- **`pushover`: `--host` bei der `digest`-Vorlage nachgeruestet.** Die `SKILL.md` dokumentierte `--host`
  („ergaenzt eine Fusszeile") pauschal fuer alle drei Vorlagen, `alert`/`recovery` implementierten es auch
  — nur `digest` kannte den Parameter nicht (`unrecognized arguments: --host`). Jetzt akzeptiert `digest`
  `--host` ebenfalls und haengt dieselbe Fusszeile `<i>Host: …</i>` wie `alert`/`recovery` an. Aufgefallen
  beim Umstellen eines Post-Update-Monitoring-Loops von Telegram auf Pushover (CR4436).

### 1.32.2

- **Neuer Skill `jira`: Jira Data Center / Server per REST API v2 (multi-instanz).** Selbst-gehostete
  Jira-Instanzen (z.B. `jira.example.com`) abfragen und aendern, Auth per Personal
  Access Token (Bearer).
  - Subcommands: `instances`, `search` (JQL), `issue`, `comments`, `transitions` (lesend); `comment`,
    `transition` (schreibend; `transition` mit Dry-run-Guard, echt erst mit `--yes`).
  - Config `~/.claude/jira.json` (bewusst **ausserhalb** der Git-Repos — `~/.claude` ist kein Repo,
    der Token landet nie in Git) mit benannten Instanzen und **Projekt-Routing**: der Issue-Key
    (`PROJ-1000` → `PROJ`) bzw. `project = X` in der JQL waehlt die Instanz, `--instance`
    ueberschreibt, sonst greift `default`. stdlib-only, keine pip-Abhaengigkeiten.
  - Hinweis: eine der DC-Instanzen liegt hinter einem SSO-Portal mit MFA → PAT-Zugriff von
    aussen (noch) blockiert; Klaerung mit dem Betreiber laeuft (CR4435).
- **`mail-as-me`: „Gegenueber nie spiegeln" als universelle Engine-Regel verankert.** `draft`/`rewrite`
  schreiben immer in der eigenen Stimme des Profils — weder Sprache, Stil, Register, Region/Dialekt,
  Anrede noch Grussformel des Gegenuebers uebernehmen (bei Reply-`.eml` nicht Ton/Region des Absenders
  spiegeln); die Sprache nur auf **explizite** Ansage wechseln. Vorher nur im `michael`-Profil vermerkt,
  jetzt profil-unabhaengig in `SKILL.md`.

### 1.32.1

- **`swaks`: Signatur-Wording geschaerft — Mails von der eigenen Adresse nie mehr ohne Signatur.**
  Ausloeser: Der „anderer `--from` → keine Standard-Signatur"-Passus wurde zweimal auf Michael selbst
  angewandt (Default-`--from` ist `claude@azedo.at`), sodass Mails in seinem Namen faelschlich mit
  `--no-sig` ohne Signatur rausgingen. Die globale Signatur **ist** aber Michaels eigene.
  - `SKILL.md`: Signatur-Abschnitt + Ablauf-Schritt 4 stellen jetzt explizit klar, dass `--from`
    mit der eigenen Adresse **immer** die globale Signatur bekommt (kein Ausschlussgrund) und `--no-sig`
    hier nur auf ausdrueckliche Ansage. Der „fremder Absender"-Ausschluss ist auf eine **dritte** Person
    (weder Michael noch Claude) praezisiert; der Wechsel `claude@` → `michael@` ist ausdruecklich ausgenommen.
  - Begleitend (ausserhalb dieses Repos, auf den Arbeitsrechnern): ein `PreToolUse`/`Bash`-Guard
    `~/.claude/hooks/swaks-require-signature.py` blockt hart die Kombination `--from`/`-f` = Michael
    **plus** `--no-sig`; bewusster Ausweg per Kommentar-Token `# SIG_GUARD_OK`. Nicht Teil des Skill-Repos,
    hier nur zur Nachvollziehbarkeit vermerkt.

### 1.32.0

- **`swos`: `vlan-set` auf CSS106 (`swos_lite`) freigegeben (CR4428).** Der in 1.30.0 bewusst
  offengelassene Fall — CSS106-VLAN-Membership ist ein Per-Port-Egress-Enum `prt`, kein
  Member-Bitmask — ist jetzt umgesetzt:
  - Neue Flags **`--tagged <ports>`** (→ `add if missing`/2) und **`--untagged <ports>`**
    (→ `always strip`/1); alle **nicht** genannten Ports → `not a member` (3). Deklarativ: setzt den
    kompletten Membership-Satz des VLANs (wie das Bitmask-`--members` die volle Maske). Die vierte
    Mode `leave as is` (0) ist ueber tagged/untagged bewusst **nicht** erreichbar.
  - `WRITE_FIELDS["swos_lite"]["vlan.b"]` bekommt `"egress": "prt"`; `cmd_vlan` verzweigt ueber
    `member` (Bitmask-Pfad css610/css326) vs. `egress` (CSS106). Die jeweils falschen Flags werden
    sauber abgewiesen (`--members` auf CSS106 / `--tagged` auf Bitmask-Dialekten), ebenso
    tagged∩untagged-Ueberschneidung und leere Auswahl.
  - Enum-Werte + Multi-VLAN-Struktur `{vid,ivl,igmp,prt[]}` aus **Live-HAR** `.193` (CSS106-1G-4P-1S)
    und `.204` (CSS106-5G-1S) + `engine.js` verifiziert, nicht geraten. `vlan-set`
    (neu-anlegen + aktualisieren, tagged/untagged) und `vlan-remove` **live an `.193`** mit
    Read-back bestaetigt (aendern → verify → restore). Damit ist der in 1.30.0 vermerkte offene Punkt
    „CSS106-`vlan.b`-Write live noch ungetestet" geschlossen.
- **`swos`: `speed` deckt jetzt auch SFP+-Ports ab (CR4428).** Das Forced-Speed-Enum ist
  **dialekt-spezifisch** und divergiert ab Index 4 — aus `engine.js` + Live-DAC verifiziert (nicht
  generisch): css326 `10M/100M/1G/10G/5G/2.5G/40G`, css610_new `10M/100M/1G/10G/200M/2.5G/5G` (10G=3
  in beiden). Neu `SPEED_ENUMS` je Dialekt; `cmd_speed` laesst SFP-Ports zu und prueft den Wert
  gegen das Dialekt-Enum (`--to` in Mbit/s, z.B. `2500`/`10000`). Kupfer-Subset 10/100/1000
  unveraendert. Live an **css610 SFP+1, css326 SFP1 UND CSS106 SFP (Port 6)** bestaetigt
  (`i05[8]`/`spdc[24]`/`spdc[5]` gesetzt → Read-back → restauriert). CSS106-SFP ist **1G-only**
  (SFP, kein SFP+; engine.js-Enum `[10,100,1000]`), Enum damit vollstaendig. Read-View dekodiert
  jetzt auch CSS106-Ist-Speed (`spd`).
  - **Bestaetigt das bekannte Leeres-Backup-Verhalten** (SKILL.md „Frisch nach Factory-Reset kein
    Write"): css326test lieferte `/backup.swb` erst leer (0 B) → Snapshot-Guard brach ab; nach einem
    einmaligen Backup im SwOS-UI liefert es Daten (0 B → 2847 B) und css326-Writes laufen normal.
    Also **kein** css326-Modelldefizit, sondern der noch nicht „scharf" gemachte Snapshot.
- **`swos`: `ports`-View zeigt PoE-Modus/-Status korrekt + Ist-Speed (CR4428).** Behebt drei
  Lese-Bugs, alle live verifiziert:
  - **PoE-Modus** aus dem **Config**-Feld statt Runtime: css610 `poe.b i01` (`off/on/auto`) statt
    faelschlich `i04`; CSS106 neu aus `link.b poe` (`off/auto/on/calibr`, vorher gar nicht angezeigt).
  - **PoE-Status** als eigene Angabe aus dem verifizierten Enum (`poe.b i04` / `link.b poes`:
    `waiting for load/powered on/overload/…`, engine.js). Falsches `POE_MODES`-Enum entfernt.
  - **Gating** auf PoE-faehige Ports (css610 1-8, CSS106 2-5) — SFP(+)/Uplink tragen kein PoE mehr.
  - **Ist-Speed** dekodiert (`spd`/`i08` ueber `SPEED_ENUMS`, Index ausserhalb = kein Link) — zeigt
    z.B. den DAC-Link als `10G`.
- **`swos`: Snapshot-Ablage cwd-robust (CR4428).** `_snapshot_once` legte den `.swb`-Snapshot in
  `os.getcwd()/.tmp` — bei Aufruf aus dem Skill-Verzeichnis landete er faelschlich in `$SKILL_DIR/.tmp`.
  Neues `_snapshot_dir()` mit Praezedenz `SWOS_SNAPSHOT_DIR` → `<cwd>/.tmp` → `~/.cache/swos` (Fallback,
  wenn cwd im Skill-Verzeichnis liegt) — schreibt nie mehr ins Skill-Verzeichnis.

### 1.31.0

- **`swaks`: Signatur-Auto-Resolve + `--no-sig`.** `build_mail.py` loest die Signatur jetzt selbst
  auf — projektlokal `.claude/swaks-signature.{txt,html}` (Vorrang) → global
  `~/.claude/swaks-signature.{txt,html}` → sonst keine (kein Fehler). Explizite
  `--sig-text-file`/`--sig-html-file` ueberschreiben weiterhin (ein **explizit** angegebener Pfad
  muss existieren); neues **`--no-sig`** schaltet auch die Standard-Signatur ab. Behebt den
  Footgun der alten Doku, die den relativen Pfad `.claude/swaks-signature.txt` als Beispiel vorgab
  → `FileNotFoundError`/Exit 1, wenn projektlokal keine Datei lag. SKILL.md: Beispielaufruf ohne
  `--sig-*`-Zeilen, Standard = global. Standard-Signaturen nach `~/.claude/` gelegt.

### 1.30.0

- **`swos`: CSS106-Reihe (`swos_lite`) beschreibbar (CR4428).** Stufe-2-Writes jetzt auch auf der
  CSS106-Reihe, nicht mehr nur css610_new/css326:
  - **`link.b`** (`en/nm/an/spdc/dpxc/fct`): portname, port-enable, autoneg, duplex, speed. Flow
    Control ist **ein** Feld `fct` (nicht `fctc/fctr` wie css326). Nur **1** SFP-Port (Port 6) →
    `speed` deckt Kupfer 1-5 ab (`SFP_PORTS`-Map, dialektabhaengig).
  - **`fwd.b`** (`vlan/vlni/dvid/fvid/vlnh`, Extra-Feld `vlnh`): vlan-mode (4-Werte, `strict`=3),
    vlan-receive, pvid, force-vlan-id.
  - **PoE-Out in `link.b`** (`poe`/`prio`), **nicht** `poe.b` (das gibt 303). Nur beim PoE-Modell
    `CSS106-1G-4P-1S` (engine.js `Z()`-Gate, Marker `-4P-`) → link.b-POST-Subset modellabhaengig
    (`post_poe`). Enum **`off/auto/on/calibr`** = 0/1/2/3 (≠ css610), gueltige Ports **2-5**
    (`O:1,P:5`). `poe-out`/`poe-voltage` loesen ihren Endpoint dialektabhaengig auf; **kein
    `poe-voltage`** auf CSS106 (kein Voltage-Level-Feld).
  - **`vlan-set` auf CSS106 bewusst nicht** freigegeben: Mitgliedschaft ist ein Per-Port-Egress-Enum
    `prt` (leave/strip/add/not-member), kein Member-Bitmask — ohne verifizierte Multi-VLAN-Referenz
    nicht ableitbar (nicht raten). `vlan-remove`/`vlan-clear` laufen generisch (`[vid,ivl,igmp,prt]`).
  - Feldnamen/Enums/POST-Reihenfolge aus `engine.js` (Tab-Definitionen) + Live-GET `.193`
    (CSS106-1G-4P-1S) / `.204` (CSS106-5G-1S) verifiziert, nie geraten. link.b/fwd.b/PoE live an
    `.193` bestaetigt (aendern → Read-back → Restore). CSS106-`vlan.b`-Write nur logisch abgeleitet
    (Sandbox-vlan.b leer).

### 1.29.0

- **Neuer Skill `mail-as-me`:** Entwirft und ueberarbeitet E-Mails im persoenlichen
  Schreibstil (Register, Anrede, Sign-off, Dialekt, Hedging) statt in generischem
  KI-Deutsch. Universelle Engine im Skill, pro-Person-Profil (Beispiel-Korpus +
  Stilregeln) unter `~/.claude/mail-as-me/<profil>/` (getrennt vom versionierten Skill).
- **`extract.py`:** liest `.eml`/`.mbox`/Maildir/Cyrus, strippt Zitat + Signatur,
  ignoriert Anhaenge, schlaegt je Mail Register (Domain→`register_map`) und Dialekt-Marker
  (Wortgrenzen-Regex, kein `eh`-in-`geehrter`-Fehlgriff) vor. `setup` = Auto-Extraktion
  + kurzes Interview (nur was Samples nicht hergeben: Sign-off-Sonderfaelle, Du/Sie,
  Dialekt, Domain→Register).
- **Subcommands** `setup`/`draft`/`rewrite`/`learn` (Feedback-Loop: Entwurf↔gesendet
  diffen, Korrekturen ins Profil). **Reuse statt Duplikat:** KI-Tell-Audit ueber
  `humanizer-de`, Versand ueber `swaks`.

### 1.28.1

- **Repo-Doku:** `CLAUDE.md` angelegt (Release-Workflow, „Neuer Skill → install.sh mitpflegen",
  Konsumenten-Seite, Umgang mit temporaeren Dateien).
- **`.gitignore`:** `.tmp/` ergaenzt; die getrackte SwOS-Sicherung
  `.tmp/swos-snapshot-css610test.swb` aus dem Tracking genommen (temporaere Arbeitsdateien
  gehoeren nie ins Repo — `.swb`-Backups enthalten zudem das Switch-Passwort im Klartext).

### 1.28.0

- **Neuer Skill `pushover`:** Push-Notifications von Claude Code / Loops / cron via
  `api.pushover.net` aufs Handy (iOS/Android/Desktop). stdlib-only Python, kein Server-Prozess,
  outbound-only. Kernbefehl `send` mit `--title`, `--priority -2..1` (Emergency=2 bewusst nicht),
  `--sound`, `--user`/`--device` (komma-faehig), `--url`/`--url-title`, `--html`|`--monospace`,
  `--ttl`, `--attachment` (Bild <=5 MB, multipart), `--silent`; Text via Arg/`--file`/STDIN.
- **Vorlagen `alert`/`recovery`/`digest`** (telegram-Paritaet, Emoji-Titel + `--host`-Fusszeile,
  sinnvolle Default-Prioritaeten 1/0/-1) plus `validate` (Token/User-Key + Geraeteliste) und
  `sounds`. `.env`: `PUSHOVER_TOKEN` (+ optional `PUSHOVER_USER`-Fallback/`PUSHOVER_DEVICE`/
  `PUSHOVER_CA_BUNDLE`). Limits (1024 Zeichen / 5 MB) werden vorab geprueft, Restkontingent aus
  den Response-Headern.
- **Empfaenger-Verzeichnis (Adressbuch):** `recipients add/list` mappt Alias-Namen auf Keys, sodass
  `--user kollege` statt eines 30-Zeichen-Keys genuegt (Aliase gewinnen, sonst wird der Wert als
  roher Key genommen). Default-Empfaenger ist der Alias `me`, `PUSHOVER_USER` nur noch Fallback. Ein
  Alias kann auch ein Delivery-Group-Key sein (ein `send` an alle). Datei `~/.pushover-recipients`
  (Discovery cwd → home, per `PUSHOVER_RECIPIENTS` ueberschreibbar), gitignored.

### 1.27.0

- **swos: css326-Schreibpfad (`link.b`/`fwd.b`/`vlan.b`) + Loeschweg `vlan-remove`/`vlan-clear`
  (CR4428).** Damit sind auf `css326` 10 der 12 Port-/VLAN-Schreibbefehle nutzbar (alles ausser
  PoE): `portname`, `port-enable`, `autoneg`, `duplex`, `speed`, `vlan-mode`, `vlan-receive`,
  `force-vlan-id`, `pvid`, `vlan-set`. `link.b`/`fwd.b` sprechen auf css326 **benannte** statt
  numerischer Keys (`en/nm/an/spdc/dpxc/fctc/fctr`, `vlan/vlni/dvid/fvid`), sind aber feldweise 1:1
  zu css610_new — aus HAR (`.214`) + `engine.js` verifiziert, nicht geraten. Die Feldnamen je
  Dialekt stehen in `WRITE_FIELDS`, die Kommandos loesen Rollen darueber auf.
- **`vlan-set` dialekt-faehig, plus neuer Loeschweg.** css326-VLAN-Eintraege tragen `{vid,nm,piso,
  lrn,mrr,igmp,mbr}` statt css610 `{i01,i03,i02}`; Falle: die GET-Reihenfolge weicht von der
  POST-Reihenfolge ab, daher wird jeder Eintrag in die kanonische `order` serialisiert. Neu:
  `vlan-remove --vid N` (entfernt einen Eintrag, Rest feldtreu) und `vlan-clear` (`vlan.b = []`),
  beide dialekt-generisch mit Read-back-Verify.
- **Hart erkaufte Lehre: Enums divergieren je Dialekt.** VLAN Mode ist auf css326
  `[disabled,optional,enabled,strict]` (`strict`=3), auf css610_new nur `[disabled,optional,strict]`
  (`strict`=2). `VLANMODE_BY_DIALECT` haelt beide; jeder Enum-Wert wird gegen den erkannten Dialekt
  validiert.
- **Frisch nach Factory-Reset kein Write moeglich** (bewusst so): SwOS liefert `/backup.swb`
  unmittelbar nach einem Reset leer (0 Byte), bis zum ersten Config-Write. Der Snapshot-Once findet
  dann kein Rollback-Netz und bricht ab (dialektunabhaengig auf CSS610/.215 + CSS326/.214 verifiziert).
  Konsequenz: zuerst eine Aenderung ueber die Web-UI setzen (z. B. Identity), danach greift der
  Tool-Schreibpfad. Live an `.214`/`.215` verifiziert.

### 1.26.6

- **swos: die restlichen `fwd.b`-VLAN-Port-Felder als Schreibbefehle — `vlan-mode` (i15),
  `vlan-receive` (i17), `force-vlan-id` (i19) (CR4426).**
  `swos vlan-mode <sw> --port <n> --to disabled|optional|strict`,
  `swos vlan-receive … --to any|tagged|untagged`,
  `swos force-vlan-id … --to on|off` (jeweils `[--force] [--commit]`). Werte aus `engine.js`
  (`i15 u:[disabled,optional,strict]`, `i17 u:[any,only tagged,only untagged]`, `i19 t:D`
  Per-Port-Bitmaske). Gemeinsamer `fwd.b`-Enum-Helfer (`_fwd_enum_write`) plus Bitmasken-Variante
  für `force-vlan-id`; alle drei mit **Link-/Lockout-Schutz** (Änderung an Port mit aktivem Link
  nur mit `--force`, da VLAN-Filterung den Zugriff kappen kann). Live an `.215` verifiziert (Ports
  3/5/7 einzeln + permutiert gegen die UI gegengeprüft). Damit sind alle vier `fwd.b`-Portfelder
  schreibbar (i15/i17/i18=PVID/i19). Zwölf Schreibbefehle gesamt.

### 1.26.5

- **swos: neunter Schreibbefehl `speed` (link.b i05, Forced Speed je Kupferport) — Enum aus der
  UI verifiziert (CR4426).** `swos speed <sw> --port 1..8 --to 10|100|1000 [--force] [--commit]`.
  Die Index→Speed-Enum (`engine.js` `a=[]`, dynamisch je Port) wurde per DevTools-Capture +
  Nutzerangabe der Dropdown-Werte geklärt: `0`=10, `1`=100, `2`=1000 Mbit/s (Kupferports; SFP+ 9/10
  haben andere Werte → abgelehnt). Wirkt nur bei Auto-Neg=off; der Dry-Run weist darauf hin, wenn
  Auto-Neg für den Port noch on ist. Link-/Lockout-Guard wie bei den übrigen link.b-Writes
  (Änderung an Port mit aktivem Link nur mit `--force`). Live an `.215` verifiziert (Port 7
  1000→100→1000; zyklische Permutation der Ports 3/5/7 gegen die UI gegengeprüft).

### 1.26.4

- **swos: `autoneg` (link.b i02) + `duplex` (link.b i03) — Auto Negotiation & Full Duplex je Port
  (CR4426).** `swos autoneg|duplex <sw> --port <n> --to on|off [--force] [--commit]`. Beide sind
  Bitmasken-Writes wie `port-enable`; die drei link.b-Bitmaskenfelder (i01 Enabled / i02 Auto-Neg /
  i03 Full-Duplex) teilen jetzt einen gemeinsamen Helfer `_link_bit_write` mit **Link-/Lockout-
  Schutz**: eine tatsächliche Änderung an einem Port mit aktivem Link (`i06`) verlangt `--force`
  (Enable/Auto-Neg/Duplex-Änderungen können den Link stören). Live an `.215` verifiziert (autoneg
  Port7 off→`i02=0x3bf`→on; duplex Port7 on→`i03=0x7f`→off; Guard greift an Port 2 mit Link).
  **Speed** (link.b i05) bleibt bewusst offen: Index→Speed-Enum ist in `engine.js` dynamisch je Port
  befüllt und nur bei Auto-Neg=off wirksam — erst nach Capture der Dropdown-Werte, nicht geraten.

### 1.26.3

- **swos: sechster Schreibbefehl `port-enable` (link.b i01, „Enabled" je Port) mit Lockout-Schutz
  (CR4426).** `swos port-enable <sw> --port <n> --to on|off [--force] [--commit]` setzt/löscht das
  Enabled-Bit eines Ports in der `link.b`-Bitmaske `i01`. **Lockout-Schutz:** einen Port mit
  aktivem Link (`i06`) zu deaktivieren verlangt `--force` (sonst Abbruch — er könnte den Mgmt-/
  Uplink-Verkehr tragen); Aktivieren ist immer erlaubt, der Dry-Run zeigt die Vorschau auch ohne
  `--force`. Live an `.215` verifiziert (Port 7 off → Read-back `i01=0x3bf` → wieder on → `0x3ff`),
  byte-aligned Hex greift auch hier. Gleiche Guard-Rails wie die übrigen Writes.

### 1.26.2

- **swos: `link.b`/`fwd.b`/`vlan.b`-Writes entsperrt — Ursache des Enabled-Vorfalls gefunden
  (byte-aligned Hex) + `portname`/`pvid`/`vlan-set` zurückgeholt (CR4426).** Root-Cause des
  früheren Vorfalls (ein `link.b`-Write warf die Enabled-Maske auf Ports 1–6 zurück): `_blob_hex`
  serialisierte Werte mit **ungerader** Hex-Breite (`0x3ff`), der SwOS-Parser liest Hex aber
  **bytewise** und interpretierte `0x3ff` als `0x3f` (=63). Fix: byte-aligned (gerade Breite,
  `0x03ff`) wie die SwOS-Web-UI; kontrolliert an `.215` nachgewiesen (Enabled bleibt `0x3ff`,
  nur das Zielfeld ändert sich). `poe.b` war nie betroffen (Werte 0–7 ohnehin 2-stellig). Damit
  sind die drei zurückgestellten Befehle wieder da und live verifiziert: `portname` (link.b i0a),
  `pvid` (fwd.b i18, Default VLAN ID), `vlan-set` (vlan.b Member-Bitmask, legt VLAN an falls neu) —
  jeweils ändern → Read-back → Restore getestet. Gleiche Guard-Rails (writable-Flag, `--dry-run`-
  Default, Snapshot, Read-back-Verify, css610_new/direct). **Weiterhin zurückgestellt:**
  `poe-priority` (Rang/Permutation statt Skalar). SKILL.md-Schreib-Sektion überarbeitet
  (fünf Befehle + zwei Kern-Lehren: byte-aligned Hex; Config-Basis ist der GET, nie der `.swb`).

### 1.26.1

- **swos: zweiter Schreibbefehl `poe-voltage` (poe.b i03) + gemeinsame Write-Basis + harte
  Sicherheits-Lehren aus dem Live-Test (CR4426).** `swos poe-voltage <sw> --port <n> --to
  auto|low|high [--commit]` setzt das PoE „Voltage Level" (`engine.js` `i03 u:[auto,low,high]`).
  Der Write-Pfad wurde auf eine gemeinsame Basis refaktoriert (generischer Blob-Serializer,
  `_write_guard`/`_post_subset`/`_commit_write`, Read-back-Verify) — `poe-out` und `poe-voltage`
  teilen sie, beide live an `.215` verifiziert (Ändern + Read-back + Restore). **Bewusst NICHT
  ausgeliefert** (Format zwar aus einem vollständigen HAR verifiziert, aber der Read-back-Verify
  hat beim Live-Test echte Probleme abgefangen): `poe-priority` — PoE-Priority ist ein **eindeutiger
  Rang/Permutation**, kein Skalar je Port (Switch schichtet um); `portname`/`pvid`/`vlan-set` —
  ein `link.b`-Testwrite hat die **Enabled-Maske umgeworfen** (Ports deaktiviert). **Zentrale
  Lehre, jetzt dokumentiert:** Config-Basis für Writes ist **immer der Live-GET** (nachweislich
  config-treu, Feld-für-Feld deckungsgleich mit der SwOS-Web-UI), **niemals** der `.swb`-Parser
  (lieferte falsche Bitmasken `0x37f/0x3ff` statt `0x37/0x3f`, was einen Fix-POST scheitern ließ).
  Diese vier Befehle kehren erst nach kontrolliertem Nachweis ihres Write-Nebeneffekts zurück.
  Inventory-`writable`-Flag, `--dry-run`-Default, Snapshot-once und Nur-`css610_new`/`direct`
  gelten unverändert. SKILL.md-Schreib-Sektion überarbeitet.

### 1.26.0

- **swos: erster Schreibbefehl `poe-out` (Stufe 2) — PoE Out je Port setzen, Format verifiziert
  statt geraten.** `swos poe-out <switch> --port <n> --to off|on|auto [--commit]`. Das POST-Format
  wurde per Browser-DevTools-Capture an `.215` (CSS610, `css610_new`) plus der `engine.js`-Feldtabelle
  hart abgeleitet, nicht geraten: `POST /poe.b`, `Content-Type: text/plain`, Body als **roher Teil-Blob**
  `{i01,i02,i03,i0a}` mit 8 Kupferport-Elementen (keine SFP/Runtime-Felder). Feldsemantik aus `engine.js`:
  `i01`=**PoE Out** (`u:[off,on,auto]` → `0/1/2`), `i02`=PoE Priority, `i03`=Voltage Level, `i0a`=global.
  **Wichtig:** der Config-Modus steht in `i01` — der bisherige read-only `ports`-View liest faelschlich
  `i04` (= Runtime-Status), das bleibt ein offener Read-only-Bug. **Guard-Rails:** Inventory-Flag
  `"writable": true` ist Pflicht (nur die 3 Buero-Sandkasten-Switches; Seiersberg bleibt read-only);
  `--dry-run` ist Default (zeigt Ist-/Soll-`i01` + exakten POST-Body, sendet nichts), erst `--commit`
  postet; vor der **ersten** Aenderung zieht das Tool automatisch einen `.swb`-Snapshot nach `.tmp/`
  als Rollback-Punkt; nach jedem Commit **Read-back-Verify** (nur `i01[port]` darf sich geaendert haben,
  sonst Abbruch mit Snapshot-Hinweis); Write bisher nur `css610_new` (andere Dialekte abgelehnt, bis
  separat gecaptured), nur `direct`-Transport (nicht ssh-curl). Live gegen `css610test` (.215)
  verifiziert: Port 8 `on`→`auto` zurueckgesetzt, Read-back + unabhaengige Gegenprobe bestaetigt. (CR4426)

### 1.25.3

- **swos: Dialekt-Bug gefixt — `.swb`-Backups verlieren nicht mehr die echten Portnamen.**
  `.swb`-Backups jeder CSS610-Generation tragen in `sys.b` sowohl `F`- als auch `J`-Keys, egal ob
  das Geraet live `css610_new` oder `css610_old` meldet — `detect_dialect()` erkennt Backups
  deshalb immer als `css610_old`. VLAN/PVID/PoE waren davon nicht betroffen (korrekt unter den
  `css610_old`-Buchstaben-Keys dekodiert), aber `portnames` stand faelschlich auf `None` und fiel
  immer auf die generischen `ether1..8`/`SFP+1/2`-Fallbacks zurueck, obwohl `link.b` unter Key `K`
  die echten Namen (`Port1..8`/`SFP+1`/`SFP+2`) enthaelt. Fix: `css610_old.portnames = "K"`.
  Gegenprobe an zwei unabhaengigen `.swb`-Quellen: dem echten Alt-FW-Fixture `swvspoe1.swb`
  (site1-Nightly) und einem frischen Neu-FW-Backup von `swbs02poe` (CR4369, per `backup`
  gezogen) — beide liefern jetzt die realen Portnamen. Modell/Version/MAC/Serial bleiben `?`:
  das ist keine Dialekt-Verwechslung mehr, sondern fehlt in **beiden** Referenz-Backups
  gleichermassen und damit vermutlich grundsaetzlich im `.swb`-Format (Config-Backup ohne
  Identitaets-/Hardware-Daten) — dokumentiert statt geraten.

### 1.25.2

- **swos: neuer Subcommand `backup` (Live-Backup ziehen, GET `/backup.swb`).** Referenz-Fund:
  `/root/bin/swos-backup.sh` auf `gatekeeper.example.com` zeigte den bisher unbekannten
  Backup-Endpoint (Digest-Auth, gleiches Passwort wie die `.b`-Endpoints), der denselben
  `.swb`-Container liefert wie der SwOS-Web-UI-Backup-Knopf und den `--swb` bereits offline
  dekodiert. Roher Byte-Dump (keine Blob-Parse) ueber `direct`/`ssh-curl`; funktioniert mit
  Inventory-Namen, `--ip/--mode` oder Ad-hoc-Zielen, nicht mit `--swb`. Bleibt Stufe 1
  (read-only) — reines GET, keine Config-Aenderung am Switch. Live gegen `swbs02poe` (CSS610,
  CR4369) verifiziert: bytegenau identisch zum manuellen curl-Download. **Nebenbefund
  dokumentiert, nicht gefixt:** ein frisches `.swb` desselben Switches wird vom bestehenden
  Dialekt-Detector faelschlich als `css610_old` statt `css610_new` erkannt (Backup-`sys.b`
  traegt sowohl `F`- als auch `J`-Keys) — Modell/Version/MAC/Serial/Portnamen fallen dann auf
  Fallback-Werte zurueck, VLAN/PVID/PoE bleiben korrekt. Neue Erkenntnis (Backup-Passwort
  hex-kodiert in `.pwd.b`) zusaetzlich in `reference_swos_lite_endpoints`-Memory festgehalten.

### 1.25.1

- **humanizer-de: zwei neue Leitplanken fuer explizite Nutzer-Stilvorgaben.** (1) Hat der Nutzer hinterlegt, dass er generell (ausser in Word) keine echten Gedankenstriche verwendet, geht das der Standard-Cluster-Regel vor: `—`/`–` werden dann durchgaengig durch den einfachen Bindestrich `-` ersetzt, ohne Satzumbau. (2) Nutzerspezifische Stilpraeferenzen jenseits der Muster-Kataloge (z. B. keine erklaerenden Nebensaetze fuer Offensichtliches, sparsames Bold in Aufzaehlungen, kurze sachliche Ueberschriften) werden auf Wunsch angewendet, auch wenn Preflight/Lint dafuer kein Muster findet — solche expliziten Vorgaben stehen ueber der reinen Cluster-Regel. Anlass: Abgleich eines E-Mail-Entwurfs mit der vom Nutzer final versendeten Fassung (CR4369) zeigte genau diese beiden Abweichungen, obwohl der Preflight-Audit selbst „low risk" meldete. Reiner SKILL.md-Doku-Change, keine Script-Aenderung.

### 1.25.0

- **kanboard: `search` findet Text auch in Beschreibung/Kommentar (`--anywhere` / `--in`) + Doku der Feld-Filter.** Kanboards `searchTasks` matcht ein **unqualifiziertes** Stichwort nur gegen den **Titel** — steht der String nur in Beschreibung oder Kommentar, lieferte `search "printsrv"` faelschlich nichts (real erlebt: der Pfad `Print_and_Follow` in der Beschreibung von CR4271 blieb ueber bloße Wortsuche unauffindbar, obwohl Kanboard `description:`/`comment:` nativ, case-insensitiv und als Teilstring durchsucht). Neu: `--anywhere` (Kurzform fuer `--in title,description,comment`) und `--in <felder>` behandeln die `query` als reinen Begriff, wickeln sie in jeden Feld-Filter (Phrasen mit Leerzeichen werden gequotet) und unionieren die Treffer nach `id`; jeder Treffer bekommt `matched_in` (Liste der Fundfelder). Der klassische Query-Modus (Operatoren `status:`/`assignee:`/`title:` …) bleibt unveraendert. SKILL.md-Abschnitt „Tasks suchen" um die Titel-Falle, die nativen Feld-Filter (`title:`/`description:`/`comment:`), die AND/ODER-Semantik (verschiedene Felder = UND, gleiches Feld doppelt = ODER) und die neuen Flags erweitert. Live gegen die azedo-Instanz verifiziert.
- **install.sh: `Edit(...)`- statt `Write(...)`-Permissions (+ Alt-Regeln aufraeumen).** Claude Code matcht `Write(path)`-Allow-Regeln nicht mehr — nur `Edit(path)` deckt die datei-schreibenden Tools ab —, weshalb `install.sh` bei jedem Update (der post-merge/post-rewrite-Hook ruft es nach jedem `git pull`) vier „Write(...) is not matched … use Edit(...) instead"-Warnungen ausloeste. `install.sh` traegt jetzt `Edit(~/.claude/azedo-skills/**)` bzw. `Edit(~/.claude/skills/**)` (je HOME-absolut und `~`) ein **und entfernt** die frueher gesetzten `Write(...)`-Altregeln fuer dieselben Pfade aus `permissions.allow` (fremde Regeln bleiben unberuehrt, idempotent). Ein einziger `git pull` heilt beide Maschinen selbst, da der Hook danach die neue `install.sh` faehrt. Auch der python3-Fallback-Hinweis nennt jetzt `Edit(...)`.

### 1.24.0

- **Neuer Skill `swos` (MikroTik SwOS read-only Abfrage).** Python-Script (stdlib only, `urllib` HTTP-Digest, kein `requests`), lauffaehig auf FreeBSD und Linux. **Ein Decoder, drei Transporte:** `direct` (urllib direkt auf die Switch-IP), `ssh-curl` (curl --digest auf einem Jump-Host — Passwoerter mit `$` werden korrekt via STDIN-Pipe an `sh` behandelt, kein `!`-Escaping noetig) und `swb` (offline aus `.swb`-Backup via `strings`). Dekodiert die SwOS-Blobs (kein valides JSON: unquoted Keys, Hex-Ints, Single-Quote-Hex-Strings) mit einem recursive-descent-Parser in lesbare Tabellen: `sys` (Modell/IP/MAC/Serial/Temp), `vlan` (Mitglieder), `ports` (PVID + PoE-Modus), `hosts` (FDB MAC→Port), `all`, `raw`. **Vier Feld-Dialekte autodetektiert** (`css326`, `css610_new`, `css610_old`, `swos_lite`) — Detektion an charakteristischen Keys, nicht am ersten sys.b-Key (Live-Reihenfolge weicht vom Backup ab). Gegenueber dem urspruenglichen `.swb`-Parser drei Bugs vermieden: VLAN-Namen werden pro Geraet aus `vlan.b nm` gelesen (nicht hardcoded), Modell aus `brd`/`i07` (nicht aus dem Dialekt geraten), und per-Endpoint-Parsing statt Whole-Text-Regex (keine Kreuzkontamination von `fwd.b`-`{B:,C:}` in die VLAN-Liste — der Original-Parser meldete dadurch eine Phantom-VLAN 1022). Inventory-Config `inventory.json` (gitignored) mit Credential-Refs (`password`/`password_env`/`password_file`) und Modus/Jump je Switch; `inventory.example.json` als Vorlage. read-only (Stufe 1); Schreibzugriff (Stufe 2) erst nach `engine.js`-Verifikation. Live verifiziert an 3 Buero-Switches (direct: CSS610/CSS326/CSS106) und site1 (ssh-curl via gatekeeper), Decoder-Gegenprobe Live == `.swb` identisch. `install.sh`-Liste ergaenzt. (CR4426)

### 1.23.1

- **kimai: Shortcut-Lookup findet `.claude/kimai-shortcuts.json` jetzt per Aufwaertssuche.** Bisher wurde die Datei nur unter `os.getcwd()/.claude/` gesucht; lief `kimai` aus einem Unterverzeichnis (z.B. `.tmp/`), kam `load_shortcuts()` leer zurueck und `log --shortcut <key>` scheiterte mit „shortcut not found" (obwohl der Key existiert). Neu: `_find_shortcuts_file()` laeuft die Elternverzeichnisse hoch bis `.claude/kimai-shortcuts.json` gefunden wird (analog git/.git), sodass der Lookup aus jedem Projekt-Unterverzeichnis funktioniert. Die `.env`-Config hatte bereits einen `~/.env`-Fallback. (CR4369)

### 1.23.0

- **Neuer Skill `telegram` (Telegram-Bot, outbound-first).** Python-Script (stdlib only, `urllib`, kein `requests`), lauffaehig auf macOS **und** FreeBSD, **kein Server-Prozess** — jeder Aufruf ein einzelner HTTPS-Call an `api.telegram.org` (auch aus cron). Kernbefehl `send` (sendMessage; Text aus Argument/`--file`/STDIN, `--parse-mode` Default Klartext, `--silent`, `--no-preview`, `--json`), Monitoring-Vorlagen `alert`/`recovery`/`digest` (HTML + Emoji, dynamische Werte HTML-geescaped), Setup-Helfer `setup` (chat_id via `getUpdates`, optional `--write` in die .env) und `me` (getMe/Token-Check). **Interaktiver Empfang** `wait` (blockiert einmalig per Long-Poll bis eine Nachricht kommt, gibt den Text aus; Exit 2 = Timeout) und `ask` (Frage senden **und** auf die Antwort warten) — beide drainen den Backlog vorab (nur Nachrichten NACH Start zaehlen) und akzeptieren per Default nur den eigenen Chat; damit kann Claude Code auf eine Telegram-Anweisung warten und danach handeln. Zusaetzlich Dauer-Empfang als Scaffold: `get-updates` (roh) und `poll` (Long-Poll im Vordergrund, fuehrt `offset` mit, loest vorab `deleteWebhook`) — kein Daemon, reine Ausbaubasis. Credentials in `.env` (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`; Auffindung wie kimai/kanboard, Env-Variablen haben Vorrang), FreeBSD-TLS-Escape-Hatch `TELEGRAM_CA_BUNDLE`. `install.sh`-Liste ergaenzt. (CR4420)

### 1.22.4

- **mainwp: Hinweis zum Auslesen des Sync-Status (Ausgabe nicht tailen).** Beim `sync-sites-v1` schlagen einzelne Sites oft fehl; das Script aggregiert ueber alle Batches und liefert `total_synced`/`total_errors` sowie `errors[]` (mit `identifier`, `code`, `message`). Diese Summen stehen **oben** im JSON, vor dem langen `synced`-Array — `| tail -N` schneidet sie ab. SKILL.md-Abschnitt „Alle Sites syncen" um eine Warnung plus fertiges Auswerte-Snippet ergaenzt (Ausgabe in Datei, stderr getrennt, dann `total_errors`/`errors[]` gezielt ausgeben).

### 1.22.3

- **wp-sync-dev: Scope-Grenze Host-Dateizugriff vs. Jail-Laufzeit klargestellt.** Der Skill beschrieb die DEV-Pfade als host-seitig (korrekt fuer rsync/chmod), sagte aber nicht, dass die DEV-Umgebung ein iocage-Jail ist und alles Laufzeitartige (`wp`-CLI, WordPress) **im Jail** laufen muss (`iocage exec <dev-jail> … sudo -u www wp …`). Fuehrte in dieser Session zur Fehlannahme, `wp` liefe direkt auf dem Jail-Host (`command not found`). DEV-Abschnitt umbenannt + Notiz mit Verweis auf Skill `wp-cli` / Wiki `wp-cli-in-jails` / Server-Entity des DEV-Hosts.

### 1.22.2

- **wp-nf: Export-Snippet faengt Schreibfehler ab.** `nf-export-form.php` pruefte den Rueckgabewert von `file_put_contents()` nicht und meldete „OK … Bytes" auch dann, wenn die Datei gar nicht geschrieben wurde (aufgefallen beim Live-Test auf DEV, als `wp` als `www` nicht ins Jail-`/tmp` schreiben durfte). Jetzt: bei `false` Abbruch mit Fehlermeldung und Exit 1. §5-Write und §8-Import wurden dabei end-to-end gegen NF 3.14.9 verifiziert (Export→Import→`element_class`-Write→Cache-Rebuild, Meta↔Cache konsistent). (CR4409)

### 1.22.1

- **wp-cli: Hinweis auf plugin-eigene CLI-Befehle (Cross-Link zu `wp-nf`).** Kurze Notiz unter der Plugins-Quick-Reference: manche Plugins registrieren eigene WP-CLI-Subcommands; Ninja Forms bringt `wp ninja-forms` mit, Details (Settings/`element_class`/Export/Import) deckt der Skill `wp-nf` ab. (CR4409)

### 1.22.0

- **Neuer Skill `wp-nf` (Ninja-Forms-Administration).** Reiner Referenz-Skill (nur SKILL.md, PHP-Snippets fuer `wp eval-file` im FreeBSD-Jail), verifiziert am Plugin-Quellcode von **Ninja Forms 3.14.8** auf apache1.acme.com. Anlass: das bei CR4266 (Kundenprojekt, GA4-CSS-Click-Events) entstandene, bisher nur im Handoff lebende NF-Wissen reproduzierbar kodieren. Inhalt: Datenmodell + Footguns (`element_class` liegt in `nf3_field_meta`, **keine** `settings`-Spalte in 3.14.8 — die aeltere Annahme ist damit widerlegt; Render-Quelle ist der Form-Cache `nf3_upgrades`, `WPN_Helper::use_cache()` liefert hart `true`), Formulare auflisten + Titel→ID-Mapping, Felder+Settings dumpen (Model-API), `element_class`-Write nach dem Muster Backup→Write→**Cache invalidieren**→Verify, **Export/Import** (`.nff`, Backend-identisch, ueber `export_form()`/`import_form()`; Import legt immer ein neues Formular an), Settings-Preflight (Meta↔Cache-Drift), Diagnose-Muster PYS-CSS-Click ↔ `element_class`, sowie eine Uebersicht der nativen `wp ninja-forms`-Extension und ihrer Grenzen (kein Export/Import, keine Settings-Details). `install.sh`-Liste ergaenzt. (CR4409)
- **wp-pys: NF-ID-Wissen nach `wp-nf` migriert.** Abschnitt „3.8 Ninja-Form-IDs ermitteln" enthielt das Roh-Snippet zur Formular-Auflistung; das gesamte NF-Datenmodell gehoert nun in den neuen Skill `wp-nf`. `wp-pys` verweist jetzt nur noch darauf (Titel-Mapping-Prinzip + Cross-Link) und ergaenzt den reziproken Hinweis, dass `css_click` auch an der NF-Feld-Klasse `element_class` haengt. Keine Duplizierung mehr zwischen den beiden Skills. (CR4409)

### 1.21.0

- **kanboard: `cr` laedt den Task-Inhalt vollstaendig.** Der `cr`-Kontext hat bisher die **Beschreibung verworfen** (Whitelist ohne `description`) — bei leerem Handoff sah ein voller Task faelschlich leer aus (Anlass: CR4377, dessen Kostenanalyse komplett in der Beschreibung stand und uebersehen wurde). `cr` liefert jetzt: `description` (immer, Volltext), `modified` (Aenderungszeitpunkt lesbar), `tags` inkl. herausgehobenem `kimai`-Feld, sowie `comments`/`attachments`-Zaehler (nur > 0). Description und Handoff sind bewusst beide dabei (Aufgabe vs. Uebergabestand). Kommentar-Volltext, Teilaufgaben, Task-Links und Anhang-Details bleiben eigene Befehle. Nebenbei schlanker: der in `cr` ungenutzte Swimlane-RPC entfaellt, `project_name` kommt aus dem `instance.json`-Cache. Feldauswahl in der SKILL.md dokumentiert. (CR4411)
- **kanboard: Tags + Kimai-Verknuepfung.** Neue Subcommands `get-tags`, `set-tags` (ersetzt alle), `add-tag`/`remove-tag` (read-merge-write, ohne Clobbern) und `set-kimai <task_id> --shortcut <key>`. Ein Tag `kimai:<shortcut>` verknuepft den Task mit einem Kimai-Shortcut (`.claude/kimai-shortcuts.json`); `cr` hebt ihn als Feld `kimai` heraus. Write-back-Regel dokumentiert (kanboard- **und** kimai-SKILL.md): nach einer Kimai-Buchung unter aktivem CR wird der Shortcut automatisch am Task getaggt, sodass er beim naechsten `cr` bereitsteht. Genau ein Kimai-Shortcut pro Task (`set-kimai` ersetzt einen vorhandenen). (CR4411)
- **kanboard: `list-tasks`-Bugfix.** `getAllTasks` liefert `column_name`/`owner_username` **nicht** mit — beide waren in jeder Auflistung leer. Werden jetzt aus `column_id` (via `getColumns`) bzw. `owner_id` (via `instance.json`) aufgeloest; `date_due` wird lesbar formatiert. (CR4411)
- **kanboard: `search` + `my-tasks`.** `search "<text>" [--project] [--all]` findet Tasks per Stichwort/Query projektuebergreifend (nutzt `searchTasks`, versteht UI-Operatoren wie `status:open`/`assignee:…`; Default nur offene Tasks). `my-tasks [--user]` listet offene Tasks eines Users (Default `default_user`) ueber alle Projekte. Beide ziehen Spalte/Owner direkt aus `searchTasks` (keine Extra-Lookups). (CR4415)
- **kanboard: `create-task` faellt ohne `--owner` auf `default_user` zurueck** (wie `add-comment`) — neue Tasks landen standardmaessig beim eingestellten User statt unassigned; ist kein `default_user` gesetzt, bleibt der Task ohne Zuweisung.
- **kanboard: internes Refactoring.** `rpc_call`/`rpc_try` teilten ~40 Zeilen Duplikat (Payload/Auth/HTTP/JSON-Parse) und wurden auf einen gemeinsamen Kern `_rpc(method, params, strict)` zusammengefuehrt — `strict=True` exit-on-error, `strict=False` liefert `None`. Kein Verhaltenswechsel. Ausserdem neuer `format_ts()`-Helper fuer lesbare Zeitstempel. (CR4416)

### 1.20.1

- **google-search-console: schreibende Sitemap-Operationen `submit-sitemap`/`delete-sitemap`.** Der Skill war bisher rein lesend (Scope `webmasters.readonly`). Neu: `submit-sitemap <-S siteUrl> <feedpath>` (`PUT`) und `delete-sitemap <-S siteUrl> <feedpath>` (`DELETE`). Der Scope wird jetzt **pro Subcommand** gewaehlt — lesende Befehle behalten `webmasters.readonly`, nur die beiden Schreib-Befehle fordern `webmasters` an (Token-Cache pro Scope). Schreib-Endpoint liegt unter `www.googleapis.com/webmasters/v3` (nicht `searchconsole.googleapis.com`); `PUT`/`DELETE` liefern HTTP 204 ohne Body, was `api_call` jetzt abfaengt (leerer Body → `{}`). `siteUrl` und `feedpath` werden voll URL-encodet. Absicherung: beide Befehle zeigen den Vorher-Zustand und fragen interaktiv `[y/N]`; `--yes`/`-y` ueberspringt, ohne TTY (Agent/Script) wird ohne `--yes` mit Exit 2 abgebrochen (kein versehentlicher Write). Verifiziert gegen `sc-domain:globex.com` (siteFullUser): idempotenter Re-Submit liefert HTTP 204 und aktualisiert `lastSubmitted`. Anlass: die in CR4400 noch per Ad-hoc-Script erledigten Sitemap-Writes reproduzierbar machen. (CR4408)

### 1.20.0

- **Neuer Skill `google-search-console` (GSC).** Read-only Datenabfrage der Google Search Console via Service Account (derselbe SA wie GA4, Scope `webmasters.readonly`). Python-Script (stdlib + `cryptography`, JWT-Flow 1:1 aus dem GA4-Skill uebernommen). Subcommands: `setup` (Auth testen, Sites cachen), `sites` (Properties + permissionLevel), `search-analytics` (Klicks/Impressionen/CTR/Position nach query/page/country/device/date/searchAppearance, Zeitraum + `dimension==value`-Filter; relative Datums-Keywords wie `28daysAgo` werden lokal auf ISO-Daten aufgeloest, da die GSC-API nur `YYYY-MM-DD` akzeptiert), `url-inspection` (echter Google-Index-Status je URL: verdict/coverageState/robots/lastCrawlTime/canonical), `sitemaps` (eingereichte Sitemaps + submitted/indexed URL-Zahlen). Trigger `/google-search-console`, `/gsc`. Anlass: empirischer Index-/Ranking-Nachweis fuer duenne Landingpages (CR4403, im Kontext CR4400). (CR4403)

### 1.19.3

- **kimai: `create-project`/`update-project` steuern jetzt `globalActivities`.** Neues Flag `--global-activities 0|1`. Bislang legte `create-project` Projekte implizit mit `globalActivities=false` an — dadurch waren instanzweite (globale) Aktivitaeten wie *IT-Support (SP90)* nicht buchbar und `create-timesheet` schlug mit `400 activity … invalid choice` fehl, was ein manueller Raw-API-PATCH nachziehen musste. `create-project` setzt jetzt **Default `1`** (globale Aktivitaeten erlaubt); `update-project` patcht das Feld nur bei explizitem Flag. (CR4397)

- **swaks: robuster Interpreter-Aufruf + Test-Mail-Footgun geschlossen.** `build_mail.py` wurde in SKILL.md und im Shebang von `python3.11` auf `python3` umgestellt — auf Maschinen ohne `python3.11` (z. B. mom mit `python3` 3.12) schlug der Aufruf sonst mit „command not found" fehl. Kritischer: Das bisher dokumentierte `build_mail.py | swaks --data @-` ist ein Footgun — schlägt der Bau fehl (Exit ≠ 0 oder Interpreter fehlt), läuft `swaks` trotzdem auf leerem STDIN und verschickt seine eingebaute **Default-Test-Mail** (genau so passiert). `set -o pipefail` verhindert das **nicht**, da `swaks` in der Pipe ohnehin startet. Der Standard-Ablauf baut die MIME-DATA jetzt erst in eine Datei und sendet per `&& test -s <datei> && swaks … --data @<datei>` — die `&&`-Kette stoppt vor `swaks`, sobald der Bau fehlschlägt oder die Datei leer ist. Verifiziert: erfolgreicher Bau erzeugt valide Multipart-MIME und passiert den Guard; fehlende Body-Datei (Exit 1) und `python3.11`-not-found (Exit 127, 0-Byte-Datei) stoppen die Kette beide vor `swaks`.

### 1.19.1

- **kanboard: `move-project` erhaelt jetzt den Offen/Geschlossen-Status.** `moveTaskToProject` oeffnet einen geschlossenen Task beim Projektwechsel automatisch wieder (is_active 0 → 1). `move-project` merkt sich den Status vor dem Move und schliesst einen zuvor geschlossenen Task danach wieder (`closeTask`), Rueckgabefeld `reclosed: true`. Ein reines Verschieben aendert damit den Erledigt-Status nicht mehr. Verifiziert: geschlossener Task bleibt nach dem Move geschlossen (richtige Spalte), offener Task bleibt offen.

### 1.19.0

- **kanboard: Projekt-Verwaltung — Projekte anlegen und Mitglieder/Rollen/Owner scriptbar.** Sechs neue Subcommands schliessen die Luecke, dass bisher nur Tasks, aber keine Projekte und keine Projekt-Rechte verwaltet werden konnten: `create-project --name <name> [--owner <username>]` (`createProject`; mit `--owner` wird der User Owner **und** `project-manager`-Mitglied), `list-project-users --project <p>` (`getProjectUsers` + `getProjectUserRole` je User, inkl. Owner), `add-project-user --project <p> --user <u> [--role <rolle>]` (`addProjectUser`, Default-Rolle `project-member`), `set-project-user-role` (`changeProjectUserRole`), `remove-project-user` (`removeProjectUser`) und `set-project-owner` (`updateProject`; ergaenzt den User bei Bedarf zuerst als Mitglied). Rollen validiert gegen `project-manager`/`project-member`/`project-viewer`. Damit ist „Projekt X anlegen, User Y mit gleicher Rolle wie in Projekt Z" ein Einzeiler statt Inline-Python. **API-Stolperfalle dokumentiert:** `updateProject` erwartet den Key `project_id` (nicht `id`) — mit `id` kommt „Missing argument: project_id", mit `name`/`id` ein stummes `False`; und ein Owner muss erst Projektmitglied sein, bevor er gesetzt werden kann. Verifiziert: alle sechs Subcommands live gegen die azedo-Instanz getestet (add/rollenwechsel/remove reversibel, Wegwerf-Projekt angelegt + wieder entfernt), Rollen-Validierung bricht bei ungueltiger Rolle mit Exit ≠ 0 ab.

### 1.18.2

- **swaks/build_mail.py: `--cc`/`--bcc` und Hart-Abbruch bei leerem Body.** `--cc` setzt einen sichtbaren `Cc:`-Header (Adresse zusätzlich in den swaks-Envelope `--to` aufnehmen). `--bcc` setzt **bewusst keinen** Header (sonst wären die Empfänger sichtbar) — die Adresse gehört nur in den swaks-Envelope; ein stderr-Hinweis erinnert daran. Neu: bricht mit Exit ≠ 0 ab, wenn Text *und* HTML leer sind (bzw. die Ausgabe leer wäre), damit swaks nie auf seine eingebaute Default-Test-Mail zurückfällt. SKILL.md um Cc/Bcc/Leer-Body-Hinweise ergänzt. (Enthält außerdem die zuvor lokal offene Multipart-Dokumentation zu `build_mail.py`.)

### 1.18.1

- **kanboard/handoff: robusteres Verhalten, wenn das TaskHandoff-Plugin fehlt.** Ist das Plugin auf der Kanboard-Instanz nicht installiert/aktiviert, liefern `set-handoff`/`get-handoff`/`remove-handoff` den JSON-RPC-Fehler `-32601` „Method not found". Der kanboard-Skill ergänzt bei diesem Code jetzt einen erklärenden Hinweis (Methode wird evtl. von einem nicht installierten Plugin bereitgestellt, z. B. TaskHandoff). Der handoff-Skill dokumentiert den Fallback: schlägt `set-handoff` mit `-32601` fehl, auf die lokale `.md`-Datei zurückfallen und den User informieren.

### 1.18.0

- **kanboard: Handoff-Feld pro Task (`set-handoff` / `get-handoff` / `remove-handoff`).** Ergaenzt das serverseitige Kanboard-Plugin **TaskHandoff** (eigenes Repo/Deployment), das pro Task ein Handoff-Dokument als Volltext-Markdown in einer aufklappbaren „Handoff"-Sektion der Task-Seite speichert (Spalte `content` als `LONGTEXT` — keine Laengengrenze, anders als Task-Metadata mit `VARCHAR(255)`; Bearbeiten per Modal wie „Aufgabe bearbeiten"). Drei neue Subcommands ueber die Plugin-JSON-RPC-Prozeduren `saveTaskHandoff`/`getTaskHandoff`/`removeTaskHandoff`: `set-handoff <task_id> (--file <pfad> | --value <text>)`, `get-handoff <task_id> [--output <pfad>]` (roher Markdown auf stdout oder in Datei), `remove-handoff <task_id>`. Ein Handoff pro Task (Upsert). Verifiziert: API-Round-Trip mit 24 KB Payload (inkl. Umlaute/Emoji) ohne Trunkierung, Skill-Subcommands live getestet. Der handoff-Skill nutzt die Kanboard-Ablage als bewusste **Alternative** zur lokalen `.md`-Datei (Default bleibt die Datei)

### 1.17.0

- **md2pdf-Skill aufgenommen.** Neuer Skill (SKILL.md + gebundeltes bash-Script `md2pdf`) rendert Markdown zu einem "schönen" PDF im Typora-nahen Look. Pipeline: `pandoc` → self-contained HTML (CSS + SVG inline) → headless Chrome `--print-to-pdf` — kein LaTeX nötig, weil Typora selbst über eine Browser-Engine rendert und Chrome praktisch denselben Look samt nativem SVG liefert. Cross-Platform generalisiert (macOS/Linux/FreeBSD): Chrome/Chromium-Discovery je OS mit `MD2PDF_CHROME`-Override, `--headless=new` mit Fallback auf `--headless`, auf Linux/FreeBSD `--no-sandbox --disable-dev-shm-usage` (root/Jail-tauglich), plattformübergreifender Font-Stack (Noto/DejaVu/Liberation). Mermaid-Blöcke (```mermaid) werden via `mmdc` zu SVG gerendert (Puppeteer-Config mit `--no-sandbox` automatisch übergeben); fehlt `mmdc`, bleibt der Block als Code und es gibt eine Warnung (graceful degradation). Optionen `--css <file>` und `--no-mermaid`. `install.sh`-Liste ergänzt

### 1.16.2

- **wp-cli: expliziter Negativ-Hinweis „nie `--allow-root`".** Der Skill zeigte durchgaengig das `sudo -u <wwwuser>`-Muster, sagte aber nirgends ausdruecklich, dass WP-CLI **nicht** als root laufen darf. Warnkasten in Abschnitt „1. Zugriff auf WordPress in Jails" ergaenzt: `--allow-root` vermeiden — triggert u. a. den WPML/WP_Filesystem-FTP-Fatal; immer `sudo -u <wwwuser>`

### 1.16.1

- **handoff + kanboard: aktiver CR-Kontext wird ins Handoff uebernommen.** Ist beim Erstellen eines Uebergabedokuments ein Kanboard-Task als CR-Kontext aktiv (`/kanboard cr <id>`), legt der handoff-Skill jetzt einen eigenen Abschnitt „Aktiver CR-Kontext" an (CR-ID, Titel, Task-URL, aktuelle Spalte/Status; konventionsbasiert aus dem Session-Stand, keine Live-Abfrage) und nimmt `kanboard` in die empfohlenen Skills auf. Der kanboard-Skill verweist im Abschnitt „CR-Kontext" gegenlaeufig darauf. Damit weiss der naechste Agent, an welchem Task gearbeitet wird, und kann ihn mit `/kanboard cr <id>` wiederherstellen
- **install.sh: alte Skill-Verzeichnisse werden beim Update ersetzt.** Bisher uebersprang `install.sh` jeden Skill, dessen Ziel unter `~/.claude/skills/` bereits existierte — eine alte lokale Kopie (echtes Verzeichnis, z.B. das fruehere `handoff/`) blieb so nach einem `git pull` bestehen. Jetzt: bestehende Symlinks werden aufs aktuelle Repo-Ziel umgesetzt; ein echtes Verzeichnis/Datei, das einen Repo-Skill schattet, wird nach `<skill>.pre-azedo-skills` gesichert und durch den Symlink ersetzt (nicht geloescht)

### 1.16.0

- **handoff-Skill aufgenommen.** Reiner Referenz-Skill (nur SKILL.md, kein Script) zum Erstellen von Uebergabedokumenten. Vendorisierter, angepasster Fork von [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) @ `386d4ff` (MIT (c) 2026 Matt Pocock, `LICENSE` mitgefuehrt). azedo-Anpassungen gegenueber dem Upstream: Uebersetzung ins Deutsche, Ablage im Projektverzeichnis (`docs/`/Projektstamm) statt OS-Temp, Abschnitt „Einlesen eines bestehenden Handoff-Dokuments", `disable-model-invocation` entfernt. **Neu:** Dateinamens-Konvention — das Argument dient als Fokus **und** Slug (`handoff-<slug>.md`), Argument mit `.md`-Endung als expliziter Dateiname; damit entsteht pro Thema ein eigenes Dokument statt ein stets ueberschriebenes `handoff.md`. `install.sh`-Liste ergaenzt

### 1.15.2

- **kanboard: Neuer Subcommand `move-project` (Task in anderes Projekt verschieben).** `move-task` arbeitet nur projektintern (`moveTaskPosition`) und schlaegt bei einem Projektwechsel fehl. `move-project <task_id> --project <name|id> [--column <name>] [--swimlane <name>]` nutzt `moveTaskToProject` und setzt danach optional Spalte/Swimlane im Zielprojekt (ohne `--column` Kanboard-Standardspalte, ohne `--swimlane` erste aktive Swimlane). Verifiziert: Live-Verschiebung eines realen Tasks ins Zielprojekt/-spalte (`success: true`)

### 1.15.1

- **php-formatting: Leerzeilen um Kontrollstrukturen an Blockgrenzen praezisiert.** Die Ausnahmen-Liste in Abschnitt 2 sagte bisher pauschal „am Anfang/Ende eines Blocks (direkt nach `{` / direkt vor `}`) keine ueberfluessige Leerzeile" — das widersprach der Grundregel, wenn das erste bzw. letzte Statement selbst eine Kontrollstruktur ist. Klargestellt: Regel 2 hat Vorrang, die Leerzeile vor/nach einer Kontrollstruktur gilt konsequent auch an Blockgrenzen (auch direkt nach dem oeffnenden `{` und direkt vor dem schliessenden `}`). Einzige verbleibende Ausnahme bleibt `}`↔`else`/`elseif`/`catch`/`finally`. Beispiel mit verschachtelter Kontrollstruktur als erstes/letztes Statement ergaenzt

### 1.15.0

- **wiki: Read-only-Zugriff auf Wikis anderer Hosts (SSH).** Ein Projekt kann die Wikis eines anderen Hosts nutzen, ohne Sync und ohne je remote ins Wiki zu schreiben. Drei Bausteine: **(1) Remote-Query** — Remotes werden aus `<projekt>/.claude/wiki-remotes.json` (`{name: {host, path, readonly}}`) aufgeloest; `query`/`status` lesen die Dateien per `ssh <host> "cat/grep …"` (User-Shell ist bash, normales Quoting), `ingest`/`compile`/`init` sind fuer Remotes gesperrt (read-only by construction). **(2) Remote-Hints** — Wikilinks `[[<remote>:<slug>]]` gelten im Linter als gueltig, wenn `<remote>` in `.claude/wiki-remotes.json` steht (kein toter Link, keine Waisen-Folgefehler); Default offline-sicher, Flag `--check-remotes` verifiziert die Ziele on demand per SSH-`find`. **(3) Handoff-Note** — Subcommand `<remote>:handoff` liest das Zielschema + `index.md` per SSH, erkennt new-vs-update und erzeugt eine ingest-fertige Note unter `.claude/wiki-outbox/<remote>-<slug>.md`; Transport (Kanboard/scp/Mail) und Ingest auf dem Zielhost sind user-ausgeloest. `lint-wiki.py`: neue `load_remotes()`/`parse_remote_target()`/`check_remote_target()`, `--check-remotes`-Flag. Verifiziert: Regression azedo 99/0 + cris 27/0 unveraendert; SSH-Read + Remote-Pointer + Handoff-Format gegen die reale cris-Wiki getestet

### 1.14.1

- **wiki: Wiki-Basis projekt-relativ (Portabilitaet).** Die Wiki-Root wird nicht mehr home-verankert (`~/azedo.ai/wiki/<name>/`) aufgeloest, sondern **relativ zum Projekt-Root** (`wiki/<name>/`) — konsistent mit der Projekt-`CLAUDE.md` (`wiki/azedo/…`) und portabel fuer Mac, andere Mitarbeiter und abweichende Checkout-Orte. Kein Home-Fallback (waere bei anderem Checkout-Pfad kontraproduktiv). Nur SKILL.md-Anleitung + Hilfetexte im Linter betroffen; `lint-wiki.py` war bereits vollstaendig parametrisch (nimmt die Wiki-Root als Argument). Verifiziert: azedo + cris linten sauber sowohl aus dem Projekt-Root als auch aus einem anderen Verzeichnis (0 Fehler)

### 1.14.0

- **wiki: Multi-Wiki-Support + konfigurierbares Entity-Modell.** Der Skill ist nicht mehr fest auf das Infra-Wiki `azedo` verdrahtet. Ziel-Wiki per Praefix waehlbar: `/wiki <name>:<subcommand>` (z.B. `/wiki cris:query "…"`), ohne Praefix gilt weiterhin `azedo` (rueckwaertskompatibel). Alle hartkodierten `~/azedo.ai/wiki/azedo/`-Pfade laufen ueber `<WIKI_ROOT>`; vor jeder Operation wird `<WIKI_ROOT>/CLAUDE.md` gelesen (jedes Wiki hat sein eigenes Modell und eigene Konventionen). `lint-wiki.py` laedt erlaubte Typen + Pflichtfelder aus `<wiki-root>/wiki-schema.json` (Format: `required_common` + `types`), mit dem bisherigen Infra-Modell als eingebautem Fallback (`DEFAULT_SCHEMA`) — fehlt die Datei, verhaelt sich der Linter wie bisher. `init` legt neben der Verzeichnisstruktur eine Default-`wiki-schema.json` an. Verifiziert: `azedo`-Lint unveraendert (99 Artikel, 0 Fehler, Default-Fallback), neues Projekt-Wiki `cris` (concept/module/integration/procedure/reference/architecture, Pflichtfeld `projekt`) lintet mit eigenem Schema sauber (10 Artikel, 0 Fehler). Die `wiki-schema.json` der einzelnen Wikis liegt im jeweiligen Wiki, nicht im Skill-Repo

### 1.13.0

- **kanboard: Task-Verbindungen (interne Links):** Vier neue Subcommands zum Verwalten von Task-zu-Task-Verknuepfungen ueber die Kanboard-Link-API. `list-links` listet die instanzweit definierten Link-Typen (id, label, opposite_id) — Discovery, um das richtige Label/die richtige ID zu finden. `list-task-links <task_id>` zeigt bestehende Verbindungen eines Tasks. `create-task-link <task_id> <opposite_task_id> --link "<label|id>"` verknuepft zwei Tasks (Label wird case-insensitiv via `getAllLinks` aufgeloest, oder direkt numerische `link_id`); Kanboard legt die Gegenrichtung automatisch an. `remove-task-link <task_link_id>` loescht eine Verbindung. Damit sind interne Verbindungen (z.B. „relates to", „is a child of", „blocks") jetzt scriptbar. Hinweis: die deutsche UI-Bezeichnung „gehört zu" entspricht dem gespeicherten Label „relates to" (link_id 1)

### 1.12.1

- **humanizer-de: Muster 67 „Business-Anglizismen / Denglisch-Jargon" [MEDIUM] (azedo-Erweiterung):** Neue register- und clustergesteuerte Kategorie erkennt deutschen Business-/Consulting-Jargon und Anglizismen („Bullshit-Bingo") und schlaegt deutsche Entsprechungen vor — abgegrenzt von Muster 45 (harte Transfers) und Muster 64 (deutsche KI-Marker). Kuratiertes Lexikon (Begriff→DE) + fixe Negativliste etablierter Fachbegriffe (MVP, SaaS, CRM, KI, …) in `scripts/german_pattern_lint.py`; case-insensitiver Match mit begrenztem Flexions-Suffix (matcht `R&D`, `Plattform-IP`, `instrumentiert`, ohne `Gate`→`Gateway`/`IP`→`ZIP`-Fehltreffer). Schwellen formal ≥1 / sachlich ≥2 / locker ≥4. `humanizer_audit.py` aggregiert die Kategorie ins Preflight; Muster 67 in `patterns.md` (Pass 2) und `SKILL.md` (Modusmatrix, Carve-outs) dokumentiert. Als klar markierte azedo-Erweiterung gekapselt (kein Upstream-Sync)
- **Wording:** „vendorisiert" statt „vendort/vendorter" in SKILL.md, README und Handoff

### 1.12.0

- **humanizer-de-Skill:** Deutscher AI-Text-Humanizer als vendorisierter Fork von `marmbiz/humanizer-de` (@ `a5084f2`, v5.2.0, MIT). Kuratierter Subset (SKILL.md + 6 Referenzen + 7 Python-Linter, stdlib only); Plugin-/Codex-Manifeste, `tests/`, `docs/` und `assets/` weggelassen, da azedo-skills ueber Symlinks statt Marketplace laeuft. Frontmatter an azedo-Konvention angeglichen, Script-Aufrufe auf `$SKILL_DIR`, Herkunft-/Lizenz-Block ergaenzt. `LICENSE` verbatim erhalten (Attribution an `blader/humanizer` und dt. Wikipedia CC BY-SA 4.0)

### 1.11.5

- **wetter: Favoritendatei bei Fehlen anlegen (Workflow):** Fehlt `~/.claude/wetter-favorites.json`, ist das Anlegen jetzt ein verpflichtender Workflow-Schritt (nur bei `forecast`/`nowcast`): `stations <ort>` auflisten, den User die Favoriten waehlen lassen, Datei schreiben — erst dann die eigentliche Abfrage. Zuvor war das nur ein passiver Hinweis. Bei `warnungen` entfaellt der Schritt (nutzen keine Favoriten)

### 1.11.4

- **wetter: Kuratierte Favoritenstationen fuer den Messwert:** Der Messwert-Header nimmt nicht mehr die geografisch naechste Station (oft inoffiziell/ohne aktuelle Daten), sondern ausschliesslich Stationen aus `~/.claude/wetter-favorites.json`. Von diesen die naechste mit **frischen** Daten (veraltete >2 h werden uebersprungen). Fehlt die Datei/liefert kein Favorit Daten, laeuft es ohne Header weiter
- **wetter: Messwert-Header auch im forecast:** `forecast` zeigt denselben Header (aktueller Favoriten-Messwert) wie der Nowcast, oben in der Ausgabe und als `messwert`-Block im `--json`
- **wetter: Neuer Subcommand `stations <ort>`:** listet die naechstgelegenen TAWES-Stationen mit Distanz und aktuellem Wert (bzw. "veraltet"/"keine Daten"), Favoriten mit `*` markiert — zum Auswaehlen der Favoriten
- **wetter: Robustere Stationsabfrage:** Einzelabfrage pro Station statt Batch — die current-API richtet Mehr-Stationen-Requests auf einen gemeinsamen Zeitstempel aus, wodurch veraltete Stationen frische auf null zogen

### 1.11.3

- **wetter: Feuchte in der Stundenvorhersage:** `forecast` zeigt die relative Feuchte (`rF %`) nun in jeder 3-stuendlichen Zeile (Parameter `rh2m` ergänzt) und im `--json`-Output
- **wetter: Echter Messwert im Nowcast:** `nowcast` zeigt oben einen Header mit dem aktuellen Messwert der naechstgelegenen aktiven TAWES-Station (`station/current/tawes-v1-10min`) — Stationsname, Distanz, Temperatur, Feuchte, Taupunkt, Wind. Echter Messwert statt interpoliertem Modellwert; als `messwert`-Block auch im `--json`. Stationsabfrage ist "best effort" (faellt bei Fehler stillschweigend weg)

### 1.11.2

- **wetter: Luftfeuchtigkeit im Nowcast:** Die relative Feuchte (`rh2m`) wird nun in jeder Nowcast-Zeile ausgegeben (`rF NN%`, zwischen Temperatur und Wind) und im `--json`-Output mitgeliefert. Der Parameter wurde bereits abgefragt, aber bisher nicht angezeigt

### 1.11.1

- **Auto-Verlinkung nach `git pull`:** `install.sh` richtet `post-merge`- und `post-rewrite`-Hooks ein, die neue Skills nach jedem Pull (auch `--rebase`) automatisch verlinken. Fremde Hooks bleiben unangetastet, Installation idempotent. Aeltere Installationen einmalig `sh install.sh` ausfuehren, danach greift der Automatismus

### 1.11.0

- **wetter-Skill:** GeoSphere Austria Wetterdaten fuer Oesterreich (Python, stdlib only, keine Auth). Subcommands: forecast (AROME-Stundenvorhersage ~60 h), nowcast (15-Minuten-Schritte, ~3 h), warnungen (amtliche Warn-API). Standort per Ortsname (Nominatim-Geocoding, AT-beschraenkt) oder Koordinaten. Zustand aus Bewoelkung + Niederschlag abgeleitet (kein `sy`-Raten), Zeiten in Europe/Vienna, `--json`-Ausgabe
- **Versionen vereinheitlicht:** alle Skript-`# version`-Marker und die `VERSION`-Datei auf 1.11.0. `image-optimize` hat nun ebenfalls einen Versions-Marker
- **Minor-Version-Unabhaengigkeit geprueft:** alle Scripts laufen unveraendert auf Python 3.9–3.13 (generischer `#!/usr/bin/env python3`-Shebang, keine entfernten Stdlib-Module, keine ungueltigen Escape-Sequenzen). README-Hinweis fuer neue Skills (`install.sh`-Liste) ergaenzt

### 1.10.0

- **google-analytics-Skill:** GA4-Datenabfrage via Service Account (Python, stdlib only). Subcommands: accounts, properties, report, realtime, metadata, setup. Tab-separierte oder JSON-Ausgabe, Custom Dimensions/Metrics, Filter, Sortierung. instance.json fuer Property-ID Lookup
- **wiki-Skill:** LLM Wiki-Verwaltung fuer Server-Infra-Dokumentation. Subcommands: init, ingest, compile, query, lint, status. Frontmatter-Schemas, Cross-Referencing mit Wikilinks, Backlink-Audit, Compile-Checkliste. Lint-Script (lint-wiki.py) prueft Pflichtfelder, tote Links, Konnektivitaet, Namenskonventionen

### 1.9.8

- **MainWP: REST API v2 dokumentiert:** Tag-Verwaltung ueber `mainwp/v2` Endpoint (Consumer Key/Secret Auth, getrennt von Application Password). Neue Abschnitte: Tags verwalten, Clients verwalten, API-Architektur. Pagination-Warnung (>100 Sites, immer page=2 pruefen). v2 Credentials in `.env` (`MAINWP_V2_CONSUMER_KEY`, `MAINWP_V2_CONSUMER_SECRET`)
- **tcsh: iocage exec + sudo -u Pitfall:** `iocage exec <jail> sudo -u <user>` scheitert, weil jexec den `-u` Flag abfaengt. Fix: in `sh -c` wrappen. Unterschied zu `jexec <JID>` (numerisch) dokumentiert. In Entscheidungsmatrix aufgenommen

### 1.9.6

- **wp-pys-Skill:** Neuer Referenz-Skill fuer PixelYourSite Pro Event-Verwaltung in WordPress-(Multi-)Sites. PHP-Snippets fuer list-events, show-config, enable-target, clone-event, set-trigger, verify, backup/restore, list-forms. Dokumentiert Datenmodell, wp_slash()-Fallstrick und Multisite-Stolpersteine
- **install.sh:** Skill-Liste alphabetisch sortiert, wp-pys ergaenzt

### 1.9.5

- **MainWP Auto-Batching:** `--batch-size N` (Default 25) splittet site_ids-basierte Abilities automatisch in Gruppen, um Gateway Timeouts bei vielen Sites zu vermeiden. Bei leerem Array (= alle Sites) werden IDs erst via list-sites geholt. Ergebnisse (synced/errors) werden aggregiert

### 1.9.4

- **install.sh:** tcsh-Skill in Skill-Liste ergaenzt — kuenftige Installs registrieren den Symlink automatisch

### 1.9.3

- **tcsh-Skill:** Neuer Referenz-Skill fuer tcsh-basierte Remote-Administration auf FreeBSD. Entscheidungsmatrix (tcsh nativ vs. sh -c), Syntax-Kurzreferenz, Bash→tcsh Uebersetzungstabelle, FreeBSD-Admin-Patterns, Quoting-Regeln, bekannte Fallen
- **wp-cli: Custom-Tabellen bei Multisite:** Hinweis ergaenzt — `--url` erfasst nur Standard-Tabellen mit Site-Prefix, Custom-Tabellen (z.B. WPML `wp_*_icl_strings`) erfordern `--all-tables`

### 1.9.2

- **Kanboard: Bessere Fehlerbehandlung:** `rpc_call` und `rpc_try` fangen jetzt HTTP-Fehler und nicht-JSON-Antworten sauber ab (z.B. ModSecurity-Blocks), statt mit einem Traceback abzubrechen. Zeigt HTTP-Statuscode und Response-Body (max 500 Zeichen)

### 1.9.1

- **MainWP Bugfixes:** API-Request-Format korrigiert (input-Envelope, Array-Parameter mit indizierter Notation). `_coerce_value` erkennt jetzt JSON-Arrays/Objects in `--param` Werten. SKILL.md dokumentiert `per_page=100` und `search=` fuer list-sites

### 1.9.0

- **MainWP-Skill:** Neuer Skill fuer MainWP Dashboard — generischer Abilities-Executor mit 5 Subcommands (setup, ping, list, info, run). Dynamische Erkennung aller verfuegbaren Abilities via WP Abilities API. Destruktive Operationen erfordern --confirm, --dry-run fuer Vorschau

### 1.8.0

- **Swaks: Kontakt-Shortcuts:** Empfaenger-Lookup ueber `.claude/swaks-contacts.tsv` im Arbeitsverzeichnis (TSV: `kurzname<TAB>email`). Namen statt E-Mail-Adressen verwenden, neue Kontakte werden automatisch ergaenzt
- **Swaks: Default-Signatur:** Optionale Signatur aus `.claude/swaks-signature.txt` wird automatisch an den Mail-Body angehaengt (unterdrueckbar per "ohne Signatur" oder bei anderem Absender)

### 1.7.0

- **wp-sync-dev-Skill:** Neuer Referenz-Skill fuer bidirektionalen WordPress-Plugin/Theme-Sync zwischen Prod-Jails und DEV. Pfad-Schema (iocage/ezjail), rsync, Permissions, Artefakt-Bereinigung

### 1.6.0

- **wp-cli-Skill:** Neuer Referenz-Skill fuer WordPress-Administration via WP-CLI in FreeBSD-Jails. Zugriffsmuster (ezjail/iocage), DB-Operationen (wp db + $wpdb-Workaround), Code-Ausfuehrung (wp eval/eval-file), Quick Reference, Safety-Workflow, Troubleshooting

### 1.5.2

- **Kimai `log` Bugfix:** Timezone-Suffix der API-Antwort (`+0200`, `+02:00`, `Z`) wird jetzt generisch per Regex abgestreift — `fromisoformat()` schlug bei `+0200` (ohne Doppelpunkt) fehl

### 1.5.1

- **Kimai `log` Subcommand:** One-Shot-Buchung — Shortcut-Aufloesung, Zeitberechnung und Timesheet-Anlage in einem Call. Akzeptiert `--shortcut` oder `--project`/`--activity`. Duration-Formate: Dezimalstunden (`0.5`), Minuten (`30m`), gemischt (`1h30m`)
- **Kimai Shortcuts:** Format umgestellt auf flaches JSON (`"key": [pid, aid, "Label"]`, eine Zeile pro Eintrag). Workflow nutzt grep statt Voll-Read. Migrationshinweis fuer bestehende Installationen

### 1.5.0

- **PHP-Formatting-Skill:** Neuer Skill fuer PHP-Code-Formatierung nach PSR-2 mit azedo-Anpassungen (Tabs, Leerzeilen um Kontrollstrukturen/Kommentarbloecke/Methoden)

### 1.4.3

- **Kimai SKILL.md:** Aufbau von `kimai-shortcuts.json` dokumentiert (Keys, Felder, Beispiel) — verhindert Raten auf neuen Installationen

### 1.4.1

- **Kimai Shortcuts:** Pfad von `kimai-shortcuts.json` nach `.claude/kimai-shortcuts.json` verschoben (konsistent mit projektspezifischer `.claude/`-Konfiguration)

### 1.4.0

- **Kimai Shortcuts:** Projekt/Aktivitaets-Lookup ueber `.claude/kimai-shortcuts.json` im Arbeitsverzeichnis statt vollstaendiger `instance.json`. Haeufige Kombinationen werden als kompakte Key-Value-Paare gespeichert, neue Kombinationen automatisch ergaenzt. Fallback auf `instance.json` bei unbekannten Projekten.

### 1.3.2

- **Kanboard SKILL.md:** Hinweis ergaenzt — "erledigt" = move-task in Spalte "erledigt", close-task nur nach Rueckfrage

### 1.3.0

- **Ripgrep-Skill:** Referenz-Skill fuer `rg` uebernommen von [ratacat/claude-skills](https://github.com/ratacat/claude-skills). Quick Reference, Regex-Patterns, Common Patterns, Performance-Tipps.

### 1.2.0

- **Envato-Skill:** Neuer Skill fuer Envato Market (ThemeForest, CodeCanyon) — Kaeufe auflisten, Items herunterladen, suchen, Details anzeigen (8 Subcommands)
- **CR-Kontext:** Kanboard `cr` Subcommand laedt Tasks als aktiven Kontext, Commit-Messages und Kimai-Beschreibungen werden mit `CR{id}: ` prefixed
- **.env Fallback:** Kanboard und Kimai suchen `.env` jetzt auch im Home-Verzeichnis (`~/.env`) als Fallback
- **Kimai:** Neue Eintraege werden zeitlich an den letzten heutigen Eintrag angeschlossen

### 1.1.0

- **Non-Admin-Support:** Kanboard und Kimai funktionieren jetzt mit persoenlichen API-Tokens (ohne Admin-Rechte)
- **Kanboard:** Auth-User konfigurierbar via `KANBOARD_USER` in `.env` (Default: `jsonrpc`)
- **Kanboard:** `setup` erkennt die Benutzerrolle (`getMe`) und speichert sie in `instance.json`
- **Kanboard:** Non-Admins: `getMyProjects` statt `getAllProjects`, Projektmitglieder via `getProjectUsers`
- **Kanboard:** `resolve_user` nutzt `instance.json`-Cache statt Admin-API-Call `getUserByName`
- **Kimai:** `setup` erkennt Admin-Rolle via `/users/me` und speichert `is_admin` in `instance.json`
- **Kimai:** Non-Admins: `GET /users/me` statt `GET /users`
- **Versionierung** eingefuehrt: `VERSION`-Datei im Repo-Root, `# version` Kommentar in Scripts

**Update:** Nach `git pull` einmal `setup` fuer Kanboard und Kimai ausfuehren. Die Setup-Befehle muessen aus dem Arbeitsverzeichnis mit der `.env` ausgefuehrt werden:

```bash
cd ~/.claude/azedo-skills && git pull
cd /pfad/zum/arbeitsverzeichnis   # dort wo die .env liegt
python3 ~/.claude/skills/kanboard/kanboard setup --default-user <username>
python3 ~/.claude/skills/kimai/kimai setup
```

### 1.0.0

Initiale Version mit Kanboard, Kimai, Swaks und Image-Optimize Skills.
