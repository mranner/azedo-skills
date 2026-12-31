---
name: wetter
description: >
  Wetter für Orte in Österreich von GeoSphere Austria: Vorhersage stündlich
  für ~60 h, Nowcast für ~3 h, amtliche Warnungen. Auch bei "wie wird das
  Wetter in X", "regnet es morgen in X", "gibt es Wetterwarnungen für X".
  Trigger: /wetter.
---

# wetter -- GeoSphere Austria Wetter

Vorhersage, Nowcast und Warnungen werden über das gebundelte Script `wetter`
(Python >=3.11, stdlib only, im Skill-Verzeichnis) abgefragt.

**Aufruf:** `python3 "$SKILL_DIR/wetter" <subcommand> <ort> [options]`

`$SKILL_DIR` ist das Base Directory dieses Skills (dort wo diese SKILL.md liegt).

Keine Authentifizierung, kein API-Key nötig. Datenquelle: GeoSphere Austria
Data Hub (CC BY 4.0) und die amtliche Warn-API (warnungen.zamg.at).

## Standort

`<ort>` ist entweder ein **Ortsname** (wird via OpenStreetMap/Nominatim auf
Österreich beschränkt geocodiert) oder **Koordinaten** als `lat,lon`:

```bash
python3 "$SKILL_DIR/wetter" forecast Graz
python3 "$SKILL_DIR/wetter" forecast 47.07,15.44
```

Bei mehrdeutigen oder nicht gefundenen Namen: Koordinaten angeben.

## Subcommands

### Stundenvorhersage (AROME, ~60 h)

```bash
python3 "$SKILL_DIR/wetter" forecast <ort> [--tage 1-3] [--json]
```

Stündliche Werte des Modells `nwp-v2-1h-1km` (1 km Raster), Horizont
ca. 60 Stunden. Ausgabe: pro Tag Min/Max-Temperatur, Niederschlagssumme,
maximale Böen; dazu 3-stündliche Zeilen mit Temperatur, relativer Feuchte
(`rF %`), Zustand und Wind. `--tage` steuert die Anzahl Tage (Standard 2).

Oben wird — wie im Nowcast — ein **aktueller Messwert** der nächsten
Favoritenstation angezeigt (echter Stationswert, siehe Nowcast-Abschnitt und
Hinweise). Im `--json` als `messwert`-Block.

Ist der Modelllauf älter als 12 h, steht oben ein `Achtung:`-Hinweis mit dem
Ende der Vorhersage (im `--json` als `hinweis`). Den Hinweis an den
User weitergeben, statt fehlende Tage als ruhiges Wetter zu lesen, und unter
`https://dataset.api.hub.geosphere.at/v1/datasets` nachsehen, ob es ein
Nachfolgemodell `nwp-v*` gibt: eine abgelöste Version liefert ihren letzten
Lauf ohne Fehlermeldung weiter aus.

### Nowcast (~3 h, 15-Minuten-Schritte)

```bash
python3 "$SKILL_DIR/wetter" nowcast <ort> [--json]
```

Nahzeitvorhersage `nowcast-v1-15min-1km` (1 km Raster): nächste ~3 Stunden
in 15-Minuten-Schritten mit Temperatur, relativer Feuchte (`rF %`),
Wind/Böen und Niederschlag.

Zusätzlich wird oben ein **aktueller Messwert** einer TAWES-Station
(`station/current/tawes-v1-10min`) angezeigt — Stationsname, Distanz,
Temperatur, Feuchte, Taupunkt und Wind. Das ist ein echter Messwert im
Gegensatz zu den interpolierten Modellwerten der 15-Minuten-Schritte.

Es werden **ausschließlich Favoritenstationen** herangezogen (kuratierte
Liste, siehe unten). Von diesen wird die nächstgelegene mit **frischen** Daten
gewählt; veraltete Werte (älter als 2 h) werden übersprungen. Ist keine
Favoritenstation gesetzt oder liefert keine aktuelle Daten, läuft der Nowcast
ohne Messwert-Header weiter. Im `--json` steht der Messwert als
`messwert`-Block.

### Stationen (Favoriten-Auswahl)

```bash
python3 "$SKILL_DIR/wetter" stations <ort> [--anzahl N] [--json]
```

Listet die nächstgelegenen TAWES-Stationen mit Distanz und aktuellem Messwert
(bzw. "keine aktuellen Daten"/"veraltet"). Dient zum Auswählen der Favoriten.
Favoriten sind mit `*` markiert. `--anzahl` steuert die Anzahl (Standard 8).

### Wetterwarnungen

```bash
python3 "$SKILL_DIR/wetter" warnungen <ort> [--json]
# Aliase: warn, warnings
```

Aktive amtliche Warnungen für die Gemeinde am angegebenen Punkt. Pro Warnung:
Typ (Sturm, Regen, Schnee, Glatteis, Gewitter, Hitze, Kälte), Stufe (gelb/
orange/rot), Zeitraum sowie Text, Auswirkungen und Empfehlungen.

## Workflow

