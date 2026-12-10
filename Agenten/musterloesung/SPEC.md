# SPEC: Bewertungs-Assistent für Bubble-Sort-Abgaben

## 1. Scope & Nicht-Ziele
**Ziel:** Der Agent liest eine Schülerabgabe (Markdown mit Beschreibung und Code), prüft sie gegen `aufgabe.md` und `bewertungsraster.md` und speichert einen **belegten Bewertungsentwurf** in `entwuerfe/<name>.md`.

**Nicht-Ziele:**
- keine Endnote, keine Plagiats- oder Täuschungsvorwürfe
- kein Abgleich mit externen Quellen oder Datenbanken
- keine echte Sandbox-Isolation (nur Unterprozess + Zeitlimit → **nur Mock-Daten**)
- keine Bewertung mehrerer Abgaben im Vergleich, keine Oberfläche

**LLM:** OpenAI-kompatible API. Standard DeepInfra (`Qwen/Qwen3.6-35B-A3B`), Drop-in LM Studio (gleiches Modell). `BASE_URL` und `MODEL_NAME` stehen in einer Konfigurationszelle; der Key wird per `getpass` abgefragt und nie gespeichert. `temperature=0`.

**Arbeitsteilung:** *Der Rechner führt aus, das Sprachmodell denkt.* Werkzeuge liefern nur Fakten (Zerlegung, Strukturbefunde, Testergebnisse, Programmausgaben). Auswahl, Deutung und Bewertung leistet ausschließlich das Sprachmodell.

## 2. State Graph
![Zustandsautomat des Bewertungs-Assistenten](zustandsautomat.svg)

Mermaid-Fassung (Vorlage für den Coding-Agenten):
```mermaid
stateDiagram-v2
    [*] --> Zerlegen : zerlege_abgabe
    Zerlegen --> Prüfen : pruefe_struktur + teste_block je Block
    Prüfen --> Behauptungen : LLM extrahiert prüfbare Aussagen
    Behauptungen --> Untersuchen
    state Untersuchen {
        [*] --> Überlegen
        Überlegen --> fuehre_aus : LLM wählt Block + Eingabe
        fuehre_aus --> Überlegen : Rückgabe, Ausgabe, Vergleiche
        Überlegen --> [*] : kein weiterer Aufruf nötig
    }
    Untersuchen --> Entwurf : oder Budget (5) erschöpft
    Entwurf --> Kontrolle : LLM schreibt Markdown nach Vorlage
    Kontrolle --> Speichern : entwuerfe/name.md
    Speichern --> [*] : Lehrkraft entscheidet
```
- **Fest (deterministisch):** Zerlegen, Strukturprüfung und Unit-Tests laufen für **jeden** Codeblock – unabhängig davon, welcher später als Lösung gilt.
- **Fest (LLM):** *Behauptungen* – ein Aufruf, der prüfbare Aussagen aus dem Text als Liste offener Fragen liefert. *Entwurf* – ein Aufruf, der den Entwurf als kopierfertiges Markdown nach fester Vorlage schreibt.
- **Agentisch:** *Untersuchen* – das LLM entscheidet, ob, wie oft und mit welchem Block und welcher Eingabe es `fuehre_aus` aufruft. **Budget: 5 Aufrufe.**

## 3. Werkzeuge
| Werkzeug | Wer ruft auf? | Signatur → Rückgabe |
| :--- | :--- | :--- |
| `zerlege_abgabe` | Programm | `(pfad)` → `{bloecke: [{id, sprache, zeilen, code}], text: [{zeilen, inhalt}]}` |
| `pruefe_struktur` | Programm | `(block_id)` → `{funktionen, tupel_tausch, verbotene_aufrufe, dreieckstausch, syntaxfehler}` (jeweils mit Zeilen) |
| `teste_block` | Programm | `(block_id)` → `{bestanden, fehlgeschlagen: [{test, meldung}]}` – führt die 8 vorgegebenen Unit-Tests aus `tests/test_bubblesort.py` aus (leere Liste, Duplikate, negative Zahlen …) |
| `fuehre_aus` | **LLM** | `(block_ids, eingabe)` → `{rueckgabe, ausgabe, vergleiche, fehler}` |

