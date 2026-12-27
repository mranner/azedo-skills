# Verträge und Lizenzen — Subcommand-Referenz

**Inhalt:** Voraussetzung · Verträge · Lizenzen · Feldregeln

Wiederkehrende Kundenverträge (Webspace, Domain, SSL, Plugin-Lizenz) mit ihrem
Rechnungsrhythmus und die eingekauften Lizenzen dazu.

## Voraussetzung

Die Befehle brauchen das Kimai-Plugin
[`mranner/kimai-contracts`](https://github.com/mranner/kimai-contracts) auf der
Instanz, ohne Plugin kennt die API die Endpunkte nicht. Lizenzen und
Einkaufspreise sieht nur ein Token mit dem Recht `view_contracts_licenses`.

## Verträge

```bash
python3 "$SKILL_DIR/kimai" list-contracts [--visible <1|2|3>] [--customer <id>] \
  [--license <id>] [--term-months <n>] [--due-until <YYYY-MM-DD>] \
  [--external-id <id>] [--search "<text>"] [--order-by <feld>] [--order <ASC|DESC>]
python3 "$SKILL_DIR/kimai" get-contract <id>
python3 "$SKILL_DIR/kimai" create-contract --name "<vertrag>" \
  (--customer <id> | --customer-name "<text>") [--comment "<text>"] \
  [--start <datum>] [--end <datum>] [--visible <0|1>] [--price <betrag>] \
  [--term-months <n>] [--last-invoice-date <datum>] [--invoice-by-email <0|1>] \
  [--license <id>] [--allow-duplicate]
python3 "$SKILL_DIR/kimai" update-contract <id> [<id> …] [dieselben Felder]
python3 "$SKILL_DIR/kimai" delete-contract <id>
```

- **`--visible`** bei `list-contracts`: `1` aktiv (Default), `2` inaktiv, `3` alle.
- **`--due-until`** liefert alle Verträge, die an oder vor dem Tag fällig sind,
  also auch überfällige. Beispiel für den Rechnungslauf eines Monats:
  `list-contracts --due-until 2027-01-31 --order-by due_date`.
- **`--search`** durchsucht Kunde, Vertrag und Anmerkung. Die Datenbank vergleicht
  ohne Akzente: „ö“ findet auch „o“, „ß“ auch „ss“.
- **`update-contract` mit mehreren IDs** setzt bei allen dieselben Werte, etwa
  nach einem Rechnungslauf das Rechnungsdatum oder beim Zuordnen dieselbe Lizenz:
  `update-contract 12 15 18 --last-invoice-date 2027-01-05`. Jeder Erfolg steht
  auf stderr; bricht ein Aufruf mit einem API-Fehler ab, sind die IDs davor schon
  geändert.
- **Nur die angegebenen Optionen** werden gesendet. Ein leerer Wert löscht das
  Feld: `update-contract 12 --end ""`.
- **Doppelte Verträge** (gleicher Kunde, Name und Anmerkung, ohne Groß/Klein)
  lehnt die API mit `400` ab und nennt die vorhandenen. `--allow-duplicate`
  speichert trotzdem. Geprüft wird nur beim Anlegen und wenn sich Kunde, Name oder
  Anmerkung ändern.

## Lizenzen

```bash
python3 "$SKILL_DIR/kimai" list-licenses [--search "<text>"] [--order-by <feld>] [--order <ASC|DESC>]
python3 "$SKILL_DIR/kimai" get-license <id>
python3 "$SKILL_DIR/kimai" create-license --name "<name>" [--vendor "<text>"] \
  [--purchase-price <betrag>] [--currency <EUR|USD|…>] [--term-months <n>] \
  [--renewal-date <datum>] [--cancelled-date <datum>]
python3 "$SKILL_DIR/kimai" update-license <id> [dieselben Felder]
python3 "$SKILL_DIR/kimai" delete-license <id>
```

Eine Lizenz deckt viele Verträge ab, deshalb steht der Einkaufspreis an der Lizenz
und nicht am Vertrag. `--term-months ""` heißt Lifetime. Wird eine Lizenz
gelöscht, bleiben ihre Verträge und verlieren nur den Verweis.

## Feldregeln

- **`due_date`** wird berechnet (`last_invoice_date` + `term_months`, das Tagesdatum
  auf das Monatsende begrenzt) und ist nicht setzbar. Ohne letzte Rechnung bleibt
  es leer.
- **`visible`** (aktiv) ist unabhängig von `end`: Ein aktiver Vertrag kann ein
  geplantes Ende haben, ein inaktiver keines.
- **Kunde:** `customer_label` ist der Anzeigename, `customer` die Kimai-ID,
  `customer_name` der Text. Wird ein Kimai-Kunde verknüpft und ist der Text leer,
  füllt die API ihn mit dessen Namen. Ausgeblendete Kimai-Kunden lassen sich nicht
  verknüpfen (`400`, „The selected choice is invalid.“).
- **`price`** ist netto in EUR je Laufzeit, nicht je Jahr.
- **Schreibweise:** Antworten verwenden snake_case (`last_invoice_date`), die
  Optionen des Scripts senden die camelCase-Namen der API selbst.
- **`external_id`** ist eindeutig und kennzeichnet Datensätze aus einem Import;
  über die API-Option `externalId` lässt sich ein Import wiederholen, ohne
  Duplikate zu erzeugen.
