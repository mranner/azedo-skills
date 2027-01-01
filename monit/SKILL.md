---
name: monit
description: >
  M/Monit-Zentrale: Status aller Hosts und ihrer Dienste, aktive Fehler und
  Ereignisverlauf abfragen, Dienste über M/Monit steuern. Auch bei "sind alle
  Server grün", "wann ist der Dienst zuletzt ausgefallen". Trigger: /monit.
---

# monit -- M/Monit-Zentrale

Nur für die Zentrale (HTTP-API von M/Monit ab 4.4). Arbeiten am monit auf einem Host
(`monitrc`, Checks, `monit reload`) laufen per SSH, Abläufe dazu stehen im Infra-Wiki (`/wiki`).

**Aufruf:** `python3 "$SKILL_DIR/monit" <subcommand> [options]`, Ausgabe ist JSON.

```bash
# Übersicht, gefiltert auf Probleme bzw. auf einen Teil des Hostnamens
python3 "$SKILL_DIR/monit" hosts [--led red,orange,gray] [--host <teil>]

# Dienste eines Hosts, mit --stats auch die Messwerte (lang)
python3 "$SKILL_DIR/monit" host <host> [--stats]

# aktive Fehler, mit --all der ganze Verlauf
python3 "$SKILL_DIR/monit" events [--host <host>] [--all] [--limit 50]

# Dienste steuern: start, stop, restart, monitor, unmonitor
python3 "$SKILL_DIR/monit" action <aktion> <host> <dienst> [<dienst> ...] [--yes]
```

`<host>` ist der Hostname oder ein eindeutiger Teil davon.

## Dienste steuern

1. `action` ohne `--yes` aufrufen: zeigt Host, Dienste und ihren jetzigen Zustand, sendet
   nichts, Exit-Code 1.
2. Abhängige Dienste klären: `unmonitor` und `stop` wirken auch auf Dienste, die per
   `depends on` am genannten hängen, die Vorschau zeigt sie nicht. Am Host
   `grep -rn "depends on" <monit.d>`. `monitor` holt sie nicht zurück, sie dort mit angeben.
3. Dem User Aktion, Host und alle betroffenen Dienste nennen und die Freigabe abwarten. Sie
   gilt für genau diesen Aufruf.
4. Denselben Aufruf mit `--yes` absetzen.
5. Nach dem nächsten Zyklus des Agenten (`set daemon`, oft 2 Minuten) mit `host` prüfen, dass
   der neue Zustand da ist. Erst dann gilt die Aktion als ausgeführt. `… pending` im Status
   zählt nicht: das zeigt M/Monit auch nach einem fehlgeschlagenen Aufruf.

`Cannot connect to Monit at <ip>:2812`: M/Monit verbindet sich für Aktionen selbst zum
Agenten, der Status kommt dagegen vom Agenten. Für Aktionen müssen Firewall und die
`allow`-Zeilen der `monitrc` die Adresse von M/Monit zulassen. Sonst per SSH mit
`monit <aktion> <dienst>` am Host steuern.

## Ergebnisse lesen

- **Der Status ist die letzte Meldung des Agenten**, kein Live-Test. Bei `heartbeat: dead`
  ist er veraltet, dann den Host direkt prüfen.
- **Ein Host fehlt in der Liste:** Er meldet nicht an M/Monit. Das sagt nichts über seinen
  Zustand.
- `state` in `events`: `error` ist ein Fehler, `success` die Entwarnung, `change` eine
  Änderung (Prüfsumme, Neustart).

## Setup

In `~/.env` (oder `.env` im Arbeitsverzeichnis, anderer Pfad über `MMONIT_ENV`):

```
MMONIT_URL=https://mmonit.example.org
MMONIT_USER=<username>
MMONIT_PASSWORD=<kennwort>
```

Der Benutzer braucht in M/Monit eine Rolle mit "View", für `action` zusätzlich
"Service Actions", und kein 2FA.
