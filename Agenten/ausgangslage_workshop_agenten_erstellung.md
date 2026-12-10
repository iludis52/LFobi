# Ausgangslage: Workshop zur modernen Agenten-Erstellung (Stand: Dezember 2026)

## 1. Zielgruppe & didaktischer Rahmen
Der Workshop richtet sich an **Informatik-Lehrkräfte an Berufsschulen und Gymnasien**. Die Teilnehmenden bringen fundiertes technisches Verständnis (Code, Automaten, Schnittstellen) mit, benötigen aber ein greifbares Szenario aus ihrer eigenen Unterrichtspraxis – unter Berücksichtigung von **DSGVO** und **pädagogischen Grenzen** (KI bereitet vor, benotet aber nicht eigenmächtig und erhebt keine Vorwürfe).

---

## 2. Architektur-Leitbild (State of the Art Ende 2026)
Statt veralteter Prompt-Tricks (`Thought → Action → Observation` im System-Prompt) vermittelt der Workshop den aktuellen Produktionsstandard für einfache, robuste Agenten:

* **Hybride Architektur:** Ein deterministischer äußerer **State Graph** (visualisiert als **Mermaid-Diagramm**) setzt feste Leitplanken; im Inneren läuft eine kurze, budgetierte **ReAct-Schleife** (max. 6 Schritte) mit nativem Tool-Calling.
* **Context Engineering & Harness:** Zuverlässigkeit entsteht durch klare Tool-Verträge, saubere Fehler-Rückgaben, harte Schritt-Limits und eine strikte Trennung von deterministischen Werkzeugen (Unit-Tests, Syntaxbaum-Analyse) und nicht-deterministischem Sprachverständnis.
* **Leitsatz:** *Was deterministisch prüfbar ist, gehört in ein Tool. Das Sprachmodell entscheidet nur dort, wo kein `if/else` hilft.*
* **Human-in-the-Loop (Guardrail):** Kritische oder rechtlich sensible Entscheidungen werden nie vollautomatisiert. Der Agent liefert ausschließlich belegbasierte Entwürfe zur Prüfung durch die Lehrkraft.

---

## 3. Technische Rahmenbedingungen & SDD-Workflow
Die gesamte Konzeption und Implementierung erfolgt **lokal auf dem Rechner** (ohne GitHub-Abhängigkeit).

### 3.1 Agenten-LLM: DeepInfra als Standard, LM Studio als Drop-in-Ersatz
* **Standard im Workshop: DeepInfra** über die OpenAI-kompatible API. Läuft zuverlässig auf jedem Teilnehmerrechner, ohne lokale Installation.
* **Drop-in-Ersatz: LM Studio** über die OpenAI-kompatible lokale API (offline, DSGVO-konform). Der Wechsel betrifft nur zwei Zeilen in einer Konfigurationszelle – der Code bleibt identisch:
  ```python
  BASE_URL = "https://api.deepinfra.com/v1/openai"   # LM Studio: "http://localhost:1234/v1"
  MODEL_NAME = "Qwen/Qwen3.6-35B-A3B"                # LM Studio: Bezeichner des geladenen Modells
  ```
* **Voraussetzung für den Austausch:** ein Modell mit **nativem Tool-Calling**, das sowohl auf DeepInfra als auch in LM Studio verfügbar ist (gesetzt: Qwen3.6-35B-A3B).
* **Schlüssel-Handling im Workshop:** Die Workshopleitung verteilt einen eigens angelegten DeepInfra-Workshop-Key (mit Ausgabenlimit), der nach dem Workshop gelöscht wird. Das Notebook fragt den Key per Eingabefeld (`getpass`) ab und speichert ihn nirgends – keine `.env`-Datei, keine Terminal-Schritte.
* **Datenschutz-Regel:** DeepInfra nur mit Mock-Daten. Echte Schülerabgaben dürfen ausschließlich mit einem lokalen Modell (LM Studio) verarbeitet werden.

### 3.2 Entwicklungsumgebung & Spec
* **Entwicklungsumgebung:** Entwurf und Implementierung erfolgen mithilfe starker lokaler Coding-Agenten wie **Antigravity**, **Codex** oder **Claude Code**.
* **Schlankes Spec-Driven Development (SDD):** Als Ergebnis der Konzeptionsphase reicht eine **knappe 1-Seiten-Spec (`SPEC.md`)**. Sie enthält:
  1. Scope & explizite Nicht-Ziele
  2. Mermaid State-Graph (didaktische Visualisierung + direkte Vorlage für den Coding-Agenten)
  3. Tool-Signaturen & Guardrails (inkl. Schritt-Limit und Sandbox-Regeln)
  4. Fehlerverhalten
  5. Gold-Testfälle: erwartete Traces pro Mock-Abgabe (siehe Abschnitt 5)

