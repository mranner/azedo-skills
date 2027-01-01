# Google Analytics 4

Inhalt: [Subcommands](#subcommands) (Accounts, Streams, Reports, Realtime,
Metadata, Custom Dimensions, Datenaufbewahrung, Zugriffe) ·
[Workflow](#workflow) · [Hinweise](#hinweise)

**Aufruf:** `python3 "$SKILL_DIR/google-analytics" <subcommand> [options]`

**Rechte des Service Accounts** in der GA4-Property: **Betrachter** genügt für
alle lesenden Subcommands, die schreibenden brauchen **Bearbeiter**, die
Zugriffsverwaltung **Administrator** (siehe
[Schreibende Operationen: Rechte](#schreibende-operationen-rechte)).

**Property-ID:** zuerst per grep in `$SKILL_DIR/instance-analytics.json`
nachschlagen (ID und Name aller Properties), nur bei unbekannten `properties`
aufrufen.

## Subcommands

### System

```bash
python3 "$SKILL_DIR/google-analytics" version
python3 "$SKILL_DIR/google-analytics" setup
```

### Accounts & Properties

```bash
# Alle Accounts
python3 "$SKILL_DIR/google-analytics" accounts

# Properties eines Accounts
python3 "$SKILL_DIR/google-analytics" properties --account 123456

# Alle Properties
python3 "$SKILL_DIR/google-analytics" properties
```

### Property-Details und Datenstreams

```bash
# Anzeigename, Zeitzone, Währung, Branche, Account
python3 "$SKILL_DIR/google-analytics" property-info -p 123123123

# Datenstreams mit Messungs-ID (G-…) und URL
python3 "$SKILL_DIR/google-analytics" list-streams -p 123123123
```

### Property und Web-Stream anlegen

```bash
# Property mit expliziten Werten
python3 "$SKILL_DIR/google-analytics" create-property --account 123456 \
  --display-name "Beispiel" --time-zone Europe/Vienna --currency EUR \
  [--industry NON_PROFIT]

# Zeitzone, Währung und Branche von einer bestehenden Property übernehmen
python3 "$SKILL_DIR/google-analytics" create-property --account 123456 \
  --display-name "Beispiel" --like 123123123

# Web-Stream in der neuen Property, liefert die Messungs-ID
python3 "$SKILL_DIR/google-analytics" create-web-stream -p 123123123 \
  --url https://example.org --display-name "Beispiel"
```

Explizite Angaben gewinnen gegen `--like`. Ohne `--like` sind `--time-zone`
(IANA, z.B. `Europe/Vienna`) und `--currency` (ISO 4217) Pflicht; die Branche
ist ein Enum-Wert der API (`industryCategory`, z.B. `NON_PROFIT`,
`PEOPLE_AND_SOCIETY`) und wird von der API geprüft.

`create-property` prüft vorab auf eine gleichnamige Property im selben Account
und meldet „Bereits vorhanden" samt ID, statt eine zweite anzulegen - GA4 selbst
lässt Duplikate zu. `create-web-stream` prüft das **nicht**: Ein zweiter Aufruf
legt einen zweiten Stream mit eigener Messungs-ID an, vorher `list-streams`.

Unternehmensgröße und Geschäftsziele setzt die Admin API nicht, auch nicht mit
`--like`. Nach `create-property` in der GA4-Oberfläche nachtragen
(Verwaltung → Property-Details).

### Reports

```bash
# Standard-Report (letzte 7 Tage)
python3 "$SKILL_DIR/google-analytics" report -p 123123123

# Custom Dimensions und Metrics
python3 "$SKILL_DIR/google-analytics" report -p 123123123 \
  -d "pagePath,pageTitle" \
  -m "screenPageViews,averageSessionDuration" \
  -s "30daysAgo" -e "today"

# Top 10 Seiten nach Views, absteigend
python3 "$SKILL_DIR/google-analytics" report -p 123123123 \
  -d "pagePath" -m "screenPageViews" \
  -o "-screenPageViews" -l 10

# Traffic-Quellen
python3 "$SKILL_DIR/google-analytics" report -p 123123123 \
  -d "sessionSource,sessionMedium" -m "sessions,totalUsers"

# Filter: nur organischer Traffic
python3 "$SKILL_DIR/google-analytics" report -p 123123123 \
  -d "pagePath" -m "sessions" \
  -f "sessionMedium==organic"

# JSON-Ausgabe
python3 "$SKILL_DIR/google-analytics" report -p 123123123 --json
```

**Datumsformate:** `today`, `yesterday`, `NdaysAgo` (z.B. `30daysAgo`), oder `YYYY-MM-DD`.

**Haeufige Dimensionen:** `date`, `pagePath`, `pageTitle`, `landingPage`, `sessionSource`, `sessionMedium`, `sessionCampaignName`, `country`, `city`, `deviceCategory`, `browser`.

**Haeufige Metriken:** `sessions`, `totalUsers`, `newUsers`, `activeUsers`, `screenPageViews`, `engagementRate`, `averageSessionDuration`, `conversions`, `eventCount`, `totalRevenue`.

### Realtime

```bash
# Aktive User nach Land
python3 "$SKILL_DIR/google-analytics" realtime -p 123123123

# Custom Realtime
python3 "$SKILL_DIR/google-analytics" realtime -p 123123123 \
  -d "pagePath" -m "activeUsers"
```

### Metadata

```bash
# Alle verfuegbaren Dimensionen und Metriken einer Property
python3 "$SKILL_DIR/google-analytics" metadata -p 123123123

# Nur Metriken
python3 "$SKILL_DIR/google-analytics" metadata -p 123123123 -t metrics

# Suche
python3 "$SKILL_DIR/google-analytics" metadata -p 123123123 -s "page"
```

### Custom Dimensions

Event-Parameter sind ueber die Data API **nur** abfragbar, wenn sie als Custom Dimension
registriert sind — sonst liefert die Property nur Event-Name und Anzahl. Die
Registrierung wirkt **nicht rueckwirkend**: Daten vor der Anlage bleiben `(not set)`.
Abfragen erfolgen anschliessend als `customEvent:<parameter>` bzw. `customUser:<parameter>`.

```bash
# Registrierte Dimensionen anzeigen
python3 "$SKILL_DIR/google-analytics" list-custom-dimensions -p 123123123

# Dimension anlegen (Scope-Default: EVENT)
python3 "$SKILL_DIR/google-analytics" create-custom-dimension -p 123123123 \
  --parameter target_url --display-name "Klick Ziel" \
  [--description "…"] [--scope EVENT|USER|ITEM]
```

**`--display-name` erlaubt keine Bindestriche.** GA4 nimmt nur Buchstaben, Ziffern,
Unterstrich und Leerzeichen; alles andere quittiert die API mit

```
400 INVALID_ARGUMENT
Value for field display_name must only contain alphanumeric, underscore, or space characters.
```

Im Deutschen ist der Bindestrich die naheliegende Schreibweise, der Fehler trifft also
zuverlaessig beim ersten Versuch: „Klick-Ziel" wird abgelehnt, **„Klick Ziel" geht**. Das
Script prueft den Wert vorab und bricht mit einem Hinweis ab, bevor ein API-Aufruf
erfolgt. Betroffen ist nur der Anzeigename — `--parameter` ist davon unberuehrt (dort ist
der Unterstrich ohnehin ueblich).

`create-custom-dimension` prueft ausserdem vorab auf einen gleichnamigen Parameter im
selben Scope und meldet „Bereits vorhanden", statt einen API-Fehler zu produzieren —
mehrfaches Ausfuehren ist damit unschaedlich.

**Limit:** 50 event-scoped und 25 user-scoped Dimensionen pro Property (Standard-GA4).
Nichts registrieren, wofuer GA4 bereits eine Built-in-Dimension hat (`landingPage`,
`hour`, `dayOfWeek`, `month`, Campaign-/UTM-Dimensionen) — das belastet nur das Limit.
Parameter mit hoher Kardinalitaet (IDs, URLs mit Query-String) meiden, sonst greift die
Kardinalitaetsbegrenzung und die Werte landen in `(other)`.

### Datenaufbewahrung

```bash
# Aktuellen Stand anzeigen
python3 "$SKILL_DIR/google-analytics" data-retention -p 123123123

# Auf 14 Monate setzen
python3 "$SKILL_DIR/google-analytics" data-retention -p 123123123 --set 14
```

GA4 steht standardmaessig auf **2 Monate** — Explorations reichen dann nur zwei Monate
zurueck, unabhaengig von den Custom Dimensions. Erlaubte Werte: 2, 14 sowie 26/38/50
(letztere nur mit Analytics 360). Die Umstellung wirkt ebenfalls nur vorwaerts.

### Zugriffsverwaltung

```bash
# Direkte Zugriffe auf Konto- bzw. Property-Ebene
python3 "$SKILL_DIR/google-analytics" list-access --account 123456
python3 "$SKILL_DIR/google-analytics" list-access -p 123123123

# Rolle vergeben: viewer, analyst, editor oder admin
python3 "$SKILL_DIR/google-analytics" add-access --account 123456 \
  --user max.mustermann@example.org --role viewer

# Zugriff entfernen
python3 "$SKILL_DIR/google-analytics" remove-access --account 123456 \
  --user max.mustermann@example.org
```

Die Adresse muss ein Google-Konto sein. `list-access` zeigt nur die direkt
vergebenen Zugriffe der Ebene: Wer auf dem Konto steht, erbt die Rolle auf
jede Property, taucht dort in `list-access -p` aber nicht auf.

`add-access` prüft vorab, ob die Adresse schon eine Bindung auf der Ebene hat,
und meldet dann „Bereits vorhanden" samt Rolle. Eine abweichende Rolle ändert
es **nicht** - dafür `remove-access` und danach `add-access`.

### Schreibende Operationen: Rechte

`create-custom-dimension`, `data-retention --set`, `create-property` und
`create-web-stream` fordern den Scope `analytics.edit` an; alle uebrigen
Subcommands bleiben auf `analytics.readonly`. Der Service Account muss dafuer in
der Property als **Bearbeiter** hinterlegt sein — als *Betrachter* quittiert die
API mit `403`. Rolle setzen unter GA4 → Verwaltung → Property-Zugriffsverwaltung.

**`create-property` braucht die Bearbeiter-Rolle auf Ebene des Accounts**
(Verwaltung → Kontozugriffsverwaltung), weil die neue Property noch keine
eigene Zugriffsliste hat. Rechte, die nur je Property vergeben sind, reichen
dafür nicht. Auf die neue Property erbt der Service Account die Kontorolle,
`create-web-stream` geht danach ohne weiteren Schritt.

**Die Zugriffsverwaltung braucht die Rolle Administrator** auf der Ebene, auf
der sie arbeitet - auch `list-access`, das nur liest. Mit Bearbeiter oder
weniger quittiert die API mit `403 PERMISSION_DENIED`. Die drei Subcommands
nutzen die Admin API v1alpha (`accessBindings`) mit dem Scope
`analytics.manage.users` bzw. `analytics.manage.users.readonly`.

## Workflow

### Abfragen

1. `instance-analytics.json` pruefen — falls nicht vorhanden, `setup` ausfuehren
2. Property-ID per grep in `instance-analytics.json` nachschlagen
3. Report/Realtime/Metadata Subcommand mit passenden Parametern ausfuehren
4. Bei unbekannten Dimensions/Metriken: `metadata` mit `--search` nutzen

### Neue Site einrichten

1. `create-property`, mit `--like` auf eine vergleichbare Property;
   Unternehmensgröße und Geschäftsziele danach in der GA4-Oberfläche setzen
2. `list-streams` auf der neuen Property, dann `create-web-stream` - liefert die
   Messungs-ID (`G-…`) für die Website
3. `data-retention --set 14` - eine neue Property steht auf 2 Monaten
4. Custom Dimensions anlegen, falls die Vorlage welche hat (`list-custom-dimensions`
   auf der Vorlage)
5. `setup`, damit `instance-analytics.json` die neue Property kennt

## Hinweise

- Ausgabe ist Tab-separiert (fuer einfaches Weiterverarbeiten)
- `--json` liefert die rohe API-Antwort
- Datumsbereiche: `7daysAgo` bis `today` ist der Default
- Sortierung: `-feld` absteigend, `+feld` aufsteigend
- Filter: einfaches `dimension==wert` Format
- Realtime-Daten umfassen die letzten 30 Minuten
