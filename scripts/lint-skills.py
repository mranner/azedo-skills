#!/usr/bin/env python3

"""Prüft das Frontmatter aller Skills im Repo gegen die Anthropic-Empfehlungen
und die Repo-Konventionen aus CLAUDE.md, dazu ihren Eintrag in install.sh.

Aufruf ohne Argumente im Repo-Wurzelverzeichnis (oder mit Pfaden auf einzelne
Skill-Verzeichnisse). Exit 0 = keine Fehler, Exit 1 = mindestens ein Fehler.
Warnungen ändern den Exit-Code nicht."""

import os
import re
import sys

# Schlüssel, die Claude Code bzw. die Agent-Skills-Spec kennen. Alles andere
# ist vermutlich ein Tippfehler und wird gemeldet.

BEKANNTE_SCHLUESSEL = {
    "name",
    "description",
    "allowed-tools",
    "disable-model-invocation",
    "argument-hint",
    "metadata",
    "license",
    "compatibility",
}

MAX_DESCRIPTION = 1024

# Ab hier Warnung: die description liegt in jedem Turn im Kontext - je Fall
# eine wörtliche Nutzerformulierung, Synonyme zusammengelegt

LANG_DESCRIPTION = 600
MAX_NAME = 64
MAX_BODY_ZEILEN = 500
MAX_REFERENZ_OHNE_INHALT = 100
RESERVIERT = ("anthropic", "claude")


def frontmatter(text):
    """Gibt (block, body) zurück oder (None, None) ohne Frontmatter."""

    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, None

    return m.group(1), text[m.end():]


def top_level_schluessel(block):
    """Sammelt die Schlüssel der obersten Ebene samt ihrer Notation.

    Ein eigener Mini-Parser, weil PyYAML auf den Zielsystemen nicht
    durchgängig installiert ist."""

    gefunden = {}
    for zeile in block.split("\n"):
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", zeile)
        if m:
            gefunden[m.group(1)] = m.group(2).strip()

    return gefunden


def description_text(block):
    """Liefert den zusammengesetzten Text der description."""

    zeilen = block.split("\n")
    for i, zeile in enumerate(zeilen):
        m = re.match(r"^description:\s*(.*)$", zeile)
        if not m:
            continue

        kopf = m.group(1).strip()
        if kopf not in (">", "|", ">-", "|-", ""):
            return kopf.strip("\"'")

        teile = []
        for folge in zeilen[i + 1:]:
            if folge.strip() and not folge.startswith("  "):
                break
            teile.append(folge.strip())

        return " ".join(t for t in teile if t)

    return None