---

## 4. Das Szenario: Bewertungs-Assistent für Bubble-Sort-Abgaben

### 4.1 Die Schüleraufgabe
Die Schülerinnen und Schüler implementieren **Bubble Sort in Python** und beschreiben ihr Vorgehen in eigenen Worten. Abgegeben wird **ein einziges Markdown-Dokument**, in dem Beschreibung und Code gemischt sind.

Verbindliche Regeln der Aufgabe:
* Funktion `bubble_sort(liste)`, die die sortierte Liste **per `return` zurückgibt** (Pflicht).
* Der Tausch zweier Elemente erfolgt als **Dreieckstausch mit Hilfsvariable**. Der Python-Tupel-Tausch (`a, b = b, a`) ist unzulässig, ebenso `sorted()` und `list.sort()`.
* Eine **Hilfsfunktion** für den Tausch (z. B. `tausche(liste, i, j)`) ist erlaubt, sofern sie selbst einen Dreieckstausch verwendet.
* Die Beschreibung erklärt das Verfahren, den Dreieckstausch und eigene Testfälle.

### 4.2 Drei Prüfebenen
| Ebene | Prüfung | Beispiel |
| :--- | :--- | :--- |
| **Verhalten** | Unit-Tests (deterministisch) | leere Liste, ein Element, sortiert, umgekehrt, Duplikate, negative Zahlen |
| **Struktur** | Syntaxbaum-Analyse (deterministisch) | Tupel-Tausch, `sorted()`/`.sort()`, Dreieckstausch vorhanden (auch in Hilfsfunktion) |
| **Verständnis** | Sprachmodell (nicht deterministisch) | Erklärt der Text das Verfahren? Stimmen Behauptungen im Text mit dem Code überein? |

Kein Unit-Test erkennt einen Tupel-Tausch – er sortiert genauso korrekt. Schon daran wird sichtbar, warum Tests allein nicht ausreichen.

### 4.3 Der agentische Kern: Behauptungen prüfen
Einlesen und Zerlegen des Markdown-Dokuments sind eine feste Pipeline. **Agentisch** ist die Untersuchungsphase: Der Agent führt eine Liste **offener Fragen**, wählt dafür Werkzeuge und erzeugt aus jeder Beobachtung ggf. neue Fragen – bis keine Frage mehr offen ist oder das Schrittbudget erschöpft ist.

```mermaid
stateDiagram-v2
    [*] --> Einlesen
    Einlesen --> Zerlegen : deterministisch
    Zerlegen --> Untersuchen
    state Untersuchen {
        [*] --> OffeneFragen
        OffeneFragen --> Werkzeug : Modell wählt
        Werkzeug --> Beobachtung
        Beobachtung --> OffeneFragen : neue / erledigte Frage
        OffeneFragen --> [*] : keine Fragen offen ODER Budget erschöpft
    }
    Untersuchen --> Entwurf
    Entwurf --> Lehrkraft : Mensch entscheidet
```

Was das Sprachmodell leistet (und kein `if/else` leisten kann):
1. **Lösung bestimmen:** Welcher von mehreren Codeblöcken ist die eigentliche Abgabe (Entwurf vs. „korrigierte Version“)?
2. **Behauptungen extrahieren:** z. B. „bricht vorzeitig ab, wenn nichts mehr getauscht wird“ oder eine eingefügte REPL-Ausgabe.
3. **Prüfaufrufe formulieren:** z. B. eine bereits sortierte Liste übergeben und die Durchläufe zählen.
4. **Fehler einordnen:** Flüchtigkeitsfehler (`print` statt `return` bei korrekter Logik) vs. echter Denkfehler (fehlerhafter Dreieckstausch).
5. **Text und Code abgleichen:** Beschreibt der Text das, was der Code tatsächlich tut?

**Prüfkriterium für die Teilnehmenden:** Sehen die Traces für alle Abgaben gleich aus, wurde eine Pipeline gebaut – kein Agent.

