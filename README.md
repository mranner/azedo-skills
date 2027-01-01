# azedo-skills

Claude Code Skills für das azedo-Team.

## Installation

```bash
git clone https://github.com/mranner/azedo-skills.git ~/.claude/azedo-skills
sh ~/.claude/azedo-skills/install.sh
```

Das Install-Script legt Symlinks an und trägt die nötigen Permissions in `~/.claude/settings.json` ein (Read/Write auf den Skills-Ordner).

## Update

```bash
cd ~/.claude/azedo-skills && git pull
```

`install.sh` richtet beim ersten Lauf einen Git-Hook ein, der neue Skills nach
jedem `git pull` **automatisch** verlinkt und Links auf entfernte Skills
löscht — man muss `install.sh` nach einem
Update also nicht erneut aufrufen.

**Ältere Installationen ohne Hook:** einmalig `sh install.sh` ausführen,
danach greift der Automatismus bei jedem weiteren `git pull`.

**Memory prüfen:** Ist der Memory-Index (`MEMORY.md`) eines Projekts größer als
10 KB, nennt ihn der Hook nach dem `git pull`. Dann im genannten Projekt
`/writing-for-agents memory` aufrufen: Claude schlägt vor, welche Einträge ins
Wiki, in einen Skill oder in die `CLAUDE.md` gehören oder überholt sind, und
ändert erst nach Freigabe. Jedes Projekt hat je Rechner ein eigenes Memory.

Nach einem Update ggf. `setup` erneut ausführen, damit `instance.json` aktualisiert wird.

**Ab v1.1.0:** `setup` muss nach dem Update einmal ausgeführt werden — die `instance.json` enthält jetzt die Benutzerrolle (Admin/Non-Admin) für die API-Aufrufe.

## Skill-Liste und Kontextbudget

Die Skill-Liste im Kontext hat ein Zeichenbudget von rund 1 % des
Kontextfensters. Läuft sie über, verlieren die **am seltensten genutzten** Skills
ihre Description und lassen sich nur noch per `/name` aufrufen. Die
Nutzungszahlen führt jeder Host für sich (`~/.claude.json`, `skillUsage`) -
ohne gleiche Einstellungen fallen auf jedem Rechner andere Skills weg.

`install.sh` trägt deshalb auf jedem Rechner dieselben `skillOverrides` in
`~/.claude/settings.json` ein, auch nach jedem `git pull`. Die Liste steht dort
unter `wanted`. Ein vorhandener Eintrag bleibt unverändert; wer die Description
eines Skills behalten will, setzt ihn auf `"on"`.

**Skill-Sync aus claude.ai:** `install.sh` setzt außerdem `"syncClaudeAiSkills": false`,
wenn der Schlüssel fehlt. Claude Code lädt dann im Terminal keine Skills mehr aus dem
claude.ai-Konto: weder die von Anthropic (`docx`, `xlsx`, `pdf`, `deep-research` usw.) noch
selbst angelegte. In claude.ai und der Desktop-App bleiben sie. Die schon geladenen
wandern beim nächsten Start nach `~/.claude/skills/.trash`. Wer den Sync behalten will,
trägt `true` ein.

Für Office-Dateien bleibt `document-skills@anthropic-agent-skills` abgeschaltet
installiert und wird bei Bedarf über `/plugin` eingeschaltet. Aktualisieren:

```bash
claude plugin marketplace update anthropic-agent-skills
claude plugin update document-skills@anthropic-agent-skills
```

**Slack ohne Plugin:** Senden, Lesen und Suchen kommen vom Slack-Server, die 12 Skills
des Plugins füllen nur die Liste. Ist `slack@claude-plugins-official` eingeschaltet, bindet
`install.sh` den Server einmalig direkt ein und schaltet das Plugin ab. Bis zur neuen
Anmeldung fehlt Slack auf diesem Rechner. Neuer Rechner:

```bash
claude mcp add -s user -t http --client-id 1601185624273.8899143856786 --callback-port 3118 slack https://mcp.slack.com/mcp
```

- Anmelden: in Claude Code `/mcp` -> `slack` -> Authenticate.
- Auf FreeBSD stürzt Claude Code 2.1.337 in diesem Menü ab (`Bun.peek` fehlt im Port).
  Dort Claude „melde mich bei Slack an" sagen, den Link im Browser öffnen und die Adresse
  der nicht ladenden `localhost:3118`-Seite gleich in den Chat einfügen, der Vorgang läuft ab.
- Zurück zum Plugin: `claude mcp remove -s user slack`, dann
  `claude plugin enable slack@claude-plugins-official`. `install.sh` stellt danach nicht
  erneut um (Merker `~/.claude/.azedo-slack-direkt`).
- Die Tools heißen jetzt `mcp__slack__…` statt `mcp__plugin_slack_slack__…`; eigene
  `permissions`-Regeln anpassen.