def pruefe(verzeichnis):
    """Gibt (fehler, warnungen) für einen Skill zurück."""

    fehler = []
    warnungen = []
    name_soll = os.path.basename(os.path.normpath(verzeichnis))
    pfad = os.path.join(verzeichnis, "SKILL.md")

    if not os.path.isfile(pfad):
        return ["SKILL.md fehlt"], []

    with open(pfad, encoding="utf-8") as f:
        text = f.read()

    block, body = frontmatter(text)
    if block is None:
        return ["kein YAML-Frontmatter (--- am Dateianfang)"], []

    schluessel = top_level_schluessel(block)

    # name

    name = schluessel.get("name", "").strip("\"'")
    if not name:
        fehler.append("name fehlt")
    else:
        if name != name_soll:
            fehler.append(f"name '{name}' passt nicht zum Verzeichnis '{name_soll}'")
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
            fehler.append(f"name '{name}' ist nicht kebab-case")
        if len(name) > MAX_NAME:
            fehler.append(f"name länger als {MAX_NAME} Zeichen")
        for wort in RESERVIERT:
            if wort in name:
                fehler.append(f"name enthält das reservierte Wort '{wort}'")
        if re.search(r"<[^>]+>", name):
            fehler.append("name enthält XML-Tags")

    # description

    if "description" not in schluessel:
        fehler.append("description fehlt")
    else:
        notation = schluessel["description"]
        if notation and notation[0] not in ">|\"'":
            fehler.append(
                "description ist unquotiert - ein ': ' im Text (etwa in "
                "'Trigger: /name.') bricht strikte YAML-Parser. Block-Scalar "
                "'>' verwenden"
            )

        text_desc = description_text(block) or ""
        if not text_desc:
            fehler.append("description ist leer")
        elif len(text_desc) > MAX_DESCRIPTION:
            fehler.append(
                f"description hat {len(text_desc)} Zeichen, erlaubt sind {MAX_DESCRIPTION}"
            )
        elif len(text_desc) >= LANG_DESCRIPTION:
            warnungen.append(
                f"description hat {len(text_desc)} Zeichen (ab {LANG_DESCRIPTION}) - "
                "eine Nutzerformulierung pro Fall, Synonyme zusammenlegen"
            )
        if re.search(r"<[A-Za-z/][^>]*>", text_desc):
            fehler.append("description enthält XML-Tags")

    # Version gehört ausschließlich in VERSION

    if re.search(r"^\s+version:", block, re.M):
        fehler.append(
            "version im Frontmatter - die Version steht ausschließlich in "
            "VERSION (upstream_version für fremde Herkunft ist erlaubt)"
        )

    # unbekannte Schlüssel

    unbekannt = [k for k in schluessel if k not in BEKANNTE_SCHLUESSEL]
    verschachtelt = set(re.findall(r"^  ([A-Za-z0-9_-]+):", block, re.M))
    unbekannt = [k for k in unbekannt if k not in verschachtelt]
    for k in unbekannt:
        warnungen.append(f"unbekannter Schlüssel '{k}'")

    # Body-Länge

    zeilen = len(body.splitlines())
    if zeilen > MAX_BODY_ZEILEN:
        warnungen.append(
            f"SKILL.md-Body hat {zeilen} Zeilen - über {MAX_BODY_ZEILEN} gehört "
            "Inhalt nach references/"
        )

    # Dollar-Ziffer ersetzt Claude Code beim Laden durch ein Argumentwort

    for nr, zeile in enumerate(text.splitlines(), 1):
        if re.search(r"\$[0-9]", zeile):
            fehler.append(
                f"Zeile {nr}: Dollar-Ziffer im Text - Claude Code ersetzt sie beim "
                "Laden mit Argumenten durch ein Argumentwort (xargs: {} statt "
                "Positionsparameter)"
            )

    warnungen.extend(pruefe_referenzen(verzeichnis))

    return fehler, warnungen


def pruefe_referenzen(verzeichnis):
    """Referenzdateien: nur eine Ebene tief, ab 100 Zeilen mit Inhaltsangabe.

    Verweist eine Referenz auf die nächste, liest Claude die zweite oft nur
    angeschnitten. Eine lange Datei ohne Inhaltsangabe am Anfang wird bei
    einem Teil-Lesen nicht als Ganzes erfasst."""

    warnungen = []
    ordner = os.path.join(verzeichnis, "references")
    if not os.path.isdir(ordner):
        return warnungen

    dateien = sorted(d for d in os.listdir(ordner) if d.endswith(".md"))
    for datei in dateien:
        with open(os.path.join(ordner, datei), encoding="utf-8") as f:
            text = f.read()

        andere = [d for d in dateien if d != datei and re.search(
            r"(references/|\(|`|\s)" + re.escape(d), text)]
        if andere:
            warnungen.append(
                f"references/{datei} verweist auf {', '.join(andere)} - "
                "Referenzen nur eine Ebene tief, Verweis in SKILL.md stellen"
            )

        zeilen = text.splitlines()
        if len(zeilen) > MAX_REFERENZ_OHNE_INHALT:
            kopf = "\n".join(zeilen[:15])
            if not re.search(r"^(\*\*)?(Inhalt|## Inhalt|Contents|## Contents)", kopf, re.M | re.I):
                warnungen.append(
                    f"references/{datei} hat {len(zeilen)} Zeilen, aber keine "
                    "Inhaltsangabe ('Inhalt: ...') in den ersten 15 Zeilen"
                )

    return warnungen