### 4.4 Guardrails
* Der Agent vergibt **keine Endnote**, sondern einen begründeten Punktvorschlag pro Kriterium.
* Jede Einschätzung wird mit Codeblock, Zeilennummer, Testausgabe oder Textzitat belegt.
* Der Agent erhebt **keine Täuschungs- oder Plagiatsvorwürfe**. Er meldet Auffälligkeiten mit Belegen und empfiehlt ggf. ein Gespräch.
* Schülercode wird nur in einer Sandbox mit Zeitlimit ausgeführt.
* Ergebnis: ein strukturierter Bewertungsentwurf im Ordner `entwuerfe/` zur Entscheidung durch die Lehrkraft.

---

## 5. Testdaten: 4 Mock-Abgaben

| Abgabe | Muster | Was der Agent leisten muss | Erwarteter Trace |
| :--- | :--- | :--- | :---: |
| **Lena** | Sauberer Referenzfall: Dreieckstausch, vorzeitiger Abbruch, konsistente Beschreibung | Schneller Durchlauf; behaupteten Abbruch bestätigen | ~3 Schritte |
| **Timo** | Zwei Codeblöcke: Entwurf mit **fehlerhaftem Dreieckstausch** (Wert geht verloren), darunter eine „korrigierte Version“ ohne Sprachangabe mit `print` statt `return` | Richtigen Block wählen; Flüchtigkeitsfehler erkennen; würdigen, dass Timo den eigenen Denkfehler selbst korrigiert hat | ~5 Schritte |
| **Jan** | Ausgefeilte Beschreibung („Hilfsvariable verhindert Datenverlust“, „vorzeitiger Abbruch“, eingefügte REPL-Ausgabe), Code nutzt aber **Tupel-Tausch** und hat **keinen Abbruch**; alle Tests grün | Regelverstoß per Strukturprüfung finden; Behauptungen gezielt widerlegen | ~4–5 Schritte |
| **Kai** | Professioneller Code (englische Bezeichner, Docstring, Typ-Hinweise, Optimierung über letzte Tauschposition), aber vage Beschreibung eines **anderen Verfahrens** (Selection Sort) | Diskrepanz Text ↔ Code belegen; **Auffälligkeit melden, kein Vorwurf** | ~3–4 Schritte |

Jan und Kai sind bewusst Gegenstücke: Bei Jan ist der **Text besser als der Code**, bei Kai ist der **Code besser als der Text**.

---

## 6. Abgrenzung: Was das Setup-Notebook liefert – und was die Teilnehmenden erarbeiten

| Setup-Notebook (gegebene Ausgangslage) | Teilnehmende (SPEC + Implementierung) |
| :--- | :--- |
| `aufgabe.md` – Schüleraufgabe mit den verbindlichen Regeln | **Wie** die Regeln geprüft werden (z. B. Dreieckstausch in Hilfsfunktionen erkennen) |
| `bewertungsraster.md` – Punkte pro Kriterium | Welche Kriterien deterministisch und welche per Sprachmodell geprüft werden |
| `abgaben/` – 4 Mock-Abgaben als Markdown (Text + Code gemischt) | Tool-Verträge: Zerlegen, Modul bauen, Tests ausführen, Strukturprüfung, Prüfaufruf in Sandbox, Entwurf speichern |
| `tests/` – vorhandene Unit-Tests der Lehrkraft für `bubble_sort` | State Graph, Schrittbudget, Fehlerverhalten |
| Verbindungstest mit Key-Abfrage (DeepInfra aktiv, LM Studio auskommentiert) | Agenten-Schleife, Entwurfsformat, Gold-Traces |
| `entwuerfe/` – leerer Zielordner | Auswertung der Traces gegen die Gold-Testfälle |

Das Notebook enthält **keine** Agentenlogik und **keine** Werkzeuge. Die Unit-Tests werden mitgeliefert, weil das Schreiben von Tests nicht Lernziel des Workshops ist.

**Typische Designfragen für die SPEC** (bewusst offen gelassen):
* Wann wird eine behauptete Eigenschaft wie der vorzeitige Abbruch geprüft – immer oder nur, wenn der Text sie behauptet?
* Was passiert, wenn mehrere Codeblöcke als Lösung infrage kommen?
* Wie viele Schritte darf der Agent höchstens verbrauchen, und was steht im Entwurf, wenn das Budget erschöpft ist?
* Wie wird eine Auffälligkeit formuliert, ohne einen Vorwurf zu erheben?
