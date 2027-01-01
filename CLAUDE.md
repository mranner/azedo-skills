# azedo-skills – Claude Context

Repo der azedo-Skills für Claude Code (GitHub: `mranner/azedo-skills`). Hier wird
entwickelt und gepusht; die Arbeitsrechner holen den Stand per `git pull`.

## Das Repo ist public

**Alles hier ist öffentlich lesbar — auch jede frühere Fassung über die
Commit-Historie.** Ein nachträglich entfernter Wert bleibt abrufbar; Löschen im
Arbeitsbaum ist kein Zurücknehmen.

Der Prüfmaßstab sind **Kunden- und Mitarbeiterdaten**. Der eigene Firmenname und
generische Funktionsadressen wie `claude@azedo.at` sind unkritisch und brauchen keine
Bereinigung - wer sie ersetzt, ändert Text ohne Gewinn. Folgendes gehört dagegen **nie**
in Skill-Dateien, Scripts, Beispiele, Kommentare, README oder Changelog:

- **Kunden** — Namen, Domains, Hostnames, Projekt-/Ticket-Keys, wwwuser, Jail-Namen,
  Pfade, Details zu deren Sicherheitsarchitektur (SSO, MFA-Produkt, Zugangswege)
- **Personen** — Klarnamen, Login-Namen, personenbezogene E-Mail-Adressen, accountIds,
  Aliase; eigene wie fremde. Auch Vornamen in Beispieltexten. Rollenadressen ohne
  Personenbezug sind davon nicht betroffen
- **Eigene Infrastruktur** — konkrete Hostnames, Jail- und Pfadstruktur, interne IPs,
  Whitelists, welcher Host welchen Dienst trägt. Nicht gemeint ist der Firmenname als
  solcher
- **Credentials jeder Art** — Tokens, API-Keys, Passwörter, Pushover-User-Keys,
  Backup-Dateien mit eingebetteten Geheimnissen (z.B. SwOS-`.swb`)
- **Konkrete Vorgangs-IDs** — Issue-Nummern, Kommentar-/Attachment-IDs

Stattdessen: Platzhalter (`example.org`, `example.at`, `<username>`, `<dev-host>`)
oder generische Beispiele (`Max Mustermann`, `Karin Musterfrau`). Was ein Skill zur
Laufzeit wirklich braucht, kommt aus einer **Config außerhalb der Repos**
(`~/.claude/<skill>.json`, `.env`) mit einer `*.json.example`-Vorlage im Skill;
Infrastruktur-Details werden aus dem **Infra-Wiki** nachgeschlagen statt dupliziert
(siehe `wp-sync-dev`: `/wiki query "DEV-Webhost"` statt hartkodiertem Hostnamen).

Beim Anlegen einer neuen Config **niemals mit Platzhalterwerten vorbelegen** — ein
Skill, der still an `ich@example.org` sendet, ist schlimmer als einer, der mit
klarer Meldung abbricht. `install.sh` weist nur auf die fehlende Datei hin.

