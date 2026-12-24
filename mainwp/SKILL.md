---
name: mainwp
description: >
  MainWP Dashboard: WordPress-Sites netzwerkübergreifend
  verwalten. Sites auflisten, Updates prüfen, installieren und ihre Historie
  abfragen, Plugins und Themes verwalten, Clients und Tags organisieren. Generischer Abilities-
  Executor — kann dynamisch alle verfügbaren MainWP-Abilities ausführen.
  Nutze diesen Skill wenn der User WordPress-Sites übergreifend verwalten,
  Updates einspielen oder Site-Informationen abrufen will. Auch bei
  "wann wurde das Plugin auf Site X aktualisiert".
  Trigger: /mainwp.
---

# mainwp -- MainWP Dashboard (WordPress-Netzwerk)

WordPress-Sites werden über das gebundelte Script `mainwp` (Python >=3.11,
im Skill-Verzeichnis) verwaltet. Das Script nutzt die WP Abilities API
auf dem MainWP Dashboard und kann dynamisch alle verfügbaren Abilities
ausführen.

**Aufruf:** `python3 "$SKILL_DIR/mainwp" <subcommand> [options]`

## Setup

1. WordPress Application Password auf dem MainWP-Dashboard-Host erstellen
   (Users → Profile → Application Passwords).

2. Credentials in `.env` eintragen (cwd oder `~/.env`):
   ```
   MAINWP_HOST=https://dashboard.example.at
   MAINWP_USER=<wp-username>
   MAINWP_APP_PASSWORD=<xxxx xxxx xxxx xxxx>
   MAINWP_V2_CONSUMER_KEY=<consumer-key>
   MAINWP_V2_CONSUMER_SECRET=<consumer-secret>
   ```

   - `MAINWP_USER` + `MAINWP_APP_PASSWORD`: WP Application Password für die Abilities-API (Sites, Updates, Clients)
   - `MAINWP_V2_CONSUMER_KEY` + `MAINWP_V2_CONSUMER_SECRET`: REST API v2 Key für Tag-Verwaltung (in DB-Tabelle `wp_mainwp_api_keys` gespeichert)

3. Setup ausführen:
   ```bash
   python3 "$SKILL_DIR/mainwp" setup
   ```

## Subcommands

### setup

Verbindung testen, verfügbare Abilities von der API abrufen und in
`instance.json` cachen.

```bash
python3 "$SKILL_DIR/mainwp" setup
```

### ping

Schneller Verbindungstest zum Dashboard.

```bash
python3 "$SKILL_DIR/mainwp" ping
```

### list

Abilities auflisten (aus Cache). Mit `--category` filtern, mit `--refresh`
direkt von der API laden statt aus dem Cache.

```bash
python3 "$SKILL_DIR/mainwp" list
python3 "$SKILL_DIR/mainwp" list --category sites
python3 "$SKILL_DIR/mainwp" list --category updates
python3 "$SKILL_DIR/mainwp" list --refresh
```

Kategorien (typisch): sites, updates, clients, tags, batch.

### info \<ability-name\>

Schema und Parameter einer Ability anzeigen. Immer zuerst `info` prüfen,
bevor eine unbekannte Ability ausgeführt wird.

```bash
python3 "$SKILL_DIR/mainwp" info mainwp/list-sites-v1
python3 "$SKILL_DIR/mainwp" info mainwp/run-updates-v1
```

### run \<ability-name\> [--param key=value ...] [--confirm] [--dry-run]

Ability ausführen. Parameter werden als `--param key=value` übergeben
(wiederholbar). Werte werden automatisch in den richtigen Typ konvertiert
(int, float, bool, string).

```bash
# Readonly — keine Bestätigung nötig
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1

# Mit Parametern (Werte aus dem Schema, nicht geraten -- vorher `info`)
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param status=connected

# Schreibende Operation -- erst Vorschau, dann ausführen
python3 "$SKILL_DIR/mainwp" run mainwp/run-updates-v1 \
  --param 'site_ids_or_domains=[42]' --param 'types=["plugins"]' --param dry_run=true
python3 "$SKILL_DIR/mainwp" run mainwp/run-updates-v1 \
  --param 'site_ids_or_domains=[42]' --param 'types=["plugins"]' --confirm

# Batch mit angepasstem Polling
python3 "$SKILL_DIR/mainwp" run mainwp/sync-sites-v1 --param 'site_ids=[]' \
  --poll-interval 10 --poll-timeout 600
```

