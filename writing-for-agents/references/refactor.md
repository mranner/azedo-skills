# Refactor: Agenten-Doku umbauen

Ablauf für `/writing-for-agents refactor <pfad>`: eine aufgeblähte `CLAUDE.md`, eine
Wiki-`CLAUDE.md` oder einen Satz Projektdoku, den ein Agent liest, nach den Regeln
aus [SKILL.md](../SKILL.md) umbauen. Einzelne Wiki-Artikel verdichtet der Skill
`wiki` (`refactor`), Doku für Menschen ist nicht Gegenstand.

Erst Vorschlag, Schreiben nach OK. Vor Schritt 1 die betroffenen Dateien
vollständig lesen, samt ihrer `@`-Includes.

## 1. Widersprüche

Jede Regel, die einer anderen widerspricht, mit beiden Fundstellen wörtlich
auflisten:

```markdown
**A** (CLAUDE.md:12): "…"
**B** (wiki/x/CLAUDE.md:40): "…"
Frage: Welche gilt, oder gelten beide unter einer Bedingung?
```

Fertig, wenn jeder Widerspruch vom User entschieden ist. Ohne Entscheidung geht es
nicht weiter.

## 2. Kern

In der Hauptdatei bleibt nur, was **jede** Aufgabe im Projekt braucht: worum es
geht (ein Satz), wie man hinkommt (Zugang, Arbeitsverzeichnis), Befehle mit
Abweichung vom Üblichen, Regeln mit Vorrang vor dem Default. Kosten je Ablageort:
Tabelle „Wo was liegt“.

Fertig, wenn jede verbliebene Zeile die Prüffrage besteht: Braucht das jede
Aufgabe? Ein `@`-Include zählt dabei als Teil der Hauptdatei.

## 3. Gruppieren und auslagern

Den Rest nach Fall oder Ablauf gruppieren und an den Ort legen, der zu ihm passt:

| Inhalt | Ziel |
|---|---|
| Server, Dienste, Zugänge, Abläufe an der Infrastruktur | Wiki-Procedure bzw. -Entity, per Verweis ohne `@` |
| Details eines Skills, die nur manche Fälle brauchen | `references/` des Skills |
| persönliche Vorlieben, Arbeitsweise | Memory |
| projekteigene Regeln für ein Thema (Diagramme, Texte) | eigene Datei neben der `CLAUDE.md`, oder ein Skill, wenn mehrere Projekte sie teilen |

Jede ausgelagerte Datei steht für sich, der Verweis darauf ist ein Context Pointer
nach den Regeln oben: was drinsteht und welcher Fall ihn auslöst. Verweise nur eine
Ebene tief.

Fertig, wenn jede ausgelagerte Regel genau ein Ziel hat und die Hauptdatei auf
jedes Ziel zeigt.

## 4. Streichen

Nach „Ausdünnen“: No-ops, Doppelungen, Veraltetes, Anweisungen ohne prüfbare
Handlung. Die Streichliste geht mit Grund an den User:

| Zeile | Grund |
|---|---|
| "Schreib sauberen Code" | No-op, ändert kein Verhalten |
| "Nutze sudo für Root-Befehle" | steht schon in der globalen CLAUDE.md |

Fertig, wenn jede gestrichene Zeile einen Grund hat und der User die Liste kennt.

## 5. Prüfen

1. Vollständig: Jede Regel der alten Fassung steht an genau einer neuen Stelle
   oder auf der Streichliste. Dafür die Regeln der alten Fassung nummeriert
   auflisten und je Nummer das Ziel nennen.
2. Verweise: Jeder Pfad in den neuen Dateien existiert (`ls` je Pfad).
3. Keine Widersprüche zwischen den neuen Dateien.
4. Wiki betroffen: `lint` des Wikis ohne Fehler. Skill betroffen: `lint-skills.py`.

Fertig, wenn alle vier Punkte erfüllt sind; dann committen nach den Regeln des
jeweiligen Repos.