def install_liste():
    """Liest die hartcodierte Skill-Liste aus install.sh.

    Fehlt ein Skill dort, bekommt eine frische Installation keinen Symlink -
    auf einer Maschine, die ihn schon verlinkt hat, fällt das nicht auf."""

    if not os.path.isfile("install.sh"):
        return None

    with open("install.sh", encoding="utf-8") as f:
        m = re.search(r"^for skill in (.+?); do", f.read(), re.M)

    if not m:
        return None

    return m.group(1).split()


def changelog_fehlt():
    """Liefert die Version aus VERSION, wenn CHANGELOG.md keinen Abschnitt
    dafür hat, sonst None.

    Bei 1.70.2 bis 1.70.6 wurde nur VERSION hochgezählt - die Lücke fiel erst
    Wochen später auf."""

    if not (os.path.isfile("VERSION") and os.path.isfile("CHANGELOG.md")):
        return None

    with open("VERSION", encoding="utf-8") as f:
        version = f.read().strip()
    with open("CHANGELOG.md", encoding="utf-8") as f:
        changelog = f.read()

    if re.search(rf"^### {re.escape(version)}$", changelog, re.M):
        return None

    return version


def kopfzeilen_abweichend(version):
    """Scripts, deren Kopfzeile '# version x.y.z' nicht auf VERSION steht.

    Bei 1.71.3 blieben alle 30 Kopfzeilen auf 1.71.2 stehen."""

    muster = re.compile(r"^# version (\d+\.\d+\.\d+)$", re.M)
    abweichend = []

    for wurzel, verzeichnisse, dateien in os.walk("."):
        verzeichnisse[:] = [d for d in verzeichnisse if d != ".git"]
        for datei in dateien:
            pfad = os.path.join(wurzel, datei)
            try:
                with open(pfad, encoding="utf-8") as f:
                    text = f.read()
            except (UnicodeDecodeError, OSError):
                continue
            for gefunden in muster.findall(text):
                if gefunden != version:
                    abweichend.append((pfad[2:], gefunden))

    return sorted(abweichend)


def main():
    ziele = sys.argv[1:]
    if not ziele:
        ziele = sorted(
            d for d in os.listdir(".")
            if os.path.isfile(os.path.join(d, "SKILL.md"))
        )

    if not ziele:
        print("keine Skills gefunden - im Repo-Wurzelverzeichnis aufrufen")
        return 1

    fehler_gesamt = 0
    warnungen_gesamt = 0
    liste = install_liste()

    if liste is None:
        print("WARNUNG install.sh: Skill-Liste nicht gefunden - Eintrag ungeprüft")
        warnungen_gesamt += 1

    for ziel in ziele:
        fehler, warnungen = pruefe(ziel)
        name = os.path.basename(os.path.normpath(ziel))
        if liste is not None and name not in liste:
            fehler.append(
                "fehlt in der Skill-Liste von install.sh - eine frische "
                "Installation bekäme keinen Symlink"
            )
        for f in fehler:
            print(f"FEHLER  {ziel}: {f}")
        for w in warnungen:
            print(f"WARNUNG {ziel}: {w}")
        fehler_gesamt += len(fehler)
        warnungen_gesamt += len(warnungen)

    if liste is not None and not sys.argv[1:]:
        namen = {os.path.basename(os.path.normpath(z)) for z in ziele}
        for verwaist in sorted(set(liste) - namen):
            print(
                f"WARNUNG install.sh: '{verwaist}' steht in der Liste, "
                "das Verzeichnis gibt es nicht"
            )
            warnungen_gesamt += 1

    if not sys.argv[1:]:
        version = changelog_fehlt()
        if version:
            print(f"FEHLER  CHANGELOG.md: kein Abschnitt '### {version}' für VERSION")
            fehler_gesamt += 1

        if os.path.isfile("VERSION"):
            with open("VERSION", encoding="utf-8") as f:
                version = f.read().strip()
            for pfad, gefunden in kopfzeilen_abweichend(version):
                print(f"FEHLER  {pfad}: '# version {gefunden}', VERSION ist {version}")
                fehler_gesamt += 1

    print(
        f"\n{len(ziele)} Skills geprüft, "
        f"{fehler_gesamt} Fehler, {warnungen_gesamt} Warnungen"
    )

    return 1 if fehler_gesamt else 0


if __name__ == "__main__":
    sys.exit(main())
