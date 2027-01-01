---
name: google-insights
description: >
  Google Analytics 4 und Search Console: Besucher, Traffic, Realtime und
  Conversions; Suchbegriffe, Klicks, Position, Index-Status, Sitemaps. Legt auch
  GA4-Properties und Datenstreams an und vergibt Zugriffe. Auch bei "wie viele
  Besucher", "welche Messungs-ID", "gib X Zugriff auf GA4", "wie ranken wir",
  "ist die Seite indexiert". Trigger: /google-insights, /ga4, /gsc.
---

# google-insights - Google Analytics 4 und Search Console

Ein Script je Dienst, beide im Skill-Verzeichnis. Vor dem ersten Aufruf die
Referenz des Dienstes lesen:

| Frage | Script | Referenz |
|---|---|---|
| Verhalten **auf** der Site: Besucher, Seiten, Quellen, Events; Property, Messungs-ID, Zugriffe | `google-analytics` | [references/analytics.md](references/analytics.md) |
| Auftritt in der **Google-Suche**: Suchbegriffe, Klicks, Position, Indexierung, Sitemaps | `google-search-console` | [references/search-console.md](references/search-console.md) |

**Aufruf:** `python3 "$SKILL_DIR/<script>" <subcommand> [options]`, `$SKILL_DIR`
ist das Base Directory dieses Skills.

## Setup

- Python >= 3.11 mit Package `cryptography` (JWT-Signierung)
- Ein Service Account für beide Dienste: JSON unter
  `~/.config/ga4-service-account.json`, anderer Pfad über `GA4_SERVICE_ACCOUNT`
  bzw. `GSC_SERVICE_ACCOUNT`
- Der Service Account muss in jeder Property hinterlegt sein, die nötige Rolle
  steht in der Referenz

```bash
python3 "$SKILL_DIR/google-analytics" setup
python3 "$SKILL_DIR/google-search-console" setup
```

`setup` testet die Anmeldung und schreibt die erreichbaren Properties nach
`instance-analytics.json` bzw. `instance-search-console.json` ins
Skill-Verzeichnis. Fehlt die Datei, zuerst `setup` ausführen.