**Flags:**
- `--confirm` — Destruktive Operation bestätigen
- `--dry-run` — Zeigt den Request ohne auszuführen (für **jede** Ability)
- `--batch-size N` — site_ids in Gruppen von N aufteilen (Default: 25, 0=aus)
- `--poll-interval N` — Batch-Polling-Intervall in Sekunden (Default: 5)
- `--poll-timeout N` — Batch-Polling-Timeout in Sekunden (Default: 300)

## Workflow

1. Falls `instance.json` nicht existiert: `setup` ausführen.

2. Richtige Ability finden:
   - `list` für alle Abilities
   - `list --category sites` für Site-bezogene Abilities
   - Ability-Namen folgen dem Muster `mainwp/<aktion>-<objekt>-v1`

3. Parameter prüfen: `info <ability-name>` zeigt Schema und Pflichtparameter.

4. Ausführen:
   - Readonly: `run <ability-name> [--param ...]`
   - Schreibend: IMMER zuerst Vorschau, dann `--confirm`. Führt das Schema
     `dry_run`, ist das `--param dry_run=true` (API-Vorschau), sonst `--dry-run`

5. Ergebnis dem User in lesbarer Form präsentieren (JSON parsen, relevante
   Felder extrahieren).

## Häufige Workflows

### Sites auflisten

Die API paginiert (Default: 20 pro Seite). IMMER `per_page=100` verwenden.
**Achtung:** Aktuell 124 Sites — `per_page=100` liefert nicht alle! Immer
auch `page=2` abfragen wenn `total > 100`.

```bash
# Seite 1 (bis 100)
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param per_page=100

# Seite 2 (Rest)
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param per_page=100 --param page=2

# Site nach Name/URL suchen
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param search=globex

# Sites nach Tag filtern (tag_id aus list-tags)
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param tag_id=4 --param per_page=100
```