1. Ort aus der Anfrage ableiten (Name oder Koordinaten).
2. **Favoriten sicherstellen (nur bei `forecast`/`nowcast`):** Existiert
   `~/.claude/wetter-favorites.json` nicht, zuerst `stations <ort>` aufrufen,
   dem User die nächsten Stationen mit Distanz und Frische-Status zeigen und
   fragen, welche als Favoriten gespeichert werden sollen. Danach die Datei im
   dokumentierten Format anlegen (siehe Hinweise). Erst dann mit dem
   eigentlichen Subcommand fortfahren. Existiert die Datei bereits, diesen
   Schritt überspringen. (Bei `warnungen` entfällt der Schritt — Warnungen
   nutzen keine Favoriten.)
3. **Kontakt sicherstellen (nur beim Geocoding per Ortsname):** Ist der Ort ein
   **Name** und existiert weder die Umgebungsvariable `WETTER_CONTACT` noch
   `~/.claude/wetter.json`, den User **einmalig** fragen, ob eine
   Kontaktadresse für die User-Agent-Zeile hinterlegt werden soll (Nominatim
   wünscht sie, siehe Hinweise). Bei Zusage die Datei anlegen:
   ```bash
   printf '{\n  "contact": "<adresse>"\n}\n' > ~/.claude/wetter.json
   ```
   Bei **Ablehnung** die Datei mit leerem Wert anlegen, damit die Frage nicht
   in jeder neuen Session wiederkommt — der Skill wertet das wie "kein Kontakt"
   und läuft vollständig:
   ```bash
   printf '{\n  "contact": ""\n}\n' > ~/.claude/wetter.json
   ```
   Wurden **Koordinaten** (`lat,lon`) angegeben, entfällt der Schritt: dann
   geht gar kein Request an Nominatim.
4. Passenden Subcommand wählen: `forecast` (heute/morgen), `nowcast`
   (nächste Stunden), `warnungen` (Unwetter/Warnlage).
5. Ausgabe dem User lesbar zusammenfassen; bei Bedarf `--json` für Weiter-
   verarbeitung.

## Hinweise

- Alle Zeiten werden in lokaler Zeit (Europe/Vienna) ausgegeben.
- Der Wetterzustand (wolkenlos/wolkig/... + Niederschlag) wird aus den
  dokumentierten Feldern **Bewölkung (tcc)** und **Niederschlag** abgeleitet.
  GeoSphere publiziert keine numerische Legende für den rohen Symbol-Code
  `sy`; dieser wird nur im `--json`-Output mitgegeben, nicht interpretiert.
- Modellgebiet-Grenzen (bbox): Österreich und angrenzender Alpenraum.
  Koordinaten außerhalb werden abgelehnt.
- Niederschlags-Summen der Vorhersage kommen aus `tp` (gesamt, pro Stunde).
  `rain` + `sf` liegen bei Mischniederschlag darunter.
- Geocoding nutzt OpenStreetMap/Nominatim (Fair-Use, ein Request pro Ortsname).
  Für wiederholte Abfragen desselben Orts besser Koordinaten verwenden.
- **Kontaktadresse im User-Agent.** Nominatim verlangt eine identifizierende
  User-Agent-Zeile und wünscht bei nennenswertem Abrufvolumen eine
  Kontaktmöglichkeit. Sie steht **nicht** im Skript, sondern kommt aus
  `WETTER_CONTACT` (Umgebungsvariable, hat Vorrang) oder `contact` in
  `~/.claude/wetter.json`:
  ```json
  { "contact": "ich@example.org" }
  ```
  Ohne beides sendet der Skill `azedo-wetter-skill/1.0` ohne Kontakt — für
  gelegentliche Abfragen ausreichend. Vorlage: `wetter.json.example` im
  Skill-Verzeichnis.
- **Favoritenstationen** liegen in `~/.claude/wetter-favorites.json`:
  ```json
  { "favorites": [
      { "id": "11238", "name": "Graz/Straßgang" },
      { "id": "11240", "name": "Graz-Thalerhof-Flughafen" } ] }
  ```
  Fehlt die Datei, wird sie beim ersten `forecast`/`nowcast`-Aufruf angelegt
  (siehe Workflow Schritt 2): `stations <ort>` auflisten, den User wählen
  lassen, Datei schreiben. Bis dahin läuft der Nowcast ohne Messwert-Header.
  Hintergrund: die nächste Station ist oft eine inoffizielle Messstelle ohne
  aktuelle Daten — deshalb eine kuratierte Liste statt "nächste Station".
- Der Messwert-Header im Nowcast fragt jede Favoritenstation einzeln ab (ein
  HTTP-Request pro Favorit), weil die current-API bei Mehr-Stationen-Requests
  auf einen gemeinsamen Zeitstempel ausrichtet und veraltete Stationen frische
  auf null ziehen würden. Die Distanz wird je Station mit ausgegeben.
- Warnungen enden mit ihrem Ablaufzeitpunkt; ist nichts aktiv, meldet der
  Skill "Keine aktiven Warnungen".
