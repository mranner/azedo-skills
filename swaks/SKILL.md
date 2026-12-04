---
name: swaks
description: >
  Versendet E-Mails über swaks: Text, HTML, Anhänge; legt sie per IMAP in
  "Gesendet" oder statt des Versands als Entwurf ab. Nur der Versand - soll
  die Mail nach dem Nutzer klingen, vorher mail-as-me. Auch bei "schick mir
  das", "send this to X". Trigger: /swaks.
---

# swaks – E-Mail versenden

E-Mails werden über `swaks` via einen Postfix-Server versendet.

**Gesendet wird ausschliesslich über `build_mail.py --send`.** Der Helper baut
die `.eml`, lädt den Versandweg, ruft `swaks` auf und prüft das Ergebnis. `swaks`
von Hand aufzurufen ist kein zweiter, gleichwertiger Weg: die Zugangsdaten gibt
der Helper bewusst nicht heraus — `--show-config` und `--swaks-env` zeigen das
Passwort maskiert als `<gesetzt>`. Wer diesen Literalstring als Passwort
weiterreicht, bekommt vom Relay `535 5.7.8 Error: authentication failed`, und es
geht keine Mail raus. Auch die einfacheren Fälle in
`references/bausteine.md` gehen über den Helper - einen zweiten Versandweg gibt
es nicht.

**`--swaks-env` ist eine reine Anzeige.** Die Ausgabe nie per `eval` an `swaks`
geben, auch nicht als Rezept in einem Projekt-Workflow - versendet wird nur
mit `--send`.

## Defaults (`.claude/swaks.json`)

Empfänger, Absender, Server und Message-ID-Domain stehen in einer Config-Datei,
nicht in dieser Doku. **Auflösungsreihenfolge:** projektlokal `.claude/swaks.json`
im Arbeitsverzeichnis (Vorrang) → global `~/.claude/swaks.json`.

```json
{
  "to": "ich@example.org",
  "from": "claude@example.org",
  "server": "mail.example.org",
  "message_id_domain": "example.org"
}
```

| Schlüssel           | Wirkung                                                        |
|---------------------|----------------------------------------------------------------|
| `to`                | Default für `--to` (Header und Envelope)                        |
| `from`              | Default für `--from` (Header und Envelope)                      |
| `server`            | Mailserver — **nur Fallback**, wenn die muttrc keinen `smtp_url` hat (siehe Versandweg) |
| `message_id_domain` | Domain der `Message-ID`; ohne Angabe die Domain des Absenders    |

`build_mail.py` liest `to` und `from` selbst — ohne `--to`/`--from` greifen die
Config-Werte, mit Angabe gewinnt die Kommandozeile. Den fertigen Versandweg
(Server, Port, TLS, Anmeldung) loest der Helper ebenfalls auf; vor dem Versand
kontrollieren mit:

```bash
python3 "$SKILL_DIR/build_mail.py" --show-config
```

Die Ausgabe ist eine **Anzeige**: `auth_password` steht dort maskiert als
`"<gesetzt>"` und taugt nicht als Passwortquelle für einen eigenen Aufruf.

Fehlt die Config und stehen auch keine `--to`/`--from` auf der Kommandozeile,
bricht der Helper mit einer klaren Meldung ab (kein Versand). Vorlage:
`swaks.json.example` im Skill-Verzeichnis.

**Fehlt die Config, nicht raten und nicht mit Platzhaltern senden** — sonst geht
Post an eine `example.org`-Adresse. Stattdessen die Einrichtung anstossen:

```bash
cp "$SKILL_DIR/swaks.json.example" ~/.claude/swaks.json
# danach to/from/server eintragen
```

`server` ist nur noch der Fallback ohne muttrc-`smtp_url` und taugt dann
ausschliesslich fuer interne Empfaenger (siehe Versandweg). Der regulaere Weg
nach draussen ist der Submission-Port aus der muttrc. `to`/`from` immer
erfragen, nie annehmen.

Abweichende Werte übernimmst du aus der Nutzeranfrage.