Ein Changelog-Eintrag ist Prosa über einen vergangenen Vorgang: dort reicht kein
Suchen-und-Ersetzen, der Satz muss ohne den Namen weiterhin stimmen („Auslöser:
eine der genutzten Instanzen läuft auf Cloud" statt des Kundennamens).

Vor jedem Push prüfen — die Muster, die in der Praxis durchgerutscht sind:

```bash
git diff --stat @{u}..    # nur die eigenen Aenderungen pruefen, nicht die Historie
rg -n -o '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' -g '!.git' . | grep -Ev 'example|@azedo\.at'
rg -n '\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b' -g '!.git' .
rg -n -f ~/.claude/kundendomains.txt -g '!.git' .    # Liste liegt ausserhalb des Repos
```

Der Pfad `.` ist Pflicht: ohne ihn liest `rg` STDIN, sobald das kein Terminal ist - in
einer Agent-Session wartet der Befehl dann still, statt zu suchen.

Die Kundendomains stehen bewusst **nicht** hier - eine Liste im Repo waere selbst das
Leck, das sie verhindern soll. Ohne die Datei entfaellt der dritte Lauf; dann die
geaenderten Zeilen von Hand durchsehen. Gegriffen wird der eigene Diff: die Historie
laesst sich ohnehin nicht mehr bereinigen, und ihre Treffer verdecken sonst die neuen.

## Release-Workflow

Änderungen sind erst dann fertig, wenn sie beim Konsumenten ankommen. Jedes
Release läuft über ein Script, mit dem Eintragstext (nur die Aufzählung, ohne
Überschrift) in einer Datei:

```bash
python3 scripts/release.py --entry <datei> [--minor]
```

Es zählt `VERSION` hoch (Patch, mit `--minor` Minor), setzt den Eintrag oben in
`CHANGELOG.md`, ersetzt den Changelog-Abschnitt im `README.md` (dort nur die
aktuelle Version) und zieht die `# version`-Zeilen der Scripts nach.

**Patch ist der Default, auch für kleine neue Optionen.** Prüffrage vor `--minor`:
Ermöglicht die Änderung etwas, das vorher unmöglich war (neuer Skill, neuer
Einsatzbereich), oder war es nur kaputt oder unbequem? Nur der erste Fall ist ein
Minor, und er lässt sich in einem Satz benennen. Im Zweifel fragen. Ein Release je
Vorhaben, nicht je Edit: Fix, Testscript und Doku zum selben CR gehen in einen
Eintrag, ebenso weitere Teiländerungen, solange nichts committet ist.

Eine beauftragte Änderung wird ohne eigene Rückfrage committet und gepusht, nach
der Prüfung oben: ohne Push kommt sie bei keinem Konsumenten an.

`VERSION` nie von Hand setzen, auch nicht vorab: das Script zählt vom Stand
im Arbeitsverzeichnis weiter, ein vorgezogenes 1.75.16 wurde so zu 1.75.17.
Auch `git checkout VERSION` hilft dann nicht, solange die Datei noch gestaged
ist - es stellt den gestagten Stand wieder her, nicht den letzten Commit.

**Die Version steht ausschliesslich in `VERSION`.** Kein Skill fuehrt sie
zusaetzlich im Frontmatter: eine zweite Stelle wird bei Releases vergessen und
steht danach falsch da - genau so waren `einfache-sprache`, `humanizer-de` und
`wie-bitte` auf 1.37.0, 5.2.0 und 1.46.0 stehengeblieben. Was ein Skill an
Herkunft mitbringt, ist davon unberuehrt: in `humanizer-de` nennt
`upstream_version` die Fassung des urspruenglichen Autors und veraltet durch
unsere Releases nicht.

**Ausnahme: der Kopfkommentar der Scripts.** Viele Scripts fuehren im Dateikopf
ein `# version <x.y.z>` - die `.py`-Scripts in `wiki`, `swaks`, `mail-as-me` und
`einfache-sprache` ebenso wie die Haupt-Scripts ohne Endung (`kanboard`, `imap`,
`pushover` u.a.).
Das ist bewusst so entschieden (2026-09-17) und **gehoert zu jedem Release
mitgezogen**, sonst faellt es in dieselbe Luecke wie das frueher dort gefuehrte
Frontmatter-Feld - vor der Angleichung stand `audit-wiki.py` auf 1.51.6 und die
Scripts von `einfache-sprache` auf 1.37.0, waehrend `VERSION` bei 1.59.2 lag.
`release.py` erledigt das; `skills-review-guard.py` zaehlt einen Skill, dessen
Diff nur aus diesen Zeilen besteht, nicht als geaendert.

Commit-Konvention: `CR<id>: <skill> - <was geändert wurde> (<version>)`, das
Präfix `CR<id>: ` nur bei aktivem CR-Kontext, sonst ohne Präfix.
Beispiel: `CR4426: swos - poe-voltage (poe.b i03) + gemeinsame Write-Basis (1.26.1)`

## Neuer Skill

### Stil der `description`

Anthropic hat dazu zwei Quellen, die sich widersprechen: `plugin-dev/skill-development`
verlangt die dritte Person („This skill should be used when …"), der neuere
`skill-creator` aus `anthropic-agent-skills` schreibt seine eigene Description
dagegen im Imperativ („Use when users want to …") und raet ausdruecklich zu
trigger-freudigen Formulierungen, weil Claude Skills eher unter- als
uebertriggert.

**Massgeblich ist die neuere Quelle**, also das hier ueberall verwendete Muster:
zuerst was der Skill tut, dann „Nutze diesen Skill wenn der User …" bzw. „Auch
bei …" mit woertlichen Nutzerformulierungen, zum Schluss `Trigger: /name.`
Festgelegt 2026-09-08, damit die Frage nicht bei jedem neuen Skill neu
aufgemacht wird.

Seit 2026-10-14 gilt dabei **eine woertliche Formulierung pro Fall**: Synonyme
fuer denselben Fall werden zusammengelegt, weil die `description` in jedem Turn
im Kontext liegt. Begruendung und die uebrigen Schreibregeln: Skill
`writing-for-agents`.

### Notation

Die `description` im Frontmatter gehoert als Block-Scalar notiert:

```yaml
description: >
  Was der Skill tut. Trigger: /beispiel.
```

Unquotiert bricht sie in jedem strikten YAML-Parser ab, sobald ein Doppelpunkt mit
folgendem Leerzeichen im Text steht - und das tut er in jedem `Trigger: /name.`.
Claude Code parst tolerant und zeigt den Fehler nicht; andere Harnesses, die
dieselben Skills ueber `~/.agents/skills/` einbinden, ueberspringen den Skill
stattdessen still und fallen auf eine alte Kopie zurueck. Der Fehler faellt damit
erst dort auf, wo niemand ihn sucht.

### Pruefen mit `scripts/lint-skills.py`

Vor dem Push prueft `python3 scripts/lint-skills.py` (ohne Argumente, im
Repo-Wurzelverzeichnis) das Frontmatter aller Skills: Pflichtfelder, `name`
gegen den Verzeichnisnamen, kebab-case, Laengengrenzen, die Block-Scalar-Regel
von oben, `version` im Frontmatter und unbekannte Schluessel. Ebenso, ob jeder
Skill in der Liste von `install.sh` steht - fehlt er dort, bekommt eine frische
Installation keinen Symlink, und auf der eigenen Maschine faellt das nie auf.
Und ob CHANGELOG.md einen Abschnitt `### <x.y.z>` fuer die Version in
`VERSION` hat - bei 1.70.2 bis 1.70.6 war nur `VERSION` hochgezaehlt worden.
Ebenso, ob jede Kopfzeile `# version <x.y.z>` der Scripts auf `VERSION` steht.
Und ob eine SKILL.md ein `$` mit Ziffer enthält: Claude Code ersetzt es beim Laden
mit Argumenten durch ein Argumentwort, ein `xargs`-Beispiel mit Positionsparameter
läuft dann still mit falschen Werten.
Exit 0 heisst sauber, Exit 1 nennt die Fehler; Warnungen (unbekannter
Schluessel, Body ueber 500 Zeilen, Description ab 600 Zeichen, verwaister
Name in `install.sh`) aendern den
Exit-Code nicht. Einzelne Skills gehen als Argument.

Zwei Hooks, beide von `install.sh` eingerichtet, setzen das durch:

- **Git `pre-commit`** ruft `lint-skills.py` auf und blockiert den Commit bei Fehlern -
  auch bei Commits von Hand. Geprüft werden neben dem Frontmatter die mechanischen
  Anthropic-Regeln: reservierte Wörter im `name`, XML-Tags, Referenzen nur eine Ebene
  tief, Inhaltsangabe in Referenzen über 100 Zeilen (die letzten beiden als Warnung).
- **Claude-Code-`PreToolUse`** (`scripts/skills-review-guard.py`) blockiert `git commit`,
  solange Dateien in einem Skill-Verzeichnis geändert sind, und gibt die Checkliste der
  Regeln aus, die ein Script nicht prüfen kann. Nach der Prüfung geht der Commit mit
  `# SKILL_REVIEW_OK` am Befehlsende durch.

Warnungen und Checklistenpunkte zu einem Skill, der inhaltlich geändert wird, im
selben Zug beheben, auch wenn sie schon vorher bestanden. Skills, die nur der
Versions-Bump berührt, sind nicht gemeint.

Beim Anlegen eines neuen Skills **`install.sh` mitpflegen**: die Skill-Liste dort ist
hartcodiert. Fehlt der Name, bekommt eine frische Installation keinen Symlink und der
Skill existiert für den Konsumenten nicht — auf einer Maschine, die ihn schon per
Git-Hook verlinkt hat, fällt das nicht auf.

## Konsumenten-Seite (nicht hier, aber davon abhängig)

Auf den Arbeitsrechnern liegt ein Klon unter `~/.claude/azedo-skills/`, die einzelnen
Skills sind nach `~/.claude/skills/<name>` symverlinkt. `install.sh` richtet einen
Git-Hook ein, der neue Skills nach einem `git pull` automatisch verlinkt; Permissions
landen in `~/.claude/settings.json`. Heißt: gepusht wird hier, geholt wird dort per
`git pull` — dort wird nie editiert.

## Temporäre Dateien

`.tmp/` gehört **nicht** ins Repo. Die Skills weisen ihre Nutzer an, temporäre Dateien
ins Projekt-`.tmp/` zu legen; im Repo selbst darf davon nichts landen. Besonders heikel:
SwOS-`.swb`-Sicherungen enthalten das Switch-Passwort im Klartext — solche Dateien
niemals einchecken (siehe „Das Repo ist public").

Das Projekt-`.tmp/` wird mit Modus 700 angelegt (`mkdir -m 700 .tmp`, in Scripts
`os.makedirs(..., mode=0o700)`). Ist das Projektverzeichnis zugleich ein Docroot,
liefert der Webserver sonst aus, was ein Skill dort ablegt - Task-Exporte,
Mail-Entwürfe, DB-Dumps. Mit 700 kann der Webserver-User nicht lesen. Das gilt für
jedes Script, das `.tmp/` selbst anlegt (`kanboard`, `imap`, `swos`).
