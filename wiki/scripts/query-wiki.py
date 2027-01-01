#!/usr/bin/env python3

# stdlib only, no pip dependencies
# version 1.78.10

"""
query-wiki.py — Suche über die Entities eines Wikis, Schritt 1 von `query`.

Standard: Dateiliste per ripgrep (`rg -l -i`), ohne rg per `grep -rliE`.
Steht in wiki-schema.json "search": "fts5", sortiert ein SQLite-FTS5-Index
die Treffer nach BM25 (Dateiname zählt fünffach) und zeigt je Treffer einen
Auszug; eine Seite, deren Dateiname einem Begriff entspricht (mail.example.org
→ mail-example-org.md), steht immer vorn. Der Index liegt unter ~/.cache/wiki-query/ und wird neu gebaut,
sobald eine Datei oder ein Verzeichnis neuer ist als er. Findet FTS5 nichts
oder fehlt es in der SQLite des Systems, sucht das Script per rg/grep.

Durchsucht werden die "entity_dirs" aus wiki-schema.json (Default: wiki).

Aufruf: python3 query-wiki.py <WIKI_ROOT> <begriff> [<begriff> ...] [--limit N]
Jeder Begriff ist eine Alternative (ODER), bei rg/grep ein Regex (ERE);
ein grep-BRE-Oder `a\\|b` wird in zwei Begriffe zerlegt.
Exit 0 = Treffer, 1 = keine Treffer, 2 = Aufruffehler.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path


def load_schema(root):
    f = root / "wiki-schema.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def entity_files(root, dirs):
    files = []
    for d in dirs:
        files += sorted((root / d).rglob("*.md"))
    return files


def grep_search(root, dirs, terms):
    paths = [str(root / d) for d in dirs if (root / d).is_dir()]
    rg = shutil.which("rg")
    if rg:
        cmd = [rg, "-l", "-i"] + [x for t in terms for x in ("-e", t)] + paths
        tool = "rg"
    else:
        cmd = ["grep", "-rliE"] + [x for t in terms for x in ("-e", t)] + ["--include=*.md"] + paths
        tool = "grep"
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode > 1:
        sys.exit("%s: %s" % (tool, res.stderr.strip()))
    hits = sorted(os.path.relpath(p, root) for p in res.stdout.split())
    return tool, hits


def db_path(root):
    key = hashlib.sha1(str(root.resolve()).encode()).hexdigest()[:12]
    d = Path.home() / ".cache" / "wiki-query"
    d.mkdir(parents=True, exist_ok=True, mode=0o700)
    return d / ("%s-%s.db" % (root.resolve().name, key))


def newest_mtime(root, dirs):
    m = 0.0
    for d in dirs:
        for dirpath, _, names in os.walk(root / d):
            m = max([m, os.stat(dirpath).st_mtime]
                    + [os.stat(os.path.join(dirpath, n)).st_mtime for n in names if n.endswith(".md")])
    return m


def open_index(root, dirs):
    db = db_path(root)
    fresh = db.exists() and db.stat().st_mtime >= newest_mtime(root, dirs)
    con = sqlite3.connect(db)
    if not fresh:
        con.execute("drop table if exists w")
        con.execute("create virtual table w using fts5(path, name, body, tokenize='unicode61 remove_diacritics 2')")
        for f in entity_files(root, dirs):
            rel = os.path.relpath(f, root)
            con.execute("insert into w values (?, ?, ?)",
                        (rel, re.sub(r"[-_/]", " ", rel[:-3]), f.read_text(encoding="utf-8", errors="replace")))
        con.commit()
    return con


def term_words(terms):
    for t in (x for t in terms for x in t.split("|")):
        words = [w for w in re.split(r"\W+", re.sub(r"\\[bBdswDSW]", " ", t)) if w]
        if words:
            yield words


def fts_search(root, dirs, terms, limit):
    words = list(term_words(terms))
    if not words:
        return None
    q = " OR ".join('"%s"' % " ".join(w) for w in words)
    slugs = {"-".join(w).lower() for w in words}
    con = open_index(root, dirs)
    exact = [p for (p,) in con.execute("select path from w") if Path(p).stem in slugs]
    total = con.execute("select count(*) from w where w match ?", (q,)).fetchone()[0]
    # Seite, deren Dateiname dem Begriff entspricht, zuerst
    rows = con.execute("select path, snippet(w, 2, '»', '«', '…', 12) from w where w match ? "
                       "order by path in (%s) desc, bm25(w, 0.0, 5.0, 1.0) limit ?" % ",".join("?" * len(exact)),
                       [q] + exact + [limit]).fetchall()
    return total, rows


def main():
    ap = argparse.ArgumentParser(description="Suche über die Entities eines Wikis")
    ap.add_argument("wiki_root")
    ap.add_argument("terms", nargs="+")
    ap.add_argument("--limit", type=int, default=10, help="FTS5: höchstens N Treffer (Default 10)")
    a = ap.parse_args()
    root = Path(a.wiki_root)
    if not root.is_dir():
        print("Wiki-Root nicht gefunden: %s" % root, file=sys.stderr)
        sys.exit(2)
    schema = load_schema(root)
    dirs = schema.get("entity_dirs", ["wiki"])
    a.terms = [x for t in a.terms for x in t.split("\\|") if x]

    if schema.get("search") == "fts5":
        try:
            res = fts_search(root, dirs, a.terms, a.limit)
        except sqlite3.OperationalError as e:
            print("FTS5 nicht verfügbar (%s), Suche per rg/grep" % e, file=sys.stderr)
            res = None
        if res and res[0]:
            total, rows = res
            print("fts5: %d Treffer, die ersten %d nach Relevanz" % (total, len(rows)))
            for i, (path, snip) in enumerate(rows, 1):
                print("%2d  %s\n    %s" % (i, path, " ".join(snip.split())))
            return
        if res is not None:
            print("fts5: keine Treffer, Suche per rg/grep", file=sys.stderr)

    tool, hits = grep_search(root, dirs, a.terms)
    print("%s: %d Treffer" % (tool, len(hits)))
    for h in hits:
        print(h)
    sys.exit(0 if hits else 1)


if __name__ == "__main__":
    main()