**Kommt der Entwurf aus `mail-as-me`**, gelten nicht diese Defaults, sondern der
`send`-Block aus dem Profil (`~/.claude/mail-as-me/<profil>/config.json`): `send.from`
als Absender (Header **und** Envelope), `send.account` als Konto für
`--file-sent` (fehlt es, `send.bcc` als Bcc an beide Aufrufe, siehe „Ablage").
Das ist ohne Rückfrage anzuwenden — eine Mail in der Stimme des Nutzers, die vom
Default-Absender kommt, ist beim Empfänger falsch. Details im mail-as-me-Skill,
Abschnitt „Versand: Absender und Ablage aus dem Profil".

## Arbeitsverzeichnis: pro Versand ein eigenes

**Nicht in feste Pfade wie `.tmp/mail.eml` oder `.tmp/reply/` bauen.** Laufen zwei
Sessions parallel, schreiben sie dieselben Dateien: Session A baut ihre `.eml`,
Session B überschreibt sie, Session A sendet den Inhalt von B. Der Versand meldet
dabei nichts — swaks quittiert die übertragenen Bytes, nicht die gebauten. Beim
Empfänger steht dann eine fremde Mail unter korrektem Betreff und korrekter
Anrede.

Deshalb bekommt **jeder Versand ein eigenes Verzeichnis**, das kein zweiter
Prozess kennt:

```bash
M=$(mktemp -d .tmp/mail.XXXXXX)
```

Ein `mktemp -d` unter dem Projekt-`.tmp/` reicht; das Scratchpad-Verzeichnis der
Session tut es genauso. Der gemeinsame `.tmp/` bleibt für Artefakte, die
absichtlich sessionübergreifend liegen bleiben. Fehlt `.tmp/`, mit `mkdir -m 700 .tmp` anlegen - liegt das Projekt in einem Docroot, liefert der Webserver es sonst aus.

Das allein genügt nicht — es schließt nur die häufigste Ursache aus. Die Prüfung
unmittelbar vor dem Versand (siehe „Vor dem Versand prüfen") fängt auch die
übrigen ab.

**Aufräumen übernimmt der Helper.** Endet `--send` oder `--draft` mit Exit `0`,
löscht `build_mail.py` das Verzeichnis der `.eml` - Mailtext, Zitat und Kopfdaten
sind Personendaten. Bei Exit `1` (swaks-Protokoll) und `3` (`retry`) bleibt es
liegen. Bei jedem Lauf gehen außerdem `mail.*`/`reply.*` im selben `.tmp/` weg,
die älter als 7 Tage sind. Das JSON nennt sie in `cleaned`. Gelöscht wird nur ein
Verzeichnis in `mktemp`-Form direkt unter `.tmp/`.

**`--send` und `--draft` aus dem Projekt-Root aufrufen, nicht aus `$M`.** Steht die
Shell in `$M`, lässt der Helper es liegen und nennt es in `cleanup_errors` - sonst
stünde die Shell nach dem Löschen ohne Arbeitsverzeichnis da und meldete Exit `1`,
obwohl die Mail raus ist. `$M` danach von Hand löschen.

**Exit ≠ 0 nach `--send`: erst `ok` und `queued_as` im JSON lesen, dann entscheiden.**
Steht dort eine Queue-ID, ist die Mail versendet - ein erneuter Versand verschickt
sie doppelt.

## Standardversand: Multipart (Text + HTML)

**Default für zusammengesetzte Mails.** Es wird eine `multipart/alternative`-Mail erzeugt (Text- **und** HTML-Part im selben Objekt) – gut für Copy/Paste in Thunderbird und beim Weiterleiten, mit Fallback für Plain-Text-Clients. HTML bewusst schlicht halten (Absätze `<p>`, Umbrüche `<br>`, keine CSS-Spielereien).

Ablauf: `build_mail.py` baut die MIME-DATA (korrekte Boundaries/Encoding, hängt Signaturen an) in eine Datei, danach geht diese per `swaks --data @<datei>` raus.

1. Text-Body als `.txt` ins Versand-Verzeichnis `$M` schreiben (**ohne** Signatur – die hängt der Helper an). Den HTML-Part baut der Helper daraus (siehe „HTML-Part"); ein eigenes `--html-file` nur für Formatierung, die der Text nicht trägt (Tabellen, Links).
2. MIME-DATA bauen und **prüfen**, dann in einem **zweiten Befehl** senden. **Erst in eine Datei bauen, dann senden** – nicht direkt in `swaks` pipen: schlägt der Bau fehl (Exit ≠ 0 oder Interpreter nicht gefunden), würde `swaks` sonst auf leerem STDIN laufen und seine eingebaute **Default-Test-Mail** verschicken. Die `&&`-Kette stoppt, sobald der Bau fehlschlägt, die Datei leer ist oder die Prüfung anschlägt:

```bash
M=$(mktemp -d .tmp/mail.XXXXXX)
B="$SKILL_DIR/build_mail.py"

# Body nach $M/body.txt schreiben, dann:

python3 $B \
    --subject "Betreff" \
    --to "empfaenger@example.com" \
    --from <absender> \
    --text-file $M/body.txt \
    --sha-file $M/mail.sha256 \
    > $M/mail.eml \
  && test -s $M/mail.eml \
  && python3 $B --verify $M/mail.eml \
      --expect-sha256 "$(cat $M/mail.sha256)" \
      --expect-marker "<wörtliches Stück aus dem freigegebenen Entwurf>"
```

Erst wenn dieser Befehl mit Exit `0` durchgelaufen ist, folgt der Versand als **eigener Befehl**:

```bash
python3 $B --send $M/mail.eml --to "empfaenger@example.com" --from <absender> --file-sent <konto>
```

`--send` lädt den Versandweg selbst, ruft `swaks` auf und prüft das Ergebnis (Exit-Code, `queued as`, abgelehnte Empfänger – siehe „Ergebnis prüfen"). Mit `--file-sent` legt es die Datei danach in „Gesendet" ab (siehe „Ablage"). Exit `0` heißt versendet (und abgelegt), Exit `1` heißt nicht versendet, Exit `3` versendet, aber nicht abgelegt; das JSON nennt Queue-ID bzw. Befund, das vollständige swaks-Protokoll steht bei Exit `1`/`3` in `$M/mail.eml.swaks.log` (bei Exit `0` ist `$M` gelöscht, siehe „Arbeitsverzeichnis").

**Warum zwei Befehle und nicht eine `&&`-Kette?** Eine Bash-Freigabe greift auf den **Anfang** des Befehls. In einer Kette, die mit `ENV=$(…)` oder `python3 $B --verify …` beginnt, steht der Versand irgendwo in der Mitte und ist von keiner Regel erreichbar – der Versand scheitert dann an der Freigabe, nachdem Recherche, Bau und Prüfung bereits gelaufen sind. `python3 $B --send …` steht am Anfang und ist freigebbar. Die Trennung kostet nichts: die Prüfkette davor bricht bei jedem Befund mit Exit ≠ 0 ab, und `--send` prüft die `.eml` nochmals auf Existenz und Größe.

Die Prüfung am Ende ist **kein Beiwerk** – ohne sie geht ein Reject als Erfolg durch (siehe „Ergebnis prüfen").

Hinweise:
- `--to`/`--from` bei **beiden** (Helper *und* swaks) angeben: der Helper setzt die Header, swaks den SMTP-Envelope.
- **Cc und Bcc:** `--cc` / `--bcc` gehören an **beide** Aufrufe — beim Bau für den Header, beim `--send` für den Envelope. `--cc` setzt den sichtbaren `Cc:`-Header, `--bcc` setzt **bewusst keinen** Header (sonst wären die stillen Empfänger sichtbar). Zugestellt wird beides nur über den Envelope, den `--send` aus `--to`, `--cc` und `--bcc` zusammensetzt (doppelte Adressen fallen dabei raus). Mehrere Adressen gehen kommasepariert oder als wiederholtes Flag (`--cc a@x --cc b@x`), beides wird zusammengeführt:

```bash
python3 $B --subject … --to a@x --cc cc@x --bcc bcc@x … > $M/mail.eml
python3 $B --send $M/mail.eml --to a@x --cc cc@x --bcc bcc@x --from <absender>
```

  **Fehlt `--bcc` beim `--send`, geht die stille Kopie nicht raus** — die Mail wird trotzdem zugestellt, ohne Fehlermeldung. Unbekannte Flags lehnt `--send` mit Exit `2` ab, statt sie still zu schlucken. Eine Bcc-Kopie an sich selbst als Ablage ist nur noch der Fallback ohne IMAP-Konto, sonst gibt es dafür `--file-sent` (siehe „Ablage").
- **Leerer Body / Bau-Fehler:** `build_mail.py` bricht mit Exit ≠ 0 ab, wenn Text *und* HTML leer sind. Deshalb **nie direkt in `swaks` pipen** — bei einem Bau-Fehler (Exit ≠ 0 oder Interpreter nicht gefunden) läuft `swaks` sonst auf leerem STDIN und sendet seine eingebaute Default-Test-Mail. Immer erst in eine Datei bauen und mit `&& test -s <datei> && swaks … --data @<datei>` absichern. `set -o pipefail` allein genügt **nicht**, da `swaks` in der Pipe trotzdem startet.
- **`--data` braucht zwingend das `@`:** `swaks --data <datei>` liest die Datei **nicht**, sondern verschickt den **Pfad als Body-Text**. Es gibt keine Fehlermeldung — swaks quittiert mit `250 Ok`, zugestellt wird eine Mail ohne Betreff und ohne die gebauten Header, mit dem Dateinamen als einzigem Inhalt. Beim Empfänger sieht das nach Spam oder kompromittiertem Konto aus, und zurückholen lässt es sich nicht. Immer `--data @<datei>` schreiben. Gegenprobe direkt nach dem Versand: die `size=`-Angabe der Queue-ID im Maillog des Relays gegen die Größe der `.eml` halten (`bytes` im JSON von `--send`) — ein paar hundert Bytes statt einiger KB heißt, das `@` hat gefehlt.
- **HTML-Part:** `--html-file` ist **optional**. Fehlt es, baut der Helper den HTML-Part aus dem Text (Leerzeilen werden `<p>`, einfache Umbrüche `<br>`, Zeilen mit `* ` eine Aufzählung `<ul>`, fortlaufend nummerierte Zeilen (`1.`, `2.` …) eine Liste `<ol>`, `*x*` kursiv `<em>`; ein einzelnes „3. Dezember …" bleibt Fließtext, eine eingerückte Zeile ohne Marker setzt den Listenpunkt davor fort). **Niemals dieselbe Datei an `--text-file` und `--html-file` geben** — der HTML-Part hätte dann kein einziges Tag und käme beim Empfänger als eine einzige Zeile an („in einer Wurst"), inklusive Tabellen und Kennwortlisten. Der Helper erkennt diesen Fall, warnt auf stderr und wandelt um; die Warnung ist trotzdem ein Grund, den Aufruf zu korrigieren.
- **Signatur:** wird automatisch aus `~/.claude/swaks-signature.*` (bzw. projektlokal `.claude/`) aufgelöst – die `--sig-*-file`-Zeilen sind **optional** und nur als expliziter Override nötig. Ganz weglassen: `--no-sig`.
- **Antwort auf eine Mail:** `--quote-text-file` / `--quote-html-file` hängen den Zitatblock **unter** Body und Signatur an (Top-Posting), `--in-reply-to` / `--references` setzen die Threading-Header. Der Quote wird **nicht getippt**, sondern mit `imap quote` erzeugt — siehe eigener Abschnitt unten.
- **Anhänge:** pro Datei ein `--attach <pfad>` an `build_mail.py` – dann wird `multipart/mixed` um das Text+HTML-Part gelegt (MIME-Type wird automatisch erraten):

```bash
python3 $B ... \
  --attach /pfad/zu/datei1.pdf \
  --attach /pfad/zu/datei2.png \
  > $M/mail.eml \
  && test -s $M/mail.eml
```

Der Versand folgt auch hier als **eigener Befehl**:

```bash
python3 $B --send $M/mail.eml --to "..." --from <absender>
```

Die einfacheren Fälle (Body ohne eigene HTML-Fassung, mehrere Empfänger, Dateiversand) stehen in `references/bausteine.md` – dieselbe Abfolge aus Bau und `--send`, nur mit weniger Optionen.

## Vor dem Versand prüfen — was `250 Ok` nicht abdeckt

**Bei Mail an Externe: Entwurf zuerst vorlegen, bauen erst nach dem Go.** Gezeigt
wird der Text im Chat (Kopfdaten, Body, Anhänge), nicht die fertige `.eml`. Der Bau
kostet sonst Zeit für eine Fassung, die noch geändert wird - und `--expect-marker`
verlangt ohnehin ein wörtliches Stück aus dem *freigegebenen* Entwurf, es gibt vor
dem Go also gar keinen brauchbaren Marker.

Ein erfolgreicher Rückgabewert von swaks sagt nur, dass der Server die Bytes
angenommen hat. Er sagt **nicht**, dass die richtigen Bytes drinstanden, und
**nicht**, dass sie beim Empfänger lesbar ankommen. Beides ist schon passiert,
beide Male ohne jede Auffälligkeit beim Versand. Die Prüfung gehört deshalb an
die fertige `.eml`, nicht an den Exit-Code:

```bash
python3 $B --verify $M/mail.eml \
  --expect-sha256 "$(cat $M/mail.sha256)" \
  --expect-marker "hier die Zugangsdaten"
```

Exit `0` und ein JSON-Bericht heißt: senden. Exit `1` heißt: **nicht senden**,
den Befund dem Nutzer nennen. Geprüft wird:

| Prüfung | fängt |
|---|---|
| `--expect-sha256` gegen die Datei | die `.eml` wurde zwischen Bauen und Senden überschrieben — typischerweise von einer parallel laufenden Session mit demselben Pfad |
| Text-Part vorhanden und nicht leer | Bau ohne Body |
| HTML-Part enthält Markup | der „Wurst"-Fall: rohem Text als HTML-Part, alles in einer Zeile |
| Text- und HTML-Part nicht identisch | dieselbe Datei an `--text-file` und `--html-file` |
| `--expect-marker` im **dekodierten** Text-Part | die `.eml` trägt nicht den freigegebenen Entwurf |

Weicht der Marker **nur in der Groß-/Kleinschreibung** ab, sagt die Meldung das
ausdrücklich („Marker nur mit abweichender Groß-/Kleinschreibung gefunden") —
dann ist der Marker falsch getippt und nicht die Mail falsch. Der Befund bleibt
trotzdem Exit `1`: erst den Marker korrigieren, dann erneut prüfen.

Zum Marker: ein wörtliches Stück aus dem Entwurf, das in keiner anderen Mail
vorkommt — ein halber Satz genügt. **Ein `grep` auf die rohe `.eml` genügt
dafür nicht**: der Body ist quoted-printable kodiert, Umlaute stehen dort als
`=C3=A4` und Zeilen sind an anderer Stelle umgebrochen als im Entwurf. `--verify`
dekodiert den Part und ebnet Leerraum ein, bevor es vergleicht.

Die `--sha-file`-Datei entsteht beim Bau; ohne sie steht die Prüfsumme auch auf
stderr (`build_mail.py: sha256(DATA) = …`).

## Ergebnis prüfen — Pflicht nach jedem Versand

`swaks` meldet Fehler über den **Exit-Code** (gemessen: 23 bei Ablehnung auf
`MAIL FROM`, 24 auf `RCPT TO`, 0 bei Annahme). Verlorengehen kann das nicht,
übersehen schon: in der langen Protokollausgabe steht der Reject als eine Zeile
unter dreißig. Deshalb wird das Ergebnis **nicht gelesen, sondern geprüft**.

Die `&&`-Kette beim Bau sichert nur die `.eml` ab, nicht den Versand. Die drei
Prüfungen übernimmt deshalb `--send` selbst — Exit `0` heißt versendet, Exit `1`
nennt den Befund im JSON und auf stderr:

```bash
python3 $B --send $M/mail.eml --to "empfänger@example.com" --from <absender>
```

| Prüfung | fängt |
|---|---|
| `rc -eq 0` | Verbindungs-, TLS-, Auth- und Totalablehnungen |
| `queued as` | „`@` bei `--data` vergessen" — swaks quittiert mit `250 Ok`, verschickt aber den Pfad als Body |
| kein `^<.\*` | **abgelehnte einzelne Empfänger** bei mehreren Adressen |

Die dritte Prüfung ist die unauffälligste: lehnt der Relay von mehreren
Empfängern nur **einen** ab, endet swaks trotzdem mit Exit `0` und Queue-ID.
Nur die `^<.\*`-Zeile zeigt dann, dass ein Empfänger die Mail nie bekommt.

**Fehlschlag heißt: die Mail ist nicht raus.** Das dem Nutzer so sagen, mit dem
Statuscode aus dem Log. Nie „versendet" melden, ohne die Queue-ID gesehen zu
haben — der Empfänger merkt den Ausfall sonst, der Absender nicht.

Ein Aufruf von `swaks` ohne `--send` ist dafür kein Ersatz - einen zweiten
Versandweg gibt es nicht.

### Was in der Erfolgsmeldung stehen muss

„Versendet" darf sich **nicht allein auf `250 Ok` stützen** — der Satz bezieht
sich sonst auf das, was übertragen wurde, nicht auf das, was gebaut wurde. In
die Meldung an den Nutzer gehören deshalb vier Angaben:

- die **Queue-ID** aus dem swaks-Log,
- **welche Datei** übertragen wurde (`$M/mail.eml`) mit ihrer **sha256** und Größe,
- die **Empfänger** des Envelope (inklusive Bcc — die stehen in keinem Header),
- **wo die Kopie liegt**: Konto, Ordner und UID aus dem Feld `filed` (siehe unten).

Mit Prüfsumme und Dateiname kann der Nutzer eine Verwechslung überhaupt erst
erkennen; ohne sie bleibt ihm nur der Betreff, und genau der stimmt im
Verwechslungsfall.

### Ablage: `--file-sent` und `--draft`

`swaks` spricht SMTP und sonst nichts — es gibt **keine Kopie im Sent-Ordner**.
Die holt `--file-sent <konto>` beim `--send` nach: nach erfolgreichem Versand
legt es **die Datei, die versendet wurde**, per `imap append` in „Gesendet" des
Kontos (Alias aus `imap accounts`) und liest sie per Message-ID zurück. Ein
zweiter Bau wäre eine andere Mail: Message-ID und `Date` entstehen bei jedem
Lauf neu.

Abgelegt wird nur, was im Namen des Nutzers rausgeht, das Konto kommt aus
`send.account` des mail-as-me-Profils. Eine Mail vom Default-Absender an den
Nutzer selbst ("schick mir das") bekommt kein `--file-sent`: sie liegt ohnehin in
seinem Posteingang, und nach einem Konto wird dafür nicht gefragt.

| Exit | Bedeutung |
|---|---|
| `0` | versendet **und** in „Gesendet" wiedergefunden (`filed.uids`) |
| `1` | nicht versendet — und deshalb auch nicht abgelegt |
| `3` | versendet, aber **nicht** abgelegt |

**Erst nach dem Versand ablegen, nie davor.** Eine Kopie in „Gesendet" zu einer
Mail, die der Relay abgewiesen hat, ist eine Falschaussage im Postfach — und zwar
die unauffälligste Sorte. Bei Exit `3` die Mail **nicht erneut senden**, sondern
dem Nutzer sagen, dass sie raus ist und nicht abgelegt wurde, und den Befehl aus
dem Feld `retry` ausführen. `$M/mail.eml` bleibt dafür liegen. Liegt dieselbe
Message-ID schon im Ordner, schreibt `append` nichts (`duplicate: true`), ein
wiederholter Lauf legt also keinen zweiten Eintrag an.

Eine Bcc-Kopie an sich selbst als Ablage-Ersatz ist nur noch der Fallback, wenn
das Profil kein `send.account` hat, etwa auf Rechnern ohne eingerichtete
IMAP-Konten: dann geht `--bcc <send.bcc>` an **beide** Aufrufe, ohne Rückfrage.
Neben `--file-sent` hat sie nichts verloren: sie belegt nur die Zustellung ins
eigene Postfach, ob sie mitgeht, steht beim Versand fest, und sie landet
zusätzlich zur Ablage in „Gesendet". Die Reihenfolge im Detail steht im
mail-as-me-Skill, `references/versand.md`, Abschnitt „Absender und Ablage aus dem Profil".

**Als Entwurf ablegen statt senden:** mit `--for-draft` bauen, dann

```bash
python3 $B --draft $M/mail.eml --account <konto>
```

Die Mail kommt mit `\Draft` und ungelesen in die Entwürfe und wird zurückgelesen;
der Nutzer ändert sie dort bei Bedarf und sendet selbst aus seinem Mailclient.
`--for-draft` schreibt `--bcc`-Adressen in den Header, weil der Mailclient sie
sonst nicht kennt; `--send` verweigert eine solche `.eml` deshalb.

## Bausteine und Referenzen

Die vollstaendige Optionsreferenz liegt daneben und wird bei Bedarf gelesen:

| Datei | Inhalt |
|---|---|
| `references/bausteine.md` | Grundbefehl, Body, mehrere Empfaenger, HTML-Body, Dateianhaenge - alle ueber `--send` |
| `references/antworten.md` | Antwort auf eine Mail (Zitat + Threading), warum der Versandweg nicht von Hand nachgebaut wird |
| `references/versandweg.md` | Versandweg und Authentifizierung, Kontakte, Signatur, Encoding |

## Ablauf

1. **Empfänger auflösen:** Bei einer **Antwort** `python3 ~/.claude/skills/imap/imap contacts <uid> -a <konto>` — sammelt die Adressen des ganzen Threads über die `References`-Kette und über alle Konten hinweg (die eigene Adresse gehört beim Envelope meist heraus). Bei einer **neuen Mail an einen Namen** `grep -i <name> .claude/swaks-contacts.tsv` (auch `~/.claude/`); die Datei ist optional. Kein Treffer, keine Datei oder ein unklarer Kreis: nachfragen, nicht raten.
2. **Versandart wählen:** Default ist **Multipart (Text + HTML)** via `build_mail.py`. Nur reinen Text senden, wenn der User das will oder es rein um einen Dateiversand ohne formatierten Body geht.
3. **Body erstellen:** Versand-Verzeichnis mit `mktemp -d` anlegen (kein fester Pfad, siehe „Arbeitsverzeichnis"), Text-Body dort ablegen (ohne Signatur), den HTML-Part baut der Helper daraus. Eigenes `--html-file` nur für Tabellen oder Links, nie die Textdatei doppelt angeben.
4. **Signatur:** wird automatisch aufgelöst (global `~/.claude/swaks-signature.*`, projektlokal `.claude/` mit Vorrang) – nichts zu übergeben. Unter der eigenen Adresse des Nutzers **immer** dranlassen (globale Signatur = dessen persönliche). `--no-sig` nur bei explizitem "ohne Signatur" oder einem **dritten** Absender (weder der Nutzer noch Claude); für eine abweichende Signatur explizit `--sig-text-file`/`--sig-html-file`.
5. Fehlende Angaben aus dem Kontext ableiten (Betreff, Body, Anhänge).
6. Befehl zusammenbauen und dem Nutzer kurz zeigen; auf Bestätigung warten – außer der Nutzer hat bereits „ja" gesagt oder den Versand klar angeordnet.
7. **Vor dem Versand prüfen:** `--verify` auf die fertige `.eml`, mit `--expect-sha256` aus der `--sha-file` und einem `--expect-marker` aus dem freigegebenen Entwurf (siehe „Vor dem Versand prüfen"). Exit ≠ 0 heißt: nicht senden.
8. **Senden:** `python3 $B --send $M/mail.eml --to … --from … --file-sent <konto>` als **eigener Befehl**, und **jedes `--cc`/`--bcc` aus Schritt 3 hier wiederholen** — der Envelope entsteht allein aus diesen Flags, ein vergessenes `--bcc` kostet die stille Kopie, ohne dass der Versand etwas meldet (nicht an die Prüfkette aus Schritt 7 hängen — sonst steht der Versand nicht am Befehlsanfang und ist von keiner Bash-Freigabe erreichbar). `--send` lädt den Versandweg selbst und prüft Exit-Code, `queued as` *und* die `^<.\*`-Zeile. Nur bei Exit `0` „versendet" melden, sonst den Fehlschlag mit Statuscode aus dem JSON nennen.
9. **Ablegen:** geschieht mit `--file-sent <konto>` im selben Aufruf wie Schritt 8 (siehe „Ablage"). Bei Exit `3` nicht erneut senden, sondern den `retry`-Befehl ausführen. Nur beim Versand im Namen des Nutzers (`send.account` aus dem mail-as-me-Profil; fehlt es, ersetzt `--bcc <send.bcc>` an Bau und Schritt 8 die Ablage); eine Mail vom Default-Absender an den Nutzer wird nicht abgelegt, ohne Rückfrage.
10. **Erfolgsmeldung:** Queue-ID, übertragene Datei mit sha256 und Größe, Envelope-Empfänger (inkl. Bcc) und die Fundstelle der Kopie nennen (siehe „Was in der Erfolgsmeldung stehen muss").
11. **Kontakt ergänzen:** Wenn eine neue E-Mail-Adresse verwendet wurde, die noch nicht in `.claude/swaks-contacts.tsv` steht, per `printf` anhängen. Existiert die Datei nicht, entsteht sie dabei — nur für Adressen, die ohne Thread wieder gebraucht werden; Thread-Adressen liefert `imap contacts` jederzeit neu.

## Hinweise

- **`--subject` gilt für `build_mail.py`, nicht für `swaks`.** Der Helper verlangt `--subject` **zwingend** (ohne bricht der Bau mit Exit 2 ab); `swaks` selbst kennt die Option **nicht** — bei einem Handaufruf ginge das nur über `--header "Subject: ..."`. Beim Weg über `build_mail.py` steht der Betreff ohnehin schon in der gebauten `.eml` und gehört nicht ein zweites Mal an `swaks`.
- MX-Routing ist nicht verfügbar (Net::DNS fehlt). Ohne geladenen Versandweg nimmt swaks deshalb **stillschweigend `localhost:25`** — kein Fehler, aber der falsche Weg. `--send` lädt den Weg selbst.
- **`--swaks-env` und `--show-config` maskieren das Passwort** (`auth_password: "<gesetzt>"`) — beides ist Anzeige, keine Passwortquelle; der Platzhalter als Passwort quittiert der Relay mit `535 5.7.8 Error: authentication failed`. Den Klartext gibt der Helper nicht heraus; versendet wird nur mit `--send`.
- Erfolg erkennbar an: `250 2.0.0 Ok: queued as <ID>` **bei Exit-Code 0 und ohne `<**`/`<~*`-Zeile**. Alle drei prüfen — bei mehreren Empfängern ist ein einzelner Reject sonst unsichtbar.
- Zum Ausprobieren einer Route ohne Zustellung: `--quit-after RCPT` — die Verbindung endet vor `DATA`, es geht nichts raus.
- Ein `250 Ok` sagt nur, dass der Server die Bytes genommen hat. Ob es die **richtigen** Bytes waren (Datei zwischenzeitlich überschrieben) und ob sie beim Empfänger **lesbar** ankommen (HTML-Part ohne Markup), sagt es nicht — dafür gibt es `--verify`.
- `swaks` legt **keine Kopie in „Gesendet"** ab. Das übernimmt `--send … --file-sent <konto>`; Exit `3` heißt versendet, aber nicht abgelegt.