- Zuerst die Description kürzen. `name-only` nur für Skills, die ein
  Wiki-Verweis, ein Router (`wp-azedo`) oder ein ausdrückliches `/name` lädt:
  ohne Description greift ein Skill nur noch, wenn schon sein Name den Fall
  verrät (`lit` für „PDF nach Markdown" tut das nicht). `user-invocable-only`
  und `off` blenden den Skill auch für das Modell aus.
- Plugin-Skills erfasst `skillOverrides` nicht; sie lassen sich nur als ganzes
  Plugin abschalten (`/plugin`). Abgeschaltet sind `hcloud@hcloud-skills` und
  `document-skills@anthropic-agent-skills`. `skill-creator@claude-plugins-official`
  deinstallieren, `document-skills` enthält denselben Skill.
- Die offiziellen WordPress-Code-Skills (`wp-block-development` usw.), `wp-nf`,
  `wp-pys`, `wp-rcb`, `wp-rest` und `novamira` bleiben über `wp-azedo` erreichbar, der sie im Body namentlich
  weiterleitet. Die Description von `novamira` deckt jede WordPress-Aufgabe ab
  und konkurriert sonst mit `wp-cli` und `wp-rest`.
- Auf FreeBSD-Servern (ohne Desktop und Chrome) setzt `install.sh`
  `"claude-in-chrome"` und `"computer-use"` auf `"off"`, auf allen anderen
  Rechnern `"computer-use"` auf `"name-only"`.
- Host-eigene Skills außerhalb dieses Repos von Hand eintragen, am Mac
  `"whatsapp-desktop": "name-only"`.
- Fremde Skills, die ein azedo-Skill ersetzt, entfernen statt nur abschalten -
  am Mac lag noch `wordpress-pro` neben `wp-azedo`. Die offiziellen
  WordPress-Skills gehören auf jeden Host, siehe [wp-azedo](#wp-azedo).
  Aus dem Marketplace `agent-toolkit` ersetzt `/writing-for-agents refactor`
  das Plugin `agent-md-refactor`, `diagrams` das Plugin `mermaid-diagrams`.
  Entfernen mit `claude plugin uninstall <plugin>@agent-toolkit`, danach
  `claude plugin marketplace remove agent-toolkit`, sobald `claude plugin list`
  kein Plugin daraus mehr zeigt.
- Bei eingeschaltetem Sync ist der Schlüssel in `skillOverrides` der kurze Name
  (`morning`, nicht `anthropic-skills:morning`). Trägt ein eingebauter Skill denselben
  Namen, traf der Override am Mac nur diesen (`computer-use`, 2027-01-01).
- Prüfen: `/context` (Zeile Skills), `claude --debug` warnt bei Überlauf.

## Neue Skills hinzufügen

**Wichtig:** Wird ein neuer Skill angelegt, muss sein Verzeichnisname in die
`for skill in …`-Liste in `install.sh` eingetragen werden. Sonst legt
`install.sh` beim nächsten Lauf keinen Symlink an und der Skill ist nach dem
Update nicht verfügbar.

Alle Skript-Shebangs verwenden `#!/usr/bin/env python3` (minor-version-
unabhängig); ein neuer Skill sollte das ebenso halten.

## Skills umbauen

Wird eine große `SKILL.md` in `references/` aufgeteilt, brechen relative
Verweise still - kein Fehler beim Laden, das Modell folgt dem Verweis erst im
Einsatz ins Leere:

- **Anker** wie `[Abschnitt](#schreibregeln)` zeigen weiter auf die eigene
  Datei, obwohl der Abschnitt jetzt in einer anderen liegt. Nach dem Verschieben
  auf die Dateiform umstellen: `remote-wikis.md#…`, `../SKILL.md#…`.
- **Relative Pfade** gewinnen oder verlieren eine Ebene: `@references/x.md` wird
  aus `references/` heraus zu `@x.md`, `../anderer-skill/SKILL.md` zu
  `../../anderer-skill/SKILL.md`.
- **Beispiele beim Verdichten nicht neu formulieren**, sondern übernehmen oder
  weglassen. In 1.48.0 entstand so ein Aufrufbeispiel
  (`python3 "$SKILL_DIR/scripts/wiki" query …`) für ein Script, das es nie gab.

Nach jedem Umbau alle `*.md` gegen die vier Verweisarten prüfen: Datei-Links,
Anker, `@`-Includes und `$SKILL_DIR/`-Pfade. Platzhalter in Beispielen
(`[Link](url)`, `@/pfad/zu/datei.md`) und zur Laufzeit angelegte Verzeichnisse
(`$SKILL_DIR/.tmp/`) sind dabei erwartbare Fehlalarme.

## Skills

### kanboard

Verwaltet Tasks auf einer Kanboard-Instanz via JSON-RPC API. Unterstützt:

- Tasks erstellen, anzeigen, ändern, verschieben (auch projektübergreifend), öffnen/schließen
- Tasks löschen (`remove-task`, nicht umkehrbar — ohne `--force` nur Vorschau mit Titel und Abbruch)
- Kommentare lesen, hinzufügen, ändern, löschen
- Dateien anhängen, auflisten, herunterladen, löschen
- Teilaufgaben erstellen, ändern, löschen
- Task-Verbindungen (interne Links) auflisten, erstellen, löschen
- Tags verwalten (`get-tags`/`set-tags`/`add-tag`/`remove-tag`) inkl. Kimai-Verknüpfung (`set-kimai`)
- Handoff-Feld setzen/auslesen/entfernen (TaskHandoff-Plugin, Volltext-Markdown pro Task)
- Projekte, Spalten und User auflisten
- Projekt-Verwaltung: Projekte anlegen, Mitglieder/Rollen verwalten, Owner setzen
- Tasks suchen (`search`, Stichwort/Query projektübergreifend) und eigene offene Tasks (`my-tasks`)
- `get-task` liefert zusätzlich Klarnamen (Spalte, Owner, Swimlane) neben den IDs
- `cr` lädt Beschreibung, Änderungszeitpunkt, Handoff, Tags/Kimai-Kontext und Kommentar-/Anhang-Zähler
- Neue Tasks fallen ohne `--owner` auf den `default_user` zurück

**Voraussetzungen:** Python ≥ 3.11

**Setup:** Eine `.env`-Datei mit `KANBOARD_URL` und `KANBOARD_TOKEN` im Arbeitsverzeichnis anlegen (oder Pfad via `KANBOARD_ENV` setzen; ohne beides - und bei einem projektlokalen `.env` ohne `KANBOARD_*`-Schlüssel - gilt `~/.env`, eine Konfiguration für alle Projekte). Vorlage:

```
KANBOARD_URL=https://example.com/kanboard/jsonrpc.php
KANBOARD_TOKEN=dein-api-token
KANBOARD_USER=dein-username
```

`KANBOARD_USER` ist optional — ohne Angabe wird `jsonrpc` (Admin-API-User) verwendet. Für persönliche API-Tokens den eigenen Kanboard-Usernamen eintragen.

Dann einmalig `setup` ausführen (aus dem Arbeitsverzeichnis mit der `.env`):

```bash
python3 ~/.claude/skills/kanboard/kanboard setup --default-user <username>
```

**Trigger:** `/kanboard` oder natürliche Sprache wie "leg mir ein Ticket an", "ins Kanboard eintragen". Kurzform zum Anlegen: `/kanboard new [[<user>@]<projekt>] <text>` (auch `neu`).

### kimai

Zeiterfassung über die Kimai REST API. Unterstützt:

- Zeiteinträge: auflisten, anzeigen, anlegen, ändern, löschen, duplizieren, exportieren
- Laufende Timer: starten, stoppen, neustarten, aktive anzeigen
- Projekte, Aktivitäten, Kunden: CRUD (anlegen, anzeigen, ändern, löschen)
- User und Tags auflisten/verwalten
- Teams: anlegen, ändern, löschen
- Externe Stunden importieren (ersetzt `kimai_stunden.py`)
- Shortcuts in `.claude/kimai-shortcuts.json` ergänzen (`add-shortcut`)
- Offene (nicht exportierte) Stunden seit einem Stichtag je Kunde und Monat (`open-hours`)

**Voraussetzungen:** Python ≥ 3.11

**Setup:** Eine `.env`-Datei mit `KIMAI_HOST` und `KIMAI_TOKEN` im Arbeitsverzeichnis anlegen (oder Pfad via `KIMAI_ENV` setzen; ohne beides — und bei einem projektlokalen `.env` ohne `KIMAI_*`-Schlüssel — gilt `~/.env`). Vorlage:

```
KIMAI_HOST=https://kimai2.example.com
KIMAI_TOKEN=dein-api-token
```

Dann einmalig `setup` ausführen (aus dem Arbeitsverzeichnis mit der `.env`):

```bash
python3 ~/.claude/skills/kimai/kimai setup
```

**Trigger:** `/kimai` oder natürliche Sprache wie "wieviele Stunden habe ich diese Woche", "Zeiteintrag anlegen".

### jira

Jira über die REST API — sowohl selbst-gehostetes **Data Center/Server** (`/rest/api/2/`, PAT-Bearer, Plaintext/Wiki-Markup) als auch **Cloud** (`*.atlassian.net`, `/rest/api/3/`, Basic-Auth `email:token`, ADF-Bodies). Mehrere Instanzen als benannte Profile in `~/.claude/jira.json`, Ziel-Instanz per Projekt-Routing aus dem Issue-Key (die `projects`-Liste der Instanz entscheidet) oder `--instance`:

- Lesen: `search` (JQL, Paginierung DC `--start` / Cloud `--token`), `issue`, `comments` (mit Kommentar-id), `transitions`, `attachments`, `download`, `users` (Nutzersuche → accountId bzw. Username)
- Schreiben: `comment`, `comment-edit` (bestehenden Kommentar überschreiben), `transition` (dry-run, erst mit `--yes`), `assign`, `describe`, `subtask`, `attach`
- `@[<schlüssel>]` im Body wird zur echten Erwähnung: Cloud als ADF-`mention`-Knoten, DC als `[~username]`. Schlüssel ist E-Mail (eindeutig, bevorzugt), accountId/Username oder Anzeigename — bei mehreren Treffern bricht der Skill mit Kandidatenliste ab, statt zu raten
- ADF ↔ Plaintext transparent: beim Lesen verflacht, beim Schreiben aus Plaintext aufgebaut

**Voraussetzungen:** Python ≥ 3.11, DC: Personal Access Token; Cloud: API-Token von id.atlassian.com + Account-E-Mail. Config `~/.claude/jira.json` (Vorlage: `jira/jira.json.example`), alternativ `JIRA_CONFIG=`.

**Trigger:** `/jira` oder natürliche Sprache wie "schau in Jira", "welchen Status hat PROJ-…", "kommentier das Ticket".

### imap

Posteingang-Triage über mehrere IMAP-Konten — das Gegenstück zu `swaks`. Unterstützt:

- Zugangsdaten aus der `~/.muttrc` (`account-hook`), keine zweite Credential-Datei; Backticks und
  `source` werden ausgewertet, also auch `imap_pass=` aus einem Keystore
- Mails auflisten (`list`, ohne Konto über alle Konten, `--unseen`/`--since`) und lesen (`read`)
- Server-Suche in `list` nach Betreff, Absender, Empfänger und Zeitraum (`--subject`, `--from`, `--to`,
  `--date-from`/`--date-to`) über den ganzen Ordner, `-n 0` liefert alle Treffer
- Übergroße Mails finden: `list --larger 10M --sort size`, über mehrere Ordner (`-f` mehrfach) oder
  `--all-folders`
- `fetch` holt einen Stapel Mails mit **einem** Login (`--uids`/`--uid-file`, `-o` schreibt je UID
  eine Datei) — das lesende Gegenstück zu `batch`
- `quote` erzeugt den Zitatblock für eine Antwort im Thunderbird-Format (`--format text|html`,
  `--width`), löst vorher `format=flowed` auf und liefert per `--json` die Threading-Header
  (`In-Reply-To`, `References`) gleich mit
- `contacts <uid>` sammelt alle Adressen eines Threads (`From`/`Reply-To`/`To`/`Cc` über die
  `References`-Kette, kontoübergreifend, ein SEARCH je Ordner) — der Empfängerkreis einer Antwort
  steht selten vollständig in der letzten Mail
- `find -m <message-id>` löst eine Message-ID zu Konto, Ordner und UID auf (ohne Konto über alle
  Konten, INBOX zuerst); `quote -m` nimmt dieselbe Angabe direkt statt einer UID — UIDs sind
  ordner-lokal, ein fehlendes `--folder` zitiert sonst still die gleichnamige Mail der INBOX
- Gelesen wird mit `BODY.PEEK` — der Ungelesen-Status bleibt unangetastet
- Einsortieren, als Spam markieren, in den Papierkorb (`delete` expunged nie), Flags setzen
- Sonderrollen (`junk`, `trash`, `archive`) statt Ordnernamen, per SPECIAL-USE am Server aufgelöst
- Kopieren und Verschieben **zwischen** zwei Konten (`APPEND` zuerst, Quelle erst danach)
- `batch` führt Aktionen mit einem Login je Konto aus, erst nach Freigabe durch den Nutzer
- `empty-trash -a <konto>` leert den Papierkorb endgültig; ohne `--force` nur Probelauf mit Anzahl
- `append <datei.eml>` legt eine lokale `.eml` in einen Ordner (Default: Gesendet) — die Ablage, die
  `swaks` selbst nicht vornimmt; `\Seen` als Default-Flag, eine schon vorhandene Message-ID
  verhindert den zweiten Eintrag, nach dem Schreiben wird per Message-ID zurückgelesen
- Anhänge auflisten (`attachments`) und herausschreiben (`save-attachment`, per `--name`/`--index`/`--all`,
  ohne `--output` nach `.tmp/`) — Dateinamen RFC-2231/2047-dekodiert, Pfadanteile gestrippt, nichts wird
  überschrieben; Inline-Teile per Default ausgeblendet
- Anhänge aus der Mail im Postfach entfernen (`delete-attachment`) wie Thunderbirds "Löschen" — neue Fassung
  per `APPEND`, Original in den Papierkorb; signierte/verschlüsselte Mails werden abgelehnt

**Voraussetzungen:** `~/.muttrc` mit `account-hook` je Konto (mutt selbst muss nicht installiert sein)

**Trigger:** `/imap` oder natürliche Sprache wie "geh meine Inbox durch", "räum den Posteingang auf".

### swaks

Versendet E-Mails via `swaks` über einen Postfix-Relay. Unterstützt:

- Plain-Text und HTML Body
- Dateianhänge (beliebiger MIME-Type)
- Mehrere Anhänge pro Mail
- Kontakt-Shortcuts (`.claude/swaks-contacts.tsv` — Name-zu-Email-Lookup, optional); bei einer
  Antwort liefert `imap contacts` den Empfängerkreis stattdessen aus dem Thread
- Optionale Default-Signatur (`.claude/swaks-signature.txt`)
- Versand-Defaults (`to`, `from`, `server`, `message_id_domain`) aus `.claude/swaks.json` — projektlokal vor global, Vorlage `swaks.json.example`
- `--verify` prüft die fertige `.eml` vor dem Versand: Prüfsumme (`--expect-sha256`, gegen die
  `--sha-file` aus dem Bau), Markup im HTML-Part und ein Marker aus dem freigegebenen Entwurf
  (`--expect-marker`, gegen den dekodierten Text-Part)
- `--html-file` ist optional — fehlt es, entsteht der HTML-Part aus dem Text (`<p>`/`<br>`)

**Voraussetzungen:** `swaks` installiert, `.claude/swaks.json` mit erreichbarem `server`

**Trigger:** `/swaks` oder natürliche Sprache wie "schick mir das per Mail", "send this to X".

### envato

Envato Market API (ThemeForest, CodeCanyon). Unterstützt:

- Käufe auflisten und filtern
- Kaufdetails via Purchase-Code abrufen
- Gekaufte Items herunterladen (via Item-ID oder Purchase-Code)
- Items auf dem Marktplatz suchen
- Item-Details anzeigen
- Account-Infos abfragen

**Voraussetzungen:** Python ≥ 3.11

**Setup:** Token auf https://build.envato.com/create-token/ erstellen (Berechtigungen: Download purchased items, List purchases). In `.env` eintragen:

```
ENVATO_TOKEN=dein-personal-token
```

**Trigger:** ausschließlich `/envato` (`disable-model-invocation: true`).

### forgejo

Vorhandene **Bare-Repos in eine Forgejo-Instanz übernehmen** und den HTTPS-Zugang dorthin einrichten: `preflight` (Bare-Repo, Arbeitskopie und Zielplatz nebeneinander - ein zurückliegendes Bare-Repo fällt **vor** dem `mv` auf), `adopt` (verschieben, `chown` auf das Owner-Verzeichnis, HEAD vor dem Adopt richten, `POST admin/unadopted`, Gegenprobe), `access-check` (Helper-Scoping messen samt Negativprobe gegen einen fremden Host, Credential-Datei auf Form, Platzhalter und Rechte prüfen - nur Zähler, nie Inhalt), `access-setup` (Helper-Zeiger setzen, Datei mit `--fix-file` in Form bringen, ohne den Wert auszugeben) und `api` für einzelne Aufrufe, etwa neue Repos und Organisationen anlegen. Schreibende Schritte erst mit `--commit`. Jeder API-Aufruf stellt einen **Einweg-Token** aus, benutzt ihn und löscht ihn im selben Script auf dem Zielhost - der Wert erreicht die lokale Kommandozeile nie. `git remote set-url` und Treffer in der Projektdoku bleiben bewusst beim Menschen.

Config `~/.claude/forgejo.json` (Vorlage `forgejo.example.json`, anderer Pfad über `FORGEJO_CONFIG`): `host` (öffentlicher Name der Forge), `forgejo-host`, `ssh` (Befehl als Liste, der dort root wird), `api-user`, `owner` und die Pfade auf dem Host. Lokal läuft das Script nur, wenn es auf dem Forgejo-Host **und** als root sitzt - sonst über `ssh`, auch zum selben Rechner.

**Voraussetzungen:** Python >= 3.9 (stdlib only); auf dem Forgejo-Host `curl`, `sqlite3` und `git`.

**Trigger:** `/forgejo` oder natürliche Sprache wie "nimm das Repo in Forgejo auf", "leg ein Repo oder eine Org in Forgejo an", "der Push in die Forge hängt", "401 trotz frischem Token".

### google-insights

Google Analytics 4 und Google Search Console über einen gemeinsamen Service Account, je Dienst ein Python-Script (stdlib + `cryptography`) und eine Referenz. Weitere Google-Dienste (z. B. Google Ads) kommen nach demselben Muster hier dazu, nicht als eigener Skill.

**`google-analytics`** - lesend mit Scope `analytics.readonly`, schreibend mit `analytics.edit`, Zugriffsverwaltung mit `analytics.manage.users`:

- Accounts und Properties auflisten, Property-Details (Zeitzone, Währung, Branche) und Datenstreams mit Messungs-ID anzeigen
- Property anlegen (auch mit Werten einer bestehenden via `--like`, mit Duplikatprüfung) und Web-Stream anlegen
- Reports: Custom Dimensions, Metrics, Filter, Sortierung, Datumsbereiche
- Realtime: aktive User, aktuelle Seitenaufrufe
- Metadata: verfügbare Dimensionen und Metriken einer Property
- Custom Dimensions auflisten und anlegen — ohne Registrierung sind Event-Parameter über die Data API gar nicht abfragbar, und die Registrierung wirkt **nicht rückwirkend**
- Datenaufbewahrung anzeigen und setzen (GA4-Default sind 2 Monate)
- Tab-separierte oder JSON-Ausgabe

**`google-search-console`** - lesend mit Scope `webmasters.readonly`, schreibend (submit/delete-sitemap) mit `webmasters`:

- Sites/Properties + Berechtigungslevel auflisten
- Search-Analytics: Klicks, Impressionen, CTR, Position nach query/page/country/device/date/searchAppearance, mit Zeitraum und Filter
- URL-Inspection: echter Google-Index-Status je URL (verdict, coverageState, robots, lastCrawlTime, canonical)
- Sitemaps: eingereichte Sitemaps + submitted/indexed URL-Zahlen (`sitemaps`); einreichen (`submit-sitemap`) und entfernen (`delete-sitemap`) mit y/N-Abfrage bzw. `--yes`
- Tab-separierte oder JSON-Ausgabe

**Voraussetzungen:** Python >= 3.11, Package `cryptography` (Installation plattformabhängig, das Script nennt den passenden Weg)

**Setup:** Service Account JSON unter `~/.config/ga4-service-account.json` (anderer Pfad über `GA4_SERVICE_ACCOUNT` bzw. `GSC_SERVICE_ACCOUNT`). In den GA4-Properties als Betrachter hinterlegen, zum Schreiben als **Bearbeiter**, zum Anlegen von Properties als Bearbeiter auf Account-Ebene; in den GSC-Properties als Nutzer, für Sitemaps mit Vollzugriff. Search Console API im GCP-Projekt aktivieren. Dann:

```bash
python3 "$SKILL_DIR/google-analytics" setup
python3 "$SKILL_DIR/google-search-console" setup
```

**Trigger:** `/google-insights` oder natürliche Sprache wie "wie viele Besucher", "GA4 Report", "wie ranken wir", "ist die Seite indexiert".

### meta-ads

Meta (Facebook/Instagram) über die Graph- und Marketing-API, Python-Script (stdlib only):

- Token prüfen: Identität des Systemnutzers, Berechtigungen, Portfolio
- Datasets (Pixel) eines Unternehmensportfolios auflisten, Details und empfangene Events je Typ
- Werbekonten auflisten (eigene und Kunden-Konten), Werbe-Insights pro Konto, Kampagne, Anzeigengruppe oder Anzeige
- Schreibend nur mit `--yes`: Dataset anlegen (mit Duplikatprüfung), Test-Event über die Conversions API senden
- Mehrere Kunden über Profile, je Kunde ein eigener Systemnutzer-Token. Die SKILL.md beschreibt die Einrichtung, die nur in der Oberfläche geht (App, Systemnutzer, Token, erstes Dataset, Domain-Verifizierung)

**Voraussetzungen:** Python >= 3.11

**Setup:** `~/.claude/meta-ads.json` nach der Vorlage `meta-ads.json.example` anlegen, den Token unter dem Namen aus `token_env` in `~/.env` eintragen. Dann:

```bash
python3 "$SKILL_DIR/meta-ads" check
```

**Trigger:** `/meta-ads` oder natürliche Sprache wie "kommen die Pixel-Events an", "leg ein Dataset an", "Meta-Insights".

### monit

M/Monit-Zentrale über die HTTP-API (ab M/Monit 4.4):

- `hosts` - Status aller Hosts, Filter nach LED und Name
- `host` - Dienste eines Hosts, mit `--stats` samt Messwerten
- `events` - aktive Fehler, mit `--all` der ganze Verlauf
- `action` - Dienste starten, stoppen, neu starten, `monitor`/`unmonitor`; ohne `--yes` nur Vorschau

**Setup:** `MMONIT_URL`, `MMONIT_USER`, `MMONIT_PASSWORD` in `~/.env` (oder `.env` im Arbeitsverzeichnis, anderer Pfad über `MMONIT_ENV`). Der Benutzer braucht eine Rolle mit "View", für `action` auch "Service Actions", und kein 2FA.

**Voraussetzungen:** Python >= 3.9 (stdlib only).

**Trigger:** `/monit`; steht als `name-only` in der Skill-Liste.

### image-optimize

Optimiert Bilder für Web-Verwendung. Unterstützt:

- Analyse: Auflösung, Dateigröße und Dateinamen prüfen
- Optimierung: PNG verlustfrei (optipng), JPEG quality-basiert (jpegoptim), progressiv als Default
- Resize: Auflösung skalieren via GraphicsMagick (Seitenverhältnis bleibt erhalten)
- Crop: auf exakte Größe oder Seitenverhältnis zuschneiden (füllen, mittig beschneiden)
- Convert: Format umwandeln inkl. Alpha-Flattening, damit Transparenz im JPEG nicht schwarz wird
- Rename: Dateinamen SEO-freundlich umbenennen (Umlaute, Leerzeichen, Sonderzeichen)
- Web-Pipeline: alle Schritte in einem Durchgang

Bildmaße kommen von `gm`/`magick`; fehlt beides, liest ein eingebauter Header-Parser
(PNG, JPEG, GIF, WebP, BMP, TIFF) sie direkt aus der Datei. `analyze` nennt die
verwendete Quelle.

**Voraussetzungen:** Python ≥ 3.11, `optipng`, `jpegoptim`, für Resize, Crop und Convert
`GraphicsMagick` (oder ImageMagick 7)

**Trigger:** `/image-optimize` oder natürliche Sprache wie "Bilder für Web optimieren", "Bilder komprimieren".

### md2pdf

Rendert Markdown zu einem "schönen" PDF (Typora-naher Look). Pipeline: `pandoc` → self-contained HTML (CSS + SVG inline) → headless Chrome `--print-to-pdf`. Kein LaTeX nötig. Läuft unter macOS, Linux und FreeBSD (Chrome/Chromium-Discovery je OS, Override per `MD2PDF_CHROME`). Unterstützt:

- Tabellen, Code-Blöcke, Blockquotes im GitHub/Typora-Look
- Inline-SVG (z.B. eingebettete ER-Diagramme) scharf im PDF
- PlantUML-Blöcke (```plantuml) via `plantuml` als SVG gerendert (optional, bleiben mit Warnung als Code, wenn `plantuml` oder ein nötiges Graphviz fehlt)
- Mermaid-Blöcke (```mermaid) via `mmdc` als SVG gerendert (optional, degradiert sauber wenn `mmdc` fehlt)
- Optionen `--css <file>` (eigenes Stylesheet) und `--no-mermaid`

**Voraussetzungen:** `pandoc` (Pflicht), Chrome/Chromium (Pflicht), `bash`; optional `plantuml` für PlantUML und `mmdc` (`@mermaid-js/mermaid-cli`) für Mermaid

**Aufruf:** `"$SKILL_DIR/md2pdf" <input.md> [output.pdf]`

**Trigger:** `/md2pdf` oder natürliche Sprache wie "mach ein PDF draus", "Markdown zu PDF", "Doku als PDF exportieren".

### diagrams

Diagramme als Text mit PlantUML: Netzplan, Verkabelung und Topologie (Deployment-Diagramm, nwdiag für VLAN- und IP-Pläne), Abläufe, Sequenzen und Datenbankschemas. Mermaid auf ausdrücklichen Wunsch oder als Fallback, wenn `plantuml` fehlt oder das Ziel nur Mermaid rendert. Bringt eine Vorlage `vorlage-topologie.puml` mit festen Farben, Symbolen, Kantenstil (gestrichelt nur für Funk) und Legende sowie die Stolperfallen beim Rendern. Ersetzt das Plugin `mermaid-diagrams`.

**Voraussetzungen:** `plantuml` (Java; für Deployment-Diagramme und Datenbankschemas Graphviz oder `!pragma layout smetana`), für Mermaid `mmdc` (`@mermaid-js/mermaid-cli`)

**Trigger:** `/diagrams` oder natürliche Sprache wie "zeichne den Netzplan", "mach ein Ablaufdiagramm".

### lit

Die Gegenrichtung zu `md2pdf`: wandelt Dokumente über das CLI [liteparse](https://github.com/run-llama/liteparse) (Rust, Apache-2.0) nach Markdown, Text oder JSON. PDFs und Bilder direkt, Office-Formate über LibreOffice. Lokal, ohne Cloud, ohne ML-Modelle, Tesseract-OCR einkompiliert — ein PDF mit intaktem Textlayer dauert Millisekunden.

- `--no-ocr` als Default; OCR verschlechtert bei Textlayer-PDFs die Struktur, und `is-complex` ist als Entscheidungshilfe unzuverlässig
- Kontext-Disziplin: einmal in eine Datei parsen und diese durchsuchen, statt je Suche neu zu extrahieren
- Installation für FreeBSD (Linux-Binary über den Linuxulator, kein Port vorhanden), Linux und macOS — inklusive der passenden `libpdfium`, die per `dlopen` nachgeladen wird und dem Release-Tarball nicht beiliegt
- Fallstricke dokumentiert: SIGPIPE-Panic bei `| head`, Nachladen der `traineddata` beim ersten OCR-Lauf, harter Abbruch bei Office ohne LibreOffice

**Voraussetzungen:** `lit` im PATH (Installationsanleitung im Skill); optional LibreOffice für DOCX/XLSX/PPTX

**Aufruf:** `lit parse --no-ocr --format markdown -o <out.md> <datei>`

**Trigger:** `/lit` oder natürliche Sprache wie "mach aus dem PDF eine Markdown-Datei", "wandle die Datei in MD um". Bewusst **kein** Trigger auf bloßes Lesen eines PDFs.

### php-formatting

PHP-Code-Formatierung nach PSR-2 mit azedo-spezifischen Anpassungen. Kein eigenes Script, reine SKILL.md mit:

- PSR-2 Grundregeln als Basis
- Tabs statt Spaces (Ausnahme: bestehende Dateien mit Spaces bleiben bei 4 Spaces)
- Leerzeilen um Kontrollstrukturen (`if`, `for`, `foreach`, etc.)
- Leerzeilen um Kommentarblöcke und DocBlocks
- Leerzeilen nach Methoden-/Funktionsdeklarationen
- Neue Methoden alphabetisch zwischen die Nachbarn, Hook-Registrierungen nach Hook-Namen sortiert

**Trigger:** `/php-formatting` oder natürliche Sprache wie "formatiere den PHP Code". Wird automatisch angewendet wenn PHP-Code erstellt oder geändert wird.

### wp-azedo

Einstieg und Routing für jede WordPress-Aufgabe. Macht selbst keine WordPress-Arbeit, sondern klärt zwei Fragen und leitet weiter:

- **Wo liegt die Site?** Umgebung, Zugang und Repo über das Infra-Wiki statt Host abklopfen
- **Was ist die Aufgabe?** Routing-Tabelle: Code (Block-Theme, Blöcke, Patterns, Plugin, REST-Endpunkt, Performance) zu den offiziellen WordPress-Skills, Betrieb und Inhalte zu `wp-cli`, `wp-rest`, `wp-nf`, `wp-pys`, `wp-rcb`, `mainwp`, `novamira`; ersetzt `wordpress-router`
- azedo-Regeln, die in den offiziellen Skills fehlen: kein Docker, `php-formatting` statt WPCS, `eval-file -` wegen des Quotings, kein `--allow-root`, Locale vor Core-Updates, Code in Git und Inhalte in der DB
- `references/`: ACF (Local JSON, Blöcke, Lizenz), Abnahme-Checkliste für Block-Themes, Go-Live-Liste
- **Voraussetzung:** die offiziellen Skills aus `https://github.com/WordPress/agent-skills`, geklont nach `~/.claude/vendor/wordpress-agent-skills` und je Skill nach `~/.claude/skills/` verlinkt (ohne `wordpress-router` und WooCommerce) - `install.sh` richtet sie nicht ein, meldet aber, wenn einer fehlt

**Trigger:** `/wp-azedo` oder vor jeder Arbeit an einer WordPress-Site, einem Theme oder Plugin ("bau ein Theme", "Go-Live vorbereiten").

### wp-cli

Referenz-Skill für `wp` CLI — WordPress-Administration auf FreeBSD-Servern mit Jails. Kein eigenes Script, reine SKILL.md mit:

- Zugriffsmuster für ezjail und iocage (SSH → jexec/iocage exec → sudo -u)
- Datenbank-Operationen: Export, Import, Query, Search-Replace (mit Safety-Workflow)
- Code-Ausführung im WordPress-Kontext: `wp eval`, `wp eval-file`, `$wpdb`-Workaround
- Quick Reference: Plugins, Themes, Users, Options, Cache, Cron, Core, Wartung
- Bulk-Operationen, Multisite, Performance-Flags, Troubleshooting

**Trigger:** Wird automatisch geladen bei wp-cli-Befehlen und WordPress-Administrations-Aufgaben.

### wp-sync-dev

Synchronisiert WordPress-Plugins und -Themes zwischen Produktions-Installationen (in FreeBSD-Jails) und der DEV-Umgebung via rsync. Bidirektional: Prod → DEV und DEV → Prod. Kein eigenes Script, reine SKILL.md mit:

- Pfad-Schema für DEV und Prod (iocage/ezjail); DEV-Host und Jail-Name kommen aus dem Infra-Wiki, nicht aus dem Skill
- rsync-Befehle in beide Richtungen
- Permissions: DEV immer `www:<gruppe>` 775/664, Prod an bestehender Installation orientieren
- Aufräumen von macOS-Artefakten (._*, .DS*)

**Trigger:** ausschließlich `/wp-sync-dev` (`disable-model-invocation: true`).

### mainwp

MainWP Dashboard — WordPress-Sites netzwerkübergreifend verwalten.
Generischer Abilities-Executor: 5 Subcommands für beliebige MainWP-Abilities.

- Sites auflisten, Details anzeigen
- Updates prüfen und installieren
- Plugins/Themes verwalten (aktivieren, deaktivieren, installieren, löschen)
- Clients und Tags organisieren
- Batch-Operationen mit Job-Polling

**Voraussetzungen:** Python >= 3.11

**Voraussetzungen:** Python >= 3.11

**Setup:** WordPress Application Password und REST API v2 Key auf dem Dashboard-Host. In `.env` eintragen:

```
MAINWP_HOST=https://dashboard.example.at
MAINWP_USER=<wp-username>
MAINWP_APP_PASSWORD=<xxxx xxxx xxxx xxxx>
MAINWP_V2_CONSUMER_KEY=<consumer-key>
MAINWP_V2_CONSUMER_SECRET=<consumer-secret>
```

Application Password für die Abilities-API (Sites, Updates, Clients). Consumer Key/Secret für die REST API v2 (Tags).

Dann einmalig:

```bash
python3 ~/.claude/skills/mainwp/mainwp setup
```

**Trigger:** `/mainwp` oder natürliche Sprache wie "welche Sites haben Updates", "installiere Updates auf allen Sites".

### wp-pys

Referenz-Skill für PixelYourSite Pro Event-Verwaltung in WordPress-(Multi-)Sites per WP-CLI. Kein eigenes Script, reine SKILL.md mit PHP-Snippets:

- Datenmodell: `pys_event` CPT, `wp_{blog}_pys_options`, serialisierte Meta-Felder
- Events auflisten, Plugin-Config lesen und einzelne Optionen setzen, Pixel-Ziele aktivieren
- Events klonen, Trigger ändern (CSS-Click, Ninja Forms)
- Verifizieren (Trigger-Deserialisierung prüfen), Backup/Restore
- Ninja-Form-IDs nachschlagen (site-spezifisch bei Multisite)
- Fallstricke: `wp_slash()` bei Triggers, `$args[]` statt Env-Vars, login-gated Formulare, Consent mit Real Cookie Banner

**Trigger:** `/wp-pys` oder natürliche Sprache wie "PYS Events auflisten", "GA4 Event einrichten", "PixelYourSite".

### wp-rcb

Real Cookie Banner (auch Pro) per WP-CLI. `rcb.php` läuft per `wp eval-file -` über STDIN auf dem Server und ruft die Export-/Import-Klassen von RCB direkt auf; das lokale Script `rcb` baut die Payload, liest das Frontend und vergleicht:

- Lesen: Dienste, Content Blocker, Banner-Links, Einstellungen, Revisionen, Export
- Frontend: welche Dienste eine Seite mit welchem Code ausliefert (`base64-encoded:` dekodiert)
- Vergleich zweier Sites per Export oder Einstellungen
- Consent-Test im Browser (Playwright, Mac/Linux): fremde Hosts, `gcs=` und Cookies ohne Einwilligung, nach „nur essenzielle“, nach „alle akzeptieren“
- Schreiben mit Vorschau und automatischer Sicherung: Import (Duplikat- und Versionsprüfung, Cookie-Hosts auf die Ziel-Domain), Code-Felder, Einstellungen, Cache

**Trigger:** `/wp-rcb` oder natürliche Sprache wie "welche Dienste hat der Cookie-Banner", "übertrag den Cookie-Banner auf die andere Seite".

### wp-nf

Referenz-Skill für Ninja-Forms-Administration in WordPress-(Multi-)Sites per WP-CLI (FreeBSD-Jail). Kein eigenes Script, reine SKILL.md mit PHP-Snippets, verifiziert an NF 3.14.8, das Anlegen aus Definition an 3.15.5:

- Datenmodell + Footguns: `nf3_forms`/`nf3_fields`/`nf3_field_meta`, `element_class` liegt in der Meta-Tabelle (keine `settings`-Spalte); Render-Quelle ist der Form-Cache (`nf3_upgrades`), `use_cache()` hart `true`
- Ein Feldwert liegt an **vier** Stellen: Meta, Form-Cache, Legacy-Spalte `nf3_fields.default_value` und WPML-Quellstring in `icl_strings` — die letzten beiden schreibt die Model-API nicht mit
- Der Form-Cache ist **PHP-serialisiert**, nicht JSON (`unserialize()`; `json_decode()` liefert still `null` und erzeugt Fehlalarme), Keys `id`/`fields`/`actions`/`settings`
- Formulare auflisten + Titel→ID-Mapping (native `wp ninja-forms list` oder Snippet), Felder + Settings dumpen (Model-API)
- `element_class`/HTML-Link-Klasse setzen — Backup (Form-Export) → Write → Cache invalidieren → Verify
- Export (`.nff`, Backend-identisch) und Anlegen aus Definition über die Model-API: Backup, Wiederherstellen und Klonen zwischen Subsites; `import_form()` per CLI lässt die Felder leer (Hintergrundprozess läuft nicht an)
- WPML-Falle beim Write: `save()` kann die `parent_id` ändern und das Feld ins Quellformular verschieben — `parent_id` vor/nach jedem Write prüfen, Rücksetzen per direktem `UPDATE` (dort sitzt kein Hook), Caches beider Formulare neu bauen; dazu die Abwägung Model-API gegen direktes SQL
- `update_setting('label', …)` schreibt die Spalte `nf3_fields.label` und lässt die gleichnamige Meta-Zeile alt stehen — dieselbe Drift, nur mit vertauschten Rollen
- Preflight/Verify: Drift über alle vier Ablagen prüfen (Signatur des stillen „geändert, ändert sich nichts"-Fehlers) inkl. Nachzieh-UPDATEs, plus `parent_id` und Feldzahl je Formular als fünfte Prüfgröße
- Diagnose-Muster PYS-CSS-Click ↔ NF-`element_class` (Cross-Link zu wp-pys)
- Übersicht der nativen `wp ninja-forms`-Extension und ihrer Grenzen (kein Export/Import, keine Settings-Details)

- Aufteilung: Kern in der SKILL.md (Zugriff, Datenmodell, Write-Ablauf, Diagnose), Ausführungsrezepte in `references/` (`snippets-read.md`, `wpml-writes.md`, `preflight.md`, `export-import.md`)

**Trigger:** `/wp-nf` oder natürliche Sprache wie "Ninja Forms Feld", "element_class setzen", "Formular exportieren/importieren".

### wp-rest

Pflegt WordPress-Inhalte über die REST-API (`/wp-json/wp/v2/`) mit einem Application Password statt Shell-Zugang. Eigenes Python-Script, stdlib-only:

- Beiträge, Seiten und wiederverwendbare Blöcke: auflisten, lesen, anlegen, einzelne Felder ändern, Status setzen, löschen (`--yes` nötig, sonst Dry-Run)
- Medien: Upload als Binary-Body mit `Content-Disposition`, damit der Dateiname zum Slug wird; Titel, Alt-Text, Caption und Beitragszuordnung
- Kategorien und Schlagworte auflisten, anlegen und zuweisen (Namen statt IDs, `--create` legt fehlende an)
- Templates, Template-Parts und Global Styles von Block-Themes (`styles.css` einzeln setzbar)
- WooCommerce generisch über `/wc/v3/` (`products`, `orders`, `customers`, ...), optional mit eigenen Consumer-Keys
- `request` als Escape-Hatch für jeden weiteren Endpunkt (`settings`, `block-types`, `navigation`, ...)
- Fallstrick fest eingebaut: gelesen wird mit `context=edit`, weil `content.rendered` die Block-Kommentare verliert
- Abgrenzung zu `wp-cli`: Cache, Plugins, Datenbank, Theme-Dateien und Customizer-CSS von Classic-Themes kann die REST-API nicht

Profile in `~/.claude/wp-rest.json` (Muster wie `jira`; `WP_REST_CONFIG` überschreibt den Pfad): `instances` als Objekt mit `url`, `user`, `app_password`, optional `wc: {key, secret}` und `aliases`. Über die Aliasse bzw. den Host der `url` wählt `--instance www.example.org` die Instanz, ohne den Profilnamen zu kennen; sonst greift `default`.

**Voraussetzungen:** Python >= 3.9, stdlib only. Pro Site ein Application Password (WordPress: Benutzer > Profil > Anwendungspasswörter).

**Trigger:** `/wp-rest` oder natürliche Sprache wie "leg einen Beitrag an", "lad das Bild hoch", "setz die Seite auf publish", "Produkt in WooCommerce".

### wiki

LLM Wiki-Verwaltung für strukturierte Dokumentation. Unterstützt **mehrere Wikis** mit je eigenem Entity-Modell (Infra `azedo`: Server/Service/Access/Site/Procedure; Projekt-Wikis abweichend). Zwei Scripts (`lint-wiki.py`, `audit-wiki.py`), sonst reine SKILL.md mit Subcommands:

- init: neues Wiki-Unterverzeichnis anlegen (inkl. Default-`wiki-schema.json`)
- ingest: Quellen ins Wiki aufnehmen (nach raw/, immutable)
- compile: Quellen zu Wiki-Entities verarbeiten (erlaubte Typen laut Wiki-`CLAUDE.md`)
- harvest: Erkenntnisse der Sitzung durch den Aufnahmefilter schicken und als Vorlage zeigen (inkl. der verworfenen mit Grund); schreibt erst nach Freigabe
- query: Fragen gegen das Wiki beantworten
- lint: strukturelle Prüfung (Frontmatter, tote Links, Konnektivität, Namenskonventionen, Datum in Überschriften); `--check-remotes` verifiziert Remote-Pointer per SSH
- audit: aufgeblähte und historienlastige Artikel finden (Zeilen relativ zum p90 des eigenen Entity-Typs, Historie-Dichte, prozeduraler Inhalt in erzählenden Entities); bewertet statt zu prüfen, Exit immer 0
- refactor: eine Entity abschnittsweise einordnen (bleibt / gehört in eine Procedure / überholte Historie / Duplikat) und einen Umbauvorschlag vorlegen; schreibt nichts ohne Freigabe
- status: Überblick über Wiki-Zustand
- handoff: aus lokalen Erkenntnissen eine ingest-fertige Note für ein Remote-Wiki erzeugen (manueller Ingest auf dem Zielhost)

Ziel-Wiki per Präfix wählen: `/wiki cris:query "…"`; ohne Präfix gilt `azedo` (Default). Die Wiki-Root wird projekt-relativ aufgelöst (`wiki/<name>/` relativ zum Projekt-Root), nicht über einen absoluten Home-Pfad — portabel über Maschinen/Checkout-Orte. Das Entity-Modell (erlaubte Typen + Pflichtfelder) liest der Linter aus `<wiki-root>/wiki-schema.json`, mit Infra-Default als Fallback.

**Remote-Wikis (read-only):** Ein Wiki auf einem anderen Host kann per SSH read-only abgefragt werden — ohne lokale Kopie, ohne Sync. Definiert in `wiki-remotes.json` (`{name: {host, path}}`) - benutzerweit unter `~/.claude/`, projektlokal unter `<projekt>/.claude/`, in dieser Reihenfolge je Key gemergt; `scripts/wiki_remotes.py list` zeigt sie mit Herkunft, `add <name> <host>:<pfad> [--home]` trägt einen ein; `query`/`status` lesen dann per `ssh <host> "cat/grep …"`, schreibende Subcommands sind für Remotes gesperrt. Aus einem lokalen Wiki auf eine Remote-Entity verweisen: `[[<remote>:<slug>]]` (gültiger Pointer, kein toter Link, wenn `<remote>` bekannt). Neue Erkenntnisse für ein Remote-Wiki liefert `<remote>:handoff` als Outbox-Note (`.claude/wiki-outbox/`) zum manuellen Ingest auf dem Zielhost — kein Remote-Write.

Referenzen: Frontmatter-Schemas, Compilation-Guide, Cross-Referencing-Regeln.

**Trigger:** `/wiki` oder natürliche Sprache wie "trag das ins Wiki ein", "was steht im Wiki zu X".

### wetter

GeoSphere Austria Wetterdaten für Österreich. Python-Script (stdlib only, keine pip-Dependencies, keine Auth):

- forecast: Stundenvorhersage (AROME `nwp-v2-1h-1km`, ~60 h), pro Tag Min/Max, Niederschlag, Böen + 3-stündliche Zeilen
- nowcast: Nahzeitvorhersage (`nowcast-v1-15min-1km`, ~3 h in 15-Minuten-Schritten)
- warnungen: aktive amtliche Warnungen (Typ, Stufe gelb/orange/rot, Zeitraum, Auswirkungen, Empfehlungen)

Standort per Ortsname (Geocoding via OpenStreetMap/Nominatim, auf AT beschränkt) oder Koordinaten `lat,lon`. Alle Zeiten in Europe/Vienna. `--json` für Rohdaten.

Die Kontaktadresse in der User-Agent-Zeile (von Nominatim gewünscht) kommt aus `WETTER_CONTACT` oder `contact` in `~/.claude/wetter.json` (Vorlage: `wetter/wetter.json.example`); ohne beides läuft der Skill ohne Kontaktangabe.

**Voraussetzungen:** Python >= 3.11

**Trigger:** `/wetter` oder natürliche Sprache wie "wie wird das Wetter in X", "regnet es morgen in X", "gibt es Wetterwarnungen für X".

### humanizer-de

Deutscher AI-Text-Humanizer: KI-Schreibmuster (KI-Tells) in deutschen Texten auditieren und belegtreu überarbeiten. Vendorisierter Fork von [marmbiz/humanizer-de](https://github.com/marmbiz/humanizer-de) (MIT). SKILL.md + Referenzen + Python-Linter (stdlib only):

- 66 Muster in 10 Kategorien (Referenzkatalog `references/patterns.md`)
- Drei Modi: Locker (Blog/Social), Sachlich (Website/Doku/B2B), Formal (Wissenschaft/Recht)
- Fünf-Pass-Workflow (Triage, Artefakte/Evidenz, Lexik, Struktur, Rhythmus) + optionales QGIR-Gate
- Claim-Lock und Persona-Lock: Quellen, Zahlen, Namen und Aussagen bleiben unverändert
- Linter: `humanizer_audit.py` (Sammelcheck) plus unicode/rhythm/register/evidence/german-pattern-Checks

**Voraussetzungen:** Python >= 3.11

**Lizenz:** MIT (c) Martin Moeller, mit CC BY-SA 4.0 für die aus der deutschen Wikipedia adaptierten Musterbeschreibungen. Basiert auf `blader/humanizer` (MIT). Siehe `humanizer-de/LICENSE`.

**Trigger:** `/humanizer-de` oder natürliche Sprache wie "humanisiere den Text", "klingt nach KI", "entferne die KI-Tells".

### einfache-sprache

Deutsche Texte in Einfache Sprache bringen und auf Verständlichkeit prüfen - messend statt nach Gefühl. Orientiert an DIN 8581-1 (Einfache Sprache) und DIN ISO 24495-1 (Grundsätze verständlicher Sprache). SKILL.md + fünf Referenzen + Python-Linter (stdlib only):

- Drei Zielstufen mit eigenen Zielwerten: `PLAIN` (Fachpublikum), `B1` (Standard), `A2` (Formulare, Merkblätter)
- Lesbarkeitsindizes: Wiener Sachtextformel 1-4, LIX, Flesch in der deutschen Fassung nach Amstad, je mit Ampel gegen die Stufe
- Regel-Linter: Satzlänge/Nebensätze/Passiv/Konjunktiv/Genitivketten/Verbklammer (`sentence_lint.py`), Nominalstil/Funktionsverbgefüge/Amtsdeutsch/Fremdwörter/Begriffsvarianten (`lexicon_lint.py`), Absätze/Überschriften/Listenkandidaten/Anrede/Datumsformate (`structure_lint.py`)
- Sammelcheck `einfache_sprache_audit.py` mit Ampel, priorisierten Hebeln und `--vergleich` für Vorher/Nachher
- Inhaltstreue als Leitplanke: Zahlen, Fristen, Bedingungen und Rechtsfolgen bleiben unverändert; Rechtsbegriffe werden erklärt statt ersetzt
- Abgrenzung zur Leichten Sprache (A1, DIN SPEC 33429) ist Teil des Skills - die verlangt eine Prüfgruppe aus der Zielgruppe und ist kein Werkzeugergebnis

**Voraussetzungen:** Python >= 3.11

**Trigger:** `/einfache-sprache` oder natürliche Sprache wie "schreib das einfacher", "in Einfacher Sprache", "das versteht kein Mensch", "Amtsdeutsch auflösen", "Lesbarkeit prüfen".

### handoff

Fasst die aktuelle Konversation in ein Übergabedokument zusammen, damit ein neuer Agent nahtlos weiterarbeiten kann. Reiner Referenz-Skill (nur SKILL.md, kein Script). Vendorisierter, angepasster Fork von [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) (MIT):

- Ablage im Projektverzeichnis (`docs/` falls vorhanden, sonst Projektstamm)
- Dateiname aus dem Argument: kein Argument → `handoff.md`; Argument ohne `.md` → Fokus **und** Slug (`handoff-<slug>.md`, nichts wird überschrieben); Argument mit `.md` → expliziter Dateiname
- Abschnitt „Empfohlene Skills" im Dokument, keine Duplikate zu bestehenden Artefakten, Redaktion sensibler Daten
- Einlese-Workflow: bestehendes Handoff rekapitulieren, rückfragen, nie eigenständig handeln

**Lizenz:** MIT (c) 2026 Matt Pocock. Siehe `handoff/LICENSE`. azedo-Anpassungen (Deutsch, Ablageort, Dateinamens-Konvention, Einlese-Sektion) in der SKILL.md unter „Herkunft & Lizenz" dokumentiert.

**Trigger:** `/handoff` oder natürliche Sprache wie "erstell eine Übergabe", "fass die Session für den nächsten Agent zusammen".

### wie-bitte

Erklärt die zuletzt gegebene Antwort noch einmal, in Einfacher Sprache. Für den Moment, in dem eine Antwort nicht angekommen ist - auf Nachfrage wird sie sonst meist nur länger, nicht verständlicher. Reiner Referenz-Skill (nur SKILL.md, kein Script). Angelehnt an `wait-what` aus [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/wait-what) (MIT):

- Fester Aufbau: ein Satz Kontext, die Aussage, die Folge für den Nutzer - höchstens acht Sätze
- Sprachregeln auf Stufe `B1` von `einfache-sprache`, aber ohne dessen Messapparat (keine Kennwerte, keine Linter, keine Befundliste)
- Fachbegriffe bleiben stehen und bekommen einen Halbsatz Erklärung, statt ersetzt zu werden
- Gilt immer der **letzten eigenen Antwort**, nie einem mitgeschickten Text; ein Argument benennt nur die Stelle, die nicht getragen hat
- `disable-model-invocation: true` - nur über `/wie-bitte`, sonst kollidiert der Trigger mit `einfache-sprache`

**Lizenz:** MIT (c) 2026 Matt Pocock. Siehe `wie-bitte/LICENSE`. azedo-Anpassungen (Deutsch, B1 statt ASD-STE100, kein Repo-Anker, fester Dreiteiler, Abgrenzung zu `einfache-sprache`) in der SKILL.md unter „Herkunft & Lizenz" dokumentiert.

**Trigger:** nur `/wie-bitte`.

### bridge

Nachrichten zwischen Claude-Code-Sessions über Remote Control, mit einem rudimentären Handshake. `SendMessage` weckt die Gegenseite nur auf - es gibt keine Zustellbestätigung, und ob die andere Session zurückschreibt, ist eine Entscheidung ihres Modells. Der Skill legt die Quittung deshalb in den **Nachrichtentext selbst**:

- Vier Zeilenformen: `[bridge msg=<id> from=... reply=ack]`, `[bridge ack=<id>]`, `[bridge done=<id>] <Ergebnis>`, `[bridge wait=<id>] <was fehlt>`. `ack` (angekommen) und `done` (erledigt) sind getrennt, damit man bei einer langen Aufgabe nicht minutenlang im Ungewissen sitzt; `wait` hält blockierte oder abgelehnte Aufgaben aus `done` heraus
- Kopffelder `reply=none`, `reply=ack;done=objection`, `re=` (Nachtrag), `topic=` und `decision=relayed`; `--reply` ist beim Senden Pflicht; weitergereichte Freigaben für Versand nach außen oder Irreversibles gibt es nicht
- Die Gegenseite braucht den Skill **nicht installiert** - die Anweisung steht im Klartext in der Nachricht. Ein Protokoll, das auf beiden Seiten konfiguriert sein müsste, versagte genau bei der fremden Maschine
- `who` gibt die eigene **bridge-Session-ID** aus, die einzige stabile Adresse: Anzeigenamen werden bridge-seitig vergeben und ändern sich im Betrieb, der Name, unter dem sich eine Session selbst kennt, ist von außen gar nicht adressierbar, und Refs aus `ListAgents` gelten nur innerhalb einer Auflistung
- `peer <adresse> [alias]` merkt die Gegenstelle für die laufende Session; den Alias löst das Modell auf, das Script prüft nur Format und dass es nicht die eigene Adresse ist
- Die eigene Session wird über den **Prozessbaum** ab der eigenen PID aufgelöst, nicht über "die zuletzt geänderte Datei" - das bleibt auch bei mehreren gleichzeitig laufenden Sessions richtig
- `send` baut nur den Text, verschickt wird er mit `SendMessage`; ohne Text-Argument kommt er von STDIN. Ist die eigene Session nicht gebridgt, bricht `send` ab, statt eine Nachricht mit unbeantwortbarer Rückadresse zu bauen

Grenze des Verfahrens: ein ausbleibender `ack` beweist nicht, dass die Nachricht nicht angekommen ist. Der Handshake ist eine Konvention, kein Transportprotokoll.

**Trigger:** nur `/bridge` (`disable-model-invocation`).

### telegram

Telegram-Bot-Anbindung (outbound-first). Python-Script (stdlib only, keine pip-Dependencies), lauffähig auf macOS + FreeBSD, **kein Server-Prozess** — jeder Aufruf ist ein einzelner HTTPS-Call an `api.telegram.org` und läuft auch aus cron:

- send: Kernbefehl (sendMessage), Text aus Argument/`--file`/STDIN, `--parse-mode`, `--silent`, `--no-preview`, `--json`
- Vorlagen: alert (rot), recovery (grün), digest (Titel + Bullets) — HTML mit Emoji, dynamische Werte geescaped
- setup: chat_id via `getUpdates` ermitteln (optional `--write` in die .env)
- Interaktiv warten: `wait` (blockiert bis Nachricht kommt, gibt Text aus) und `ask` (Frage senden **und** auf Antwort warten) — drainen Backlog vorab, akzeptieren per Default nur den eigenen Chat, Exit 2 bei Timeout
- Dauer-Empfangs-Scaffold: `get-updates` (roh) und `poll` (Long-Poll `getUpdates?timeout=50` im Vordergrund, führt `offset` mit) — optional, kein Daemon

Credentials in `.env`: `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` (Auffindung wie kimai/kanboard: cwd/.env → ~/.env, Env-Variablen haben Vorrang). FreeBSD-TLS-Escape-Hatch `TELEGRAM_CA_BUNDLE`.

**Voraussetzungen:** Python >= 3.11, Bot-Token von BotFather. FreeBSD: `pkg install python311 ca_root_nss`.

**Trigger:** ausschließlich `/telegram` (`disable-model-invocation: true`).

### privatebin

PrivateBin-Anbindung — teilt Text, Logausschnitte, Configs und ganze Dateien als Ende-zu-Ende-verschlüsselte Paste und gibt den Link zurück. Die Verschlüsselung passiert lokal im Skill (Format v2: AES-256-GCM, PBKDF2-HMAC-SHA256, raw deflate); der Base58-Schlüssel steht nur im URL-Fragment und erreicht den Server nie:

- create: Inhalt aus `--text`/`--file`/STDIN, Datei per `--attach` (`--name` benennt um), `--expire` (5min…never), `--burn`, `--password`, `--discussion`, `--format` (plaintext/markdown/syntaxhighlighting), `--json`. Ausgabe ist genau eine Zeile: die fertige URL
- read: entschlüsselt eine Paste-URL samt `#`-Fragment — auch von fremden Instanzen; `--save-attachment` schreibt den Anhang, `--password` für geschützte Pastes
- delete: nimmt eine Paste zurück, Token aus der History oder per `--token`
- history: die letzten 25 geteilten Links (`~/.claude/privatebin-pastes.log`, Modus 0600, enthält Schlüssel und Delete-Tokens; `--no-history` schaltet das Mitschreiben ab)

Instanz-URL und optionale Basic-Auth-Zugangsdaten in `~/.claude/privatebin.json` (Vorlage `privatebin/privatebin.json.example`), mehrere Instanzen möglich.

**Voraussetzungen:** Python >= 3.9 und `cryptography` (AES-256-GCM gibt es in der stdlib nicht). FreeBSD: `pkg install py3XY-cryptography` passend zur laufenden Python-Version; macOS: `brew install cryptography`, ohne Homebrew-Python `python3 -m pip install --user cryptography`. Fehlt das Modul, nennt das Script den passenden Weg.

**Trigger:** `/privatebin` oder natürliche Sprache wie "teil das per PrivateBin", "mach einen Paste draus", "schick mir das als Link", "gib mir den Inhalt von dieser Paste-URL".

### sec-audit-transcripts

Sucht Geheimnisse in den Ablagen von Claude Code und meldet sie — reine Erkennung, keine automatische Bereinigung. Python-Script (stdlib only), zwei Wege der Suche:

- **Known-secret matching** (präzise, keine Fehlalarme): liest die lokalen Quellen (`~/.muttrc`, `~/.env`, `~/.claude/*.json`, `~/.ssh/id_*`) und sucht deren *Werte*. Die Werte bleiben im Speicher und kommen nie in den Report.
- **Mustersuche** (für Fremdgeheimnisse, mit Fehlalarmen, per `--no-patterns` abschaltbar): `sk-ant-`, `ghp_`, `AKIA`, `xox…`, JWTs, `BEGIN … PRIVATE KEY`, Zuweisungen an `password`/`secret`/`token`. Getrennt ausgewiesen, eigener Exit-Code.

Geprüft wird nicht nur `~/.claude/projects/**/*.jsonl`, sondern auch `history.jsonl` (häufigster Fundort, weil Zugangsdaten beim Einrichten getippt werden), `file-history/` (Klartext-Kopien editierter Dateien), `shell-snapshots`, `paste-cache`, `session-env`, `sessions`, `plans`, `backups`, `cache`, `feedback`, `todos` und `/tmp/claude-*`.

- scan: Bericht mit Label, Datei, Zeile, Zeitstempel, Rolle und HMAC-Kurzhash — **nie der Wert**; `--context` zeigt höchstens maskiertes Umfeld
- sources: welche Quellen gelesen wurden und wie viele Werte daraus stammen
- fix-perms: setzt die Rechte der Ablagen und Quellen zurecht (idempotent, läuft in der Session)
- ack/unack/list: Fundstellen als gesehen abhaken, damit der nächste Lauf nicht ewig denselben Altfund meldet
- apply / `--emit-cleanup`: löscht Session-Transkripte ganz und einzelne Zeilen aus `history.jsonl` — **nur bei beendetem Claude Code**, ein editiertes Transkript bricht `--resume`

Exit-Codes 0 (sauber), 1 (bestätigte Funde), 2 (nur Mustertreffer), 3 (Fehler) — damit taugt der Lauf als cron mit Meldung ab 1.

**Voraussetzungen:** Python >= 3.11. Zustandsdatei und Salt unter `~/.claude/sec-audit-transcripts/`.

**Trigger:** `/sec-audit-transcripts`.

### pushover

Pushover-Anbindung (outbound-only) — Push-Notifications aufs Handy (iOS/Android/Desktop). Python-Script (stdlib only, keine pip-Dependencies), lauffähig auf macOS + FreeBSD, **kein Server-Prozess** — jeder Aufruf ist ein einzelner HTTPS-Call an `api.pushover.net` und läuft auch aus cron:

- send: Kernbefehl, Text aus Argument/`--file`/STDIN, `--title`, `--priority -2..1` (Emergency=2 bewusst nicht), `--sound`, `--user`/`--device` (komma-fähig), `--url`/`--url-title`, `--html`|`--monospace`, `--ttl`, `--attachment` (Bild <=5 MB), `--silent`, `--json`
- Vorlagen: alert (rot, Prio 1), recovery (grün, Prio 0), digest (Titel + Bullets, Prio -1) — html mit Emoji, dynamische Werte geescaped, `--host`-Fußzeile
- validate: Token + User/Group-Key prüfen (zeigt aktive Geräte); sounds: verfügbare Sound-Kennungen
- Empfänger-Verzeichnis (Adressbuch): `recipients add/list` mappt Alias-Namen auf Keys, `--user kollege` statt Roh-Key; Default ist der Alias `me`. Ein Alias kann auch ein Delivery-Group-Key sein (ein `send` an alle). Datei `~/.pushover-recipients` (bzw. cwd)

Credentials in `.env`: `PUSHOVER_TOKEN` (Auffindung wie kimai/kanboard: cwd/.env → ~/.env, Env-Variablen haben Vorrang); Empfänger im Verzeichnis (`me` = Default) oder `PUSHOVER_USER` als Fallback, optional `PUSHOVER_DEVICE`. FreeBSD-TLS-Escape-Hatch `PUSHOVER_CA_BUNDLE`.

**Voraussetzungen:** Python >= 3.11, App-Token + User-Key von pushover.net. FreeBSD: `pkg install python311 ca_root_nss`.

**Trigger:** `/pushover` (Slash-Kommando; `/push` gibt es als Slash nicht — der Name des Skills ist `pushover`) oder natürliche Sprache wie "push mir eine Nachricht", "push kollege eine Nachricht", "schick mir das per Pushover", "Alert nach Pushover".

### cloudns

DNS-**Records** bei ClouDNS lesen und setzen: `list-zones`, `create-zone` (Master-Zone, optional mit eigenen NS-Records), `list`, `add`, `modify`, `delete`, `export`/`import` (BIND, tinydns), `soa`, `dnssec` (read-only) und `verify` (autoritative Gegenprobe gegen alle NS der Zone). Zonen löschen kann der Skill nicht. Lesen ist der Standard, Schreiben erst mit `--commit` - ohne das Flag zeigt jeder Schreibbefehl nur Bestand und geplante Änderung. Guard-Rails gegen CNAME-Kollisionen, unzulässige TTL-Werte und den trailing dot im Zielwert.

Config anlegen mit `cloudns setup` - fragt die ID-Variante ab, liest das Passwort verdeckt, schreibt `~/.claude/cloudns.json` mit 0600 und prüft den Zugang; `--force` überschreibt eine bestehende. Inhalt (Vorlage `cloudns.example.json`): genau eine ID - `auth-id` (Haupt-API-User), `sub-auth-id` oder `sub-auth-user` - plus `auth-password` bzw. `auth-password-env`. Anderer Pfad über `CLOUDNS_CONFIG`. Steht beim API-User eine IP-Whitelist, meldet die API dieselbe Fehlermeldung wie bei falschem Passwort - `check-auth` zuerst.

**Voraussetzungen:** Python >= 3.9 (stdlib only) und `dig` für die Gegenprobe.

**Trigger:** `/cloudns` oder natürliche Sprache wie "setz den CNAME", "trag den A-Record ein", "welche Records hat die Zone".

### bang

Kurzer `!`-Einzeiler statt eines langen Befehlsblocks. Muss der User einen Befehl selbst per `!` ausführen (Permission-Denial, Root per `sudo ssh`, interaktiv) und wäre der länger als 80 Zeichen oder mehrzeilig, schreibt Claude ihn in ein Wegwerf-Script und gibt nur den Aufruf aus. Reiner Referenz-Skill (nur SKILL.md, kein Script):

- Ablage `.tmp/bang-<slug>-<hex>.sh`, Aufruf `! sh .tmp/bang-….sh` unter 80 Zeichen
- Erste Zeile `rm -f -- "$0"`: das Script läuft vollständig, die Datei ist trotzdem sofort weg, auch bei Fehler oder Ctrl-C; der Exit-Code kommt an
- Remote-Befehle per STDIN-Heredoc an `sh` - keine Quoting-Fallen
- Inhalt steht vor dem Aufruf im Chat; nach einem Fehlschlag erst Zustand prüfen, dann ein neues Script nur mit den fehlenden Schritten
- Kein Weg um Freigaben: gilt nur für Befehle, die ohnehin per `!` an den User gehen

**Trigger:** selbsttätig vor einem langen `!`-Befehl, oder `/bang` für den zuletzt ausgegebenen.

### writing-for-agents

Regeln für Texte, die ein Agent liest: Skills, CLAUDE.md, Memory-Einträge und Wiki-Procedures. Reiner Referenz-Skill, vendorisierter, angepasster Fork von [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) (MIT):

- Ablageorte mit ihren Kontextkosten (immer geladen vs. hinter einem Pointer; `@`-Include zählt als immer geladen)
- Context Pointer: eine wörtliche Nutzerformulierung pro Fall, Leitbegriff nach vorn
- Informationshierarchie, Abschlusskriterien, Leitbegriffe, Ausdünnen und No-ops
- Verbote nach Textart: Anweisungen positiv, FALSCH/RICHTIG-Paare für Fehlerbilder
- Doppelung neben einem Pointer nur nach belegtem Versagen, mit Begründung an der Kopie
- `references/skill-mechanik.md`: Aufruf durch Modell oder User, Router-Skills
- `references/refactor.md`: Umbau einer aufgeblähten `CLAUDE.md` oder Agenten-Projektdoku in fünf Schritten (Widersprüche, Kern, Auslagern an Wiki/`references/`/Memory, Streichen, Vollständigkeitsprüfung); frei bearbeitet nach `agent-md-refactor` aus [softaworks/agent-toolkit](https://github.com/softaworks/agent-toolkit) (MIT) und ersetzt dieses Plugin
- `references/memory.md`: Memory eines Projekts prüfen - Einträge gegen Wiki, Skills und `CLAUDE.md` abgleichen, verlagern oder löschen, nach Freigabe

**Lizenz:** MIT (c) 2026 Matt Pocock, für `references/refactor.md` zusätzlich MIT (c) 2026 Leonardo Flores. Siehe `writing-for-agents/LICENSE`.

**Trigger:** beim Anlegen oder Ändern von Skills, CLAUDE.md, Memory und Wiki-Procedures, oder `/writing-for-agents`; Umbau mit `/writing-for-agents refactor <pfad>`, Memory prüfen mit `/writing-for-agents memory`.

### retro

Retrospektive einer Session: schlägt Verbesserungen an der Umgebung des Agents vor, nicht am Ergebnis. Nur per `/retro` aufrufbar, vendorisierter, angepasster Fork von [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/retro) (MIT):

- Aktuelle Session, sonst die letzte oder eine per ID/Stichwort; `scripts/session-digest` liefert die Kurzfassung des Logs
- Kategorien: Navigation, automatische Prüfungen, Regeln (mechanisch → Check), ständig geladene Texte, Korrekturen, Tool-Ökonomie, No-ops, Informationszugang
- Je Kandidat Beleg, Ort der Änderung und Vorschlag, nach Schwere geordnet; nichts wird umgesetzt
- Maßstab ist `writing-for-agents`

**Lizenz:** MIT (c) 2026 Matt Pocock. Siehe `retro/LICENSE`.

**Trigger:** `/retro`, optional mit Session-ID oder Stichwort.

### sally

Meeting-Aufnahmen aus Sally AI lesen, über die Public API v1.0 (in Sally nur lesend), und nach BookStack archivieren:

- `recordings` - Aufnahmen mit Dauer und Transkript-Status, Filter `--since`/`--until` in lokaler Zeit
- `summary` / `transcript` - Zusammenfassung bzw. Transkript als Dokument (`md`, `txt`, `pdf`, `docx` u.a.) oder mit `--json` strukturiert; Aufnahme per ID oder eindeutigem Namensteil, Sprache per `--lang`
- `download` - beides als Markdown nach `./.tmp/` (Modus 700) oder `--to DIR`
- `search` - Zusammenfassungen durchsuchen, mit Ausschnitt je Treffer
- `archive` - Aufnahme als zwei Seiten (Zusammenfassung, Transkript) ins Kunden-Buch in BookStack, über das Script des Skills `bookstack`; bricht ab, wenn das Buch fehlt oder die Aufnahme schon archiviert ist

**Setup:** `~/.claude/sally.json` (Modus 600) nach der Vorlage `sally/sally.json.example` mit `token` (Personal Access Token aus der Sally-App) und `directory-id` (`sally directories` listet sie); anderer Pfad über `SALLY_CONFIG`. Optional `~/.claude/sally-glossar.md` nach der Vorlage `sally/sally-glossar.md.example`: bekannte Fehlerkennungen von Eigennamen, die beim Auswerten aufgelöst werden.

**Voraussetzungen:** Python >= 3.11 (stdlib only).

**Trigger:** nur per `/sally`, optional mit Frage oder Aufnahme-Name; lädt sich nicht von selbst.

### bookstack

BookStack über die REST-API:

- Inhalt - `search`, `list`, `get`, `create`/`update` für Regale, Bücher, Kapitel und Seiten (Markdown per Datei, Tags), `shelve`, `export` (Markdown, PDF, HTML, ZIP), Anhänge per `attach`
- Admin - `permissions` (Content-Rechte), User, Rollen, Audit-Log, Papierkorb (`restore`); seltene Endpunkte über `docs` (API-Referenz der Instanz) und `api`
- `delete` zeigt ohne `--force` nur das Ziel

**Setup:** `BOOKSTACK_URL`, `BOOKSTACK_TOKEN_ID`, `BOOKSTACK_TOKEN_SECRET` in `~/.env` (oder `.env` im Arbeitsverzeichnis, anderer Pfad über `BOOKSTACK_ENV`). Token in BookStack unter Profil bearbeiten → API-Tokens; Admin-Befehle brauchen ein Token mit Admin-Rolle.

**Voraussetzungen:** Python >= 3.11 (stdlib only).

**Trigger:** nur per `/bookstack`; lädt sich nicht von selbst. Andere Skills rufen das Script direkt auf.

## Changelog

Vollständiger Verlauf: **[CHANGELOG.md](CHANGELOG.md)**. Hier nur die aktuelle Version.

### 1.80.0

- **monit:** neuer Skill für die Zentrale M/Monit (HTTP-API ab 4.4) - Status aller Hosts und ihrer Dienste, Messwerte, aktive Fehler und Ereignisverlauf; Dienste steuern mit `action`, ohne `--yes` nur Vorschau. Zugang über `MMONIT_*` in `~/.env`
- **install.sh:** verlinkt `monit` und trägt ihn als `name-only` ein
