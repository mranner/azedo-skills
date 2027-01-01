# Google Search Console

Inhalt: [Subcommands](#subcommands) (Sites, Search-Analytics, URL-Inspection,
Sitemaps) · [Workflow](#workflow) · [Hinweise](#hinweise)

**Aufruf:** `python3 "$SKILL_DIR/google-search-console" <subcommand> [options]`

**Rechte des Service Accounts:** als **Nutzer** in der GSC-Property hinterlegen
(search.google.com/search-console → Einstellungen → Nutzer und Berechtigungen).
Lesend reicht Read-only, `submit-sitemap` und `delete-sitemap` brauchen
**Vollzugriff** (`siteFullUser` bzw. `siteOwner`). Im GCP-Projekt muss die
Search Console API aktiviert sein. Einen Endpoint für Reindex/Indexing hat die
API nicht.

**siteUrl:** zuerst per grep in `$SKILL_DIR/instance-search-console.json`
nachschlagen, nur bei unbekannten `sites` aufrufen. Domain-Properties sind
`sc-domain:example.com`, URL-Präfix-Properties `https://example.com/` - exakt so
übergeben, wie dort gelistet.

## Subcommands

### System

```bash
python3 "$SKILL_DIR/google-search-console" version
python3 "$SKILL_DIR/google-search-console" setup
```

### Sites

```bash
# Alle zugaenglichen Properties + Berechtigungslevel
python3 "$SKILL_DIR/google-search-console" sites
```

### Search-Analytics

```bash
# Top-Queries der letzten 28 Tage (Default-Zeitraum)
python3 "$SKILL_DIR/google-search-console" search-analytics -S "sc-domain:example.com"

# Top 20 Seiten nach Klicks, letzte 90 Tage
python3 "$SKILL_DIR/google-search-console" search-analytics -S "sc-domain:example.com" \
  -d page -s 90daysAgo -e today -l 20

# Query x Seite, gefiltert auf ein Land
python3 "$SKILL_DIR/google-search-console" search-analytics -S "sc-domain:example.com" \
  -d "query,page" -f "country==aut"

# Zeitreihe nach Tag
python3 "$SKILL_DIR/google-search-console" search-analytics -S "sc-domain:example.com" \
  -d date -s 28daysAgo -e today

# Rohe JSON-Antwort
python3 "$SKILL_DIR/google-search-console" search-analytics -S "sc-domain:example.com" --json
```

**Datumsformate:** `today`, `yesterday`, `NdaysAgo` (z.B. `28daysAgo`) oder `YYYY-MM-DD`. Relative Keywords werden lokal auf ISO-Datumswerte aufgeloest (die GSC-API akzeptiert nur `YYYY-MM-DD`). GSC-Daten haben typischerweise 2-3 Tage Verzoegerung.

**Dimensionen:** `query`, `page`, `country`, `device`, `date`, `searchAppearance` (kombinierbar, komma-separiert).

**Kennzahlen (immer ausgegeben):** `clicks`, `impressions`, `ctr`, `position`.

**Filter:** einfaches `dimension==wert` Format (z.B. `country==aut`, `device==MOBILE`). Werte fuer `country` sind ISO-3166-1-alpha-3 (klein), fuer `device` `DESKTOP`/`MOBILE`/`TABLET`.

### URL-Inspection

```bash
# Echter Google-Index-Status einer konkreten URL
python3 "$SKILL_DIR/google-search-console" url-inspection \
  -S "sc-domain:example.com" \
  -u "https://example.com/eine-seite/"
```

Liefert die Kernfelder aus `indexStatusResult`: `verdict`, `coverageState`, `robotsTxtState`, `indexingState`, `pageFetchState`, `lastCrawlTime`, `googleCanonical`, `userCanonical`, `crawledAs` sowie den `inspectionResultLink`. `--json` liefert die vollstaendige Antwort (inkl. Mobile-Usability, Rich-Results, referring URLs).

### Sitemaps

```bash
python3 "$SKILL_DIR/google-search-console" sitemaps -S "sc-domain:example.com"
```

Listet eingereichte Sitemaps mit `path`, `lastSubmitted`, `pending` sowie den summierten `submitted`/`indexed` URL-Zahlen. `--json` fuer Details je `contents`-Typ.

### Sitemaps — Schreiben (submit / delete)

**Schreibende Operationen** — Scope `webmasters` (nicht `webmasters.readonly`).
Beide zeigen zuerst den aktuellen Zustand des Eintrags an und fragen dann
**interaktiv `[y/N]`** nach, bevor sie schreiben. `--yes`/`-y` ueberspringt die
Abfrage. In **nicht-interaktiven** Kontexten (kein TTY, z.B. Script/Agent) bricht
der Befehl ohne `--yes` bewusst ab (Exit-Code 2) — nichts wird geaendert.

```bash
# Sitemap einreichen (PUT). feedpath ist die volle Sitemap-URL.
python3 "$SKILL_DIR/google-search-console" submit-sitemap \
  -S "sc-domain:example.com" "https://example.com/sitemap.xml"

# Ohne Rueckfrage (z.B. im Script):
python3 "$SKILL_DIR/google-search-console" submit-sitemap \
  -S "sc-domain:example.com" "https://example.com/sitemap.xml" --yes

# Sitemap-Eintrag entfernen (DELETE):
python3 "$SKILL_DIR/google-search-console" delete-sitemap \
  -S "sc-domain:example.com" "https://example.com/sitemap_index.xml" --yes
```

- `feedpath` ist immer die **vollstaendige Sitemap-URL** (kein relativer Pfad);
  `siteUrl` und `feedpath` werden intern voll URL-encodet.
- PUT/DELETE liefern **HTTP 204 ohne Body** — der Skill gibt `[OK] ... (HTTP 204)`
  aus.
- `submit-sitemap` auf einen bereits vorhandenen, gueltigen Eintrag ist
  **idempotent** (aktualisiert nur `lastSubmitted`, setzt `pending=True`).
- `delete-sitemap` auf einen nicht vorhandenen Eintrag meldet „nichts zu loeschen"
  und macht nichts (Exit 0).

## Workflow

1. `instance-search-console.json` pruefen — falls nicht vorhanden, `setup` ausfuehren
2. `siteUrl` per grep in `instance-search-console.json` nachschlagen (exaktes Format beachten)
3. `search-analytics` / `url-inspection` / `sitemaps` mit passenden Parametern ausfuehren
4. Bei fehlenden Zugriffen: Service Account als Nutzer in der GSC-Property hinterlegen

## Hinweise

- Ausgabe ist Tab-separiert (fuer einfaches Weiterverarbeiten)
- `--json` liefert die rohe API-Antwort
- Default-Zeitraum Search-Analytics: `28daysAgo` bis `today`
- `ctr` wird als Anteil (0..1) mit 4 Nachkommastellen ausgegeben, `position` mit 1
- API-Zeilenlimit Search-Analytics: 25000 (Default hier 1000)
- Scope pro Subcommand: lesend `webmasters.readonly`, schreibend
  (`submit-sitemap`/`delete-sitemap`) `webmasters`. Token werden pro Scope gecacht.
- Schreib-Endpoint liegt unter `www.googleapis.com/webmasters/v3` (nicht
  `searchconsole.googleapis.com`); PUT/DELETE liefern HTTP 204 ohne Body