**Welche Felder zurückkommen:** `id`, `url`, `name`, `status`, `client_id` -- mehr
nicht. Insbesondere **keine** `wp_version` und **keine** `php_version`. Wer die
Versionen braucht, kommt an `get-site-v1` je Site nicht vorbei (siehe
„Site-Details abrufen").

**Parameter immer über den Wrapper geben.** Ein direkter Griff auf die
Abilities-API am Script vorbei funktioniert nicht zuverlässig: die
Query-Parameter kommen dort nicht an. Die Paginierung läuft dann still über
dieselbe Default-Seite und liefert Dubletten statt der nächsten 100 Sites --
ohne Fehlermeldung, die Ausgabe sieht plausibel aus.

### Alle Sites syncen

Das Script teilt site_ids automatisch in Batches (Default: 25 pro Batch),
um Gateway Timeouts zu vermeiden. Bei leerem Array werden alle Site-IDs
erst via list-sites geholt.

```bash
# Alle Sites syncen (Auto-Batching)
python3 "$SKILL_DIR/mainwp" run mainwp/sync-sites-v1 --param 'site_ids=[]'

# Mit grösseren Batches
python3 "$SKILL_DIR/mainwp" run mainwp/sync-sites-v1 --param 'site_ids=[]' --batch-size 50

# Ohne Batching (nur bei wenigen Sites)
python3 "$SKILL_DIR/mainwp" run mainwp/sync-sites-v1 --param 'site_ids=[]' --batch-size 0
```

**Status auslesen — Ausgabe NICHT tailen.** Das Script aggregiert über alle
Batches und liefert `total_synced`, `total_errors` sowie die Arrays `synced[]`
und `errors[]` (jeder Fehler mit `identifier`, `code`, `message`). Diese Summen
stehen **oben** im JSON, vor dem langen `synced`-Array — `| tail -N` schneidet
sie ab. Einzelne Sites schlagen oft fehl, deshalb immer `total_errors`/`errors[]`
prüfen. Ausgabe in eine Datei schreiben (stderr = Batch-Fortschritt, getrennt
halten), dann gezielt auswerten:

```bash
# Vollständige Ausgabe sichern, stderr getrennt
python3 "$SKILL_DIR/mainwp" run mainwp/sync-sites-v1 --param 'site_ids=[]' \
  >.tmp/mainwp_sync.json 2>.tmp/mainwp_sync.progress

# Zusammenfassung + fehlgeschlagene Sites anzeigen
python3 -c "
import json
d = json.load(open('.tmp/mainwp_sync.json'))
print(f\"synced: {d.get('total_synced')}  errors: {d.get('total_errors')}  batches: {d.get('batches')}\")
for e in d.get('errors', []):
    print(f\"  FAIL {e['identifier']}: [{e['code']}] {e['message']}\")
"
```

### Updates prüfen

```bash
python3 "$SKILL_DIR/mainwp" run mainwp/list-updates-v1 --param per_page=100
```

### Updates einspielen

Zuständig ist `run-updates-v1` -- eine Ability `update-plugins-v1` gibt es
**nicht**. Die Parameter heissen `site_ids_or_domains` (Array aus IDs oder
Domains), `types` (`core`, `plugins`, `themes`, `translations`) und
`specific_items` (Slugs).

```bash
# Vorschau der API -- Update-Plan je Site, nichts wird geändert
python3 "$SKILL_DIR/mainwp" run mainwp/run-updates-v1 \
  --param 'site_ids_or_domains=[42]' --param 'types=["plugins"]' --param dry_run=true

# ein bestimmtes Plugin auf einer Site
python3 "$SKILL_DIR/mainwp" run mainwp/run-updates-v1 \
  --param 'site_ids_or_domains=[42]' --param 'types=["plugins"]' \
  --param 'specific_items=["akismet/akismet.php"]' --confirm
```

Als Slug in `specific_items` funktioniert der Plugin-Dateipfad, so wie ihn
`get-site-plugins-v1` im Feld `slug` liefert (`<ordner>/<datei>.php`). Ob die
Kurzform ohne Dateinamen ebenso greift, ist nicht geprüft.

**Ein leeres Array bedeutet „alle".** Das gilt für jeden der drei Parameter,
und ein weggelassener Parameter ist ein leeres Array. `run mainwp/run-updates-v1`
ohne `--param` spielt also sämtliche verfügbaren Updates auf **allen** Sites
ein. Die Ziele deshalb immer explizit setzen.

**Ohne `--confirm` blockt das Script.** `run-updates-v1` trägt
`destructive: true`. Die Vorschau liefert `would_affect` mit Sites, Items und
`summary`; `requested_not_found` nennt Slugs ohne verfügbares Update,
`backup_gate_blocked_sites` die Sites, die ein fehlendes Backup überspringen liesse.

Ausgabe: `updated[]`, `errors[]` (je mit `code` und `message`) und `summary`
(`total_updated`, `total_errors`, `sites_updated`). Ab mehr als 200 Sites
schaltet MainWP auf Hintergrundverarbeitung um und liefert stattdessen `queued`,
`job_id` und `status_url`. Einzelne fehlgeschlagene Updates lassen den
Gesamtaufruf erfolgreich aussehen -- `errors[]` immer prüfen.

### Site-Details abrufen

Der Parameter heisst `site_id_or_domain` (nicht `site_id`) und nimmt beides:
Site-ID oder Domain/URL.

```bash
python3 "$SKILL_DIR/mainwp" run mainwp/get-site-v1 --param site_id_or_domain=42
python3 "$SKILL_DIR/mainwp" run mainwp/get-site-v1 --param site_id_or_domain=www.example.at

# mit Statistiken (Update-Zahlen, Health)
python3 "$SKILL_DIR/mainwp" run mainwp/get-site-v1 --param site_id_or_domain=42 --param include_stats=true
```

Geliefert werden `id`, `url`, `name`, `status`, `client_id`, `wp_version`,
`php_version`, `last_sync`, `admin_username`, `child_version`, `notes` und -- mit
`include_stats` -- `stats`.

**Versionen über alle Sites erheben.** Das ist ein Aufruf **je Site**; bei einem
Dashboard mit gut hundert Sites also gut hundert Aufrufe. Praktikabel bleibt das
nur parallel:

```bash
# IDs einsammeln (beide Seiten, siehe „Sites auflisten")
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param per_page=100 \
  >.tmp/mainwp_sites_1.json
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param per_page=100 --param page=2 \
  >.tmp/mainwp_sites_2.json

python3 -c "
import json, glob
for f in sorted(glob.glob('.tmp/mainwp_sites_*.json')):
    for it in json.load(open(f)).get('items', []):
        print(it['id'])
" >.tmp/mainwp_ids.txt

# je Site abfragen, 6 parallel -- jede Antwort in eine eigene Datei
export SKILL_DIR
xargs -P 6 -I{} sh -c 'python3 "$SKILL_DIR/mainwp" run mainwp/get-site-v1 --param site_id_or_domain={} >.tmp/mainwp_site_{}.json' \
  <.tmp/mainwp_ids.txt
```

Die Antworten **nicht** parallel in dieselbe Datei schreiben: die Ausgabe des
Wrappers ist mehrzeiliges JSON, bei sechs gleichzeitigen Schreibern vermischen
sich die Blöcke. `export SKILL_DIR` ist nötig, weil die Variable sonst in der
`sh -c`-Subshell leer ist und `python3` still auf einen falschen Pfad zeigt.
Die ID steht als `{}` direkt im Befehl, nicht als Positionsparameter der Subshell:
beim Laden mit Argumenten ersetzt Claude Code Dollar-Ziffer im Skilltext durch ein
Argumentwort, die Abfragen laufen dann still mit diesem Wort statt der ID.

### Plugin über alle Sites finden

Auf welchen Sites ein Plugin installiert ist (etwa nach einer Sicherheitsmeldung),
liefert `get-site-plugins-v1` -- wie bei den Versionen ein Aufruf je Site, IDs
und Parallelisierung wie unter „Site-Details abrufen":

```bash
export SKILL_DIR
xargs -P 6 -I{} sh -c 'python3 "$SKILL_DIR/mainwp" run mainwp/get-site-plugins-v1 --param site_id_or_domain={} >.tmp/mainwp_pl_{}.json 2>.tmp/mainwp_pl_{}.err' \
  <.tmp/mainwp_ids.txt

python3 -c "
import json, glob
for f in sorted(glob.glob('.tmp/mainwp_pl_*.json')):
    try:
        d = json.load(open(f))
    except ValueError:
        print('FAIL', f)
        continue
    for p in d['plugins']:
        if '<plugin-ordner>' in p['slug']:
            print(d['site_id'], d['site_url'], p['slug'], p['version'], p['active'], p.get('update_version'))
"
```

Pro Plugin kommen `slug`, `name`, `version`, `active` und `update_version`.

- **`update_version` stammt aus dem letzten Sync.** Ist er ein paar Tage alt,
  steht dort `None`, obwohl ein Update existiert -- oder die Site wurde
  inzwischen ausserhalb von MainWP aktualisiert. Vor einer Entscheidung
  `last_sync` (aus `get-site-v1`) prüfen und die Site ggf. erst syncen.
- **Fehlgeschlagene Sites stehen in der `.err`-Datei**, die `.json` ist dann
  leer. Typisch ist `400 mainwp_child_outdated` bei einer getrennten Site mit
  altem Child-Plugin -- deren Plugins sind über MainWP nicht abfragbar.

### Update-Historie einer Site

Wann welches Update auf einer Site lief, liefert keine Ability; es steht nur in
der Dashboard-DB, abgefragt per WP-CLI `eval-file` auf dem Dashboard-Host.
Die Logs auf der Site selbst reichen nicht:
das Changes-Log von MainWP Child hält 7 Tage, Stream sieht keine Updates über
MainWP.

- `wp_mainwp_wp_logs` (`site_id` aus `wp_mainwp_wp`, `connector = 'installer'`,
  `context` `plugin`/`theme`/`core`), Name und Version in
  `wp_mainwp_wp_logs_meta` (`meta_log_id`, Keys `name`, `version`)
- `created` steht in **Mikrosekunden** - ein Vergleich mit `strtotime()`
  liefert still null Treffer, Grenzen also mit `* 1000000` rechnen

### Tags verwalten (REST API v2)

Die Abilities-API hat **keine** Tag-Operationen. Tags werden über die
MainWP REST API v2 verwaltet, die mit `MAINWP_V2_CONSUMER_KEY` / `MAINWP_V2_CONSUMER_SECRET`
aus `~/.env` authentifiziert.

```bash
# Tags auflisten (inkl. zugewiesener Sites)
python3 -c "
import requests, json, os
host = os.environ['MAINWP_HOST']
r = requests.get(f'{host}/wp-json/mainwp/v2/tags',
    params={'consumer_key': os.environ['MAINWP_V2_CONSUMER_KEY'],
            'consumer_secret': os.environ['MAINWP_V2_CONSUMER_SECRET']},
    timeout=15)
for t in r.json().get('data', {}).values():
    print(f\"  {t['id']:>3}  {t['name']:<20} sites: {t['sites_ids']}\")
"

# Tag erstellen
python3 -c "
import requests, os
host = os.environ['MAINWP_HOST']
r = requests.post(f'{host}/wp-json/mainwp/v2/tags/add',
    params={'consumer_key': os.environ['MAINWP_V2_CONSUMER_KEY'],
            'consumer_secret': os.environ['MAINWP_V2_CONSUMER_SECRET']},
    json={'name': 'NeuerTag'},
    timeout=15)
print(r.json())
"
```

Tag einer Site zuweisen: `update-site-v1` mit `--param tag_ids=[id1,id2]` (Abilities-API).

### Clients verwalten

Clients werden über die Abilities-API verwaltet (nicht v2).

```bash
# Clients auflisten
python3 "$SKILL_DIR/mainwp" run mainwp/list-clients-v1

# Client erstellen (mit Sites zuweisen)
python3 "$SKILL_DIR/mainwp" run mainwp/add-client-v1 --param name=Kundenname --param "selected_sites=[169,186]" --confirm

# Client einer Site zuweisen
python3 "$SKILL_DIR/mainwp" run mainwp/update-site-v1 --param site_id_or_domain=169 --param client_id=2 --confirm
```

### Site aus dem Dashboard entfernen

Wird ein Auftritt stillgelegt oder abgebaut, gehört die Site aus dem Dashboard
heraus -- sonst steht sie dort dauerhaft als nicht erreichbar und fällt in jeder
Auswertung als vermeintliche Lücke auf.

```bash
python3 "$SKILL_DIR/mainwp" run mainwp/list-sites-v1 --param search=<name>

python3 "$SKILL_DIR/mainwp" run mainwp/delete-site-v1 \
  --param site_id_or_domain=<id> --confirm
```

Entfernt wird nur der Eintrag im Dashboard; die Site selbst und ihr
`mainwp-child`-Plugin bleiben unverändert.

**API-Vorschau (`--param dry_run=true`) und `--dry-run` am Wrapper sind zwei
verschiedene Dinge.** `--dry-run` zeigt nur den Request und ruft die API nicht auf.
`dry_run=true` geht an die API; das Script lässt den Aufruf dann ohne `--confirm`
durch und setzt kein `confirm`, denn beides zusammen lehnt die API ab
(`400 mainwp_invalid_input: Cannot specify both dry_run and confirm.`).
Geprüft mit `run-updates-v1`; bei `delete-site-v1` ist die Vorschau ungetestet,
dort bleibt die ID-Kontrolle per `list-sites-v1` die Vorabkontrolle.

## API-Architektur

MainWP hat **zwei separate APIs** mit unterschiedlicher Authentifizierung:

| API | Auth | Verwendung |
|-----|------|------------|
| **WP Abilities API** (`wp-abilities/v1`) | WP Application Password | Sites, Updates, Plugins, Themes, Clients |
| **REST API v2** (`mainwp/v2`) | Consumer Key/Secret | Tags (erstellen, löschen, zuweisen) |

Das `mainwp` Script verwendet die Abilities-API. Für Tag-Operationen
direkt die v2 REST API via `requests` aufrufen (siehe Beispiele oben).

Abilities-Aufrufe dagegen **nicht** am Script vorbei absetzen: Parameter kommen
bei einem direkten Request nicht an, der Aufruf läuft dann stillschweigend mit
den Defaults. `--param` gehört an den Wrapper.

## Sicherheitshinweise

- Vor destruktiven Operationen IMMER zuerst die Vorschau: `--param dry_run=true`,
  wenn das Schema `dry_run` führt, sonst `--dry-run`.
- Updates: Zuerst `info` prüfen, dann `--param dry_run=true`, dann `--confirm`.
- Batch-Updates: Ergebnis abwarten, Job-Status prüfen.
- Nie mehrere destruktive Operationen blind hintereinander ausführen.
- Das Script verweigert eine Ability ohne `--confirm` nur dann, wenn sie
  `destructive: true` trägt oder ihr Name `delete`, `remove`, `disconnect`,
  `deactivate` oder `suspend` enthält. Andere schreibende Abilities laufen
  ungebremst durch.
- Parameterwerte aus dem Schema nehmen (`info`), nicht aus dem Gedächtnis.
  Enum-Werte prüft die API immerhin selbst und antwortet mit
  `400 ability_invalid_input` samt Liste der zulässigen Werte (`status=active`
  gibt es z.B. nicht, gemeint ist `connected`). Ein falscher **Ability-Name**
  fällt dagegen erst beim Aufruf mit `404 rest_ability_not_found` auf.

## Hinweise

- Ability-Namen können sich je nach MainWP-Version unterscheiden.
  Bei Unsicherheit: `list` und `info` verwenden.
- `instance.json` ist ein Cache — bei API-Änderungen `setup` erneut
  ausführen oder `list --refresh` verwenden.
- Application Passwords enthalten Leerzeichen — in der `.env` nicht
  in Anführungszeichen setzen oder die Leerzeichen beibehalten.
- v2 REST API Keys werden in der DB-Tabelle `wp_mainwp_api_keys` gespeichert,
  nicht in wp_options. Consumer Secret muss mit `wp_hash_password()` gehasht
  werden (nicht `mainwp_api_hash()`).
- Für v2 API Aufrufe `~/.env` sourcen oder Variablen direkt aus `os.environ` lesen.
