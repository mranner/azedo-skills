#!/usr/bin/env python3

# stdlib only, no pip dependencies

"""
test-query-wiki.py — Testfälle für query-wiki.py: rg-Suche, grep ohne rg im
PATH, FTS5-Ranking, exakter Slug zuerst, Neuaufbau des Index nach Änderung und Löschung, Rückfall
von FTS5 auf rg bei Regex-Begriffen, weitere entity_dirs.

Baut ein Wegwerf-Wiki und ein Wegwerf-Home (für ~/.cache/wiki-query/).

Aufruf: python3 test-query-wiki.py
Exit 0 = alle Fälle erfüllt, 1 = Abweichung (wird ausgegeben).
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

QUERY = Path(__file__).resolve().parent / "query-wiki.py"
fails = []


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def run(wiki, *terms, path=None):
    env = dict(os.environ, HOME=str(wiki.parent / "home"))
    if path:
        env["PATH"] = path
    res = subprocess.run([sys.executable, str(QUERY), str(wiki)] + list(terms),
                         capture_output=True, text=True, env=env)
    return res.returncode, res.stdout.splitlines(), res.stderr


def check(name, cond, detail=""):
    if not cond:
        fails.append("%s: %s" % (name, detail))


def schema(wiki, **kw):
    write(wiki / "wiki-schema.json", json.dumps(dict({"types": {}}, **kw)))


def touch_later(path):
    t = time.time() + 5
    os.utime(path, (t, t))
    os.utime(path.parent, (t, t))


def main():
    tmp = Path(tempfile.mkdtemp())
    wiki = tmp / "w"
    write(wiki / "wiki/servers/alpha-host.md", "# alpha-host\n\nWebserver, nutzt nebenbei postfix.\n")
    write(wiki / "wiki/services/postfix-relay.md", "# Postfix-Relay\n\npostfix leitet weiter.\n")
    write(wiki / "wiki/procedures/lang.md", "# Lange Seite\n\n" + "Fülltext ohne Bezug. " * 300 + "postfix\n")
    write(wiki / "wiki/procedures/version.md", "# Version\n\nStand x5y, Überwachung aktiv.\n")
    write(wiki / "wiki/services/mail-example-org.md", "# mail.example.org\n\n" + "Lange Beschreibung. " * 400 + "\n")
    for i in range(3):
        write(wiki / ("wiki/procedures/kurz-%d.md" % i), "# Kurz\n\nmail.example.org, mail.example.org\n")
    write(wiki / "text/baustein.md", "# Baustein\n\nkerio im Textbaustein.\n")
    write(wiki / "index.md", "# Index\n\npostfix kerio\n")

    schema(wiki)
    code, out, _ = run(wiki, "postfix")
    tool = "rg" if shutil.which("rg") else "grep"
    check("rg-Liste", code == 0 and out[0] == "%s: 3 Treffer" % tool and out[1:] == sorted(out[1:]), out)
    check("Index nicht durchsucht", not any("index.md" in x for x in out), out)
    code, out, _ = run(wiki, "alpha\\|x[0-9]y")
    check("BRE-Oder zerlegt", code == 0 and out[0] == "%s: 2 Treffer" % tool, out)
    code, out, _ = run(wiki, "gibtsnicht")
    check("ohne Treffer Exit 1", code == 1, (code, out))
    code, out, _ = run(wiki, "kerio")
    check("ohne entity_dirs nur wiki/", code == 1, out)

    grep = shutil.which("grep")
    bindir = tmp / "bin"
    bindir.mkdir()
    os.symlink(grep, bindir / "grep")
    code, out, err = run(wiki, "postfix", "x[0-9]y", path=str(bindir))
    check("grep ohne rg", code == 0 and out[0] == "grep: 4 Treffer", (out, err))

    schema(wiki, search="fts5", entity_dirs=["wiki", "text"])
    code, out, err = run(wiki, "postfix")
    check("fts5-Kopf", code == 0 and out and out[0].startswith("fts5: 3 Treffer"), (out, err))
    ranked = [x.split()[1] for x in out if x[:2].strip().isdigit()]
    check("fts5-Rang 1 nach Dateiname", ranked[:1] == ["wiki/services/postfix-relay.md"], ranked)
    check("fts5 lange Seite hinten", ranked[-1:] == ["wiki/procedures/lang.md"], ranked)
    code, out, _ = run(wiki, "zabbix|relay")
    check("fts5 ERE-Oder", any("postfix-relay.md" in x for x in out), out)
    code, out, _ = run(wiki, "mail.example.org")
    ranked = [x.split()[1] for x in out if x[:2].strip().isdigit()]
    check("exakter Slug zuerst", ranked[:1] == ["wiki/services/mail-example-org.md"], ranked)
    code, out, _ = run(wiki, "kerio")
    check("entity_dirs durchsucht", any("text/baustein.md" in x for x in out), out)
    code, out, _ = run(wiki, "Uberwachung")
    check("fts5 ohne Umlaut", any("version.md" in x for x in out), out)

    write(wiki / "wiki/services/neu.md", "# Neu\n\nzabbix agent\n")
    touch_later(wiki / "wiki/services/neu.md")
    code, out, _ = run(wiki, "zabbix")
    check("Neuaufbau nach neuer Datei", code == 0 and out[0].startswith("fts5: 1 Treffer"), out)
    (wiki / "wiki/services/neu.md").unlink()
    touch_later(wiki / "wiki/services")
    code, out, err = run(wiki, "zabbix")
    check("Neuaufbau nach Löschung", code == 1 and "keine Treffer" in err, (out, err))

    code, out, err = run(wiki, "x[0-9]y")
    check("Rückfall auf rg/grep", code == 0 and out[0] == "%s: 1 Treffer" % tool and "keine Treffer" in err, (out, err))

    shutil.rmtree(tmp)
    if fails:
        print("\n".join(fails))
        sys.exit(1)
    print("alle Fälle erfüllt")


if __name__ == "__main__":
    main()