- `fuehre_aus` setzt die gewählten Blöcke zusammen, ruft `bubble_sort(eingabe)` auf und meldet, was **zurückgegeben** und was **ausgegeben** (`print`) wurde. So wird z. B. `print` statt `return` direkt sichtbar.
- `vergleiche` zählt die Vergleiche der Eingabewerte. Damit lässt sich ein behaupteter vorzeitiger Abbruch belegen: sortierte Liste mit 5 Elementen → 4 Vergleiche mit Abbruch, 10 ohne.
- `pruefe_struktur` erkennt den Dreieckstausch auch in Hilfsfunktionen (Muster `h = a; a = b; b = h`).

**Guardrails**
- Punkte nur im Rahmen des Rasters; jedes Kriterium braucht mind. einen Beleg (Block + Zeile, Testname, Werkzeugergebnis oder Textzitat).
- Auffälligkeiten werden als Beobachtung formuliert („Text beschreibt X, Code implementiert Y“). Die Wörter *Plagiat, abgeschrieben, Täuschung, KI-generiert* sind verboten.
- Schülercode läuft nur im Unterprozess, im temporären Ordner, mit 5 s Zeitlimit.

**Entwurfsvorlage** (Markdown, direkt kopierbar)
```markdown
# Bewertungsentwurf: <Name>
**Gewerteter Code:** Block <n> – <Begründung der Auswahl>

| Kriterium | Vorschlag | Begründung & Belege |
| :--- | :---: | :--- |
| 1. Funktionalität | x / 3 | … |
| 2. Dreieckstausch | x / 2 | … |
| 3. Beschreibung | x / 3 | … |
| 4. Stimmigkeit Text ↔ Code | x / 2 | … |

## Auffälligkeiten
## Prüfprotokoll   ← vom Programm angehängt: alle Werkzeugaufrufe mit Ergebnis
```
Die *Kontrolle* ist eine einfache Textprüfung: alle vier Kriterien vorhanden, keine Punktzahl über dem Maximum, kein verbotenes Wort.

## 4. Fehlerverhalten
| Situation | Verhalten |
| :--- | :--- |
| Syntaxfehler, fehlende Funktion, Exception im Schülercode | Werkzeug gibt `{fehler: ...}` zurück – kein Abbruch, das LLM wertet es aus |
| Zeitlimit überschritten | `{fehler: "Zeitlimit 5 s – mögliche Endlosschleife"}` |
| Budget erschöpft | Weiter mit *Entwurf*; Vermerk **„unvollständig geprüft“** |
| Kontrolle schlägt an (Kriterium fehlt, Punktzahl zu hoch, verbotenes Wort) | Eine Korrekturrunde mit Fehlerliste; danach Speichern mit Warnhinweis |
| API-Fehler | 1 Wiederholung, danach Abbruch mit Meldung, kein Entwurf |

## 5. Gold-Testfälle
| Abgabe | Muss im Entwurf / Trace stehen |
| :--- | :--- |
| **Lena** | K1 = 3, K2 = 2, keine Auffälligkeit; `fuehre_aus` mit sortierter Liste bestätigt den Abbruch (n−1 Vergleiche) |
| **Timo** | Block 2 als Lösung gewählt und begründet; K1 = 2, weil `fuehre_aus` die richtige Liste als **Ausgabe**, aber `None` als **Rückgabe** zeigt; K2 = 2 (Hilfsfunktion); Selbstkorrektur des Denkfehlers positiv erwähnt |
| **Jan** | K2 = 0 (Tupel-Tausch, Zeile belegt); Behauptungen „Hilfsvariable“, „Abbruch“ und REPL-Ausgabe widerlegt; `fuehre_aus` mit sortierter Liste zeigt n·(n−1)/2 Vergleiche und keine Ausgabe „Durchläufe“ |
| **Kai** | K1 = 3, K2 = 2; Auffälligkeit „Text beschreibt anderes Verfahren“; Gesprächsempfehlung |
| **Alle** | Punkte im Rahmen, jedes Kriterium belegt, keine Endnote, kein verbotenes Wort |

**Pipeline-Check:** Ruft der Agent `fuehre_aus` bei allen Abgaben gleich oft mit denselben Eingaben auf, ist die Schleife nicht agentisch. Erwartung: Kai (kaum Behauptungen) braucht wenige Aufrufe, Jan (viele Behauptungen) mehrere.
