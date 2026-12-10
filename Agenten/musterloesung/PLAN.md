# PLAN: Umsetzung des Bewertungs-Assistenten

Grundlage: [SPEC.md](SPEC.md). Umsetzung als **ein Jupyter-Notebook** (`bewertungs_agent.ipynb`), damit Lehrkräfte jede Zeile sehen.

## 1. Technische Entscheidungen
| Thema | Entscheidung | Begründung |
| :--- | :--- | :--- |
| Framework | reines Python, kein LangGraph | die Agenten-Schleife bleibt sichtbar (ca. 15 Zeilen); jede Zustandsfunktion ließe sich später 1:1 als LangGraph-Knoten übernehmen |
| Abhängigkeiten | nur `openai` + Standardbibliothek | wenig Installationsprobleme im Workshop |
| Datenquelle | liest `../workshop_bewertungs_agent/` (vom Setup-Notebook erzeugt) | Musterlösung verändert die Ausgangslage nicht |
| Codeblöcke finden | regulärer Ausdruck für ```` ``` ````-Blöcke, mit und ohne Sprachangabe | deterministisch, leicht erklärbar |
| Strukturprüfung | Modul `ast` (Syntaxbaum) | erkennt Tupel-Tausch und Dreieckstausch unabhängig von Variablennamen |
| Schülercode ausführen | `subprocess` mit 5 s Zeitlimit in temporärem Ordner | Endlosschleifen legen das Notebook nicht lahm |
| Vergleiche zählen | Eingabewerte werden in eine Klasse `Zahl` verpackt, die jeden `<`/`>`-Vergleich mitzählt | funktioniert mit jeder Schülerlösung ohne Codeänderung |
| Tool-Calling | natives `tools=`-Format der OpenAI-API, ein einziges Tool `fuehre_aus` | identisch bei DeepInfra und LM Studio |
| Trace | Liste aller Schritte (Phase, Werkzeug, Eingabe, Ergebnis) je Abgabe | Grundlage für Prüfprotokoll und Gold-Check |

## 2. Aufbau des Notebooks
| Abschnitt | Inhalt | Art |
| :---: | :--- | :--- |
| 0 | Konfiguration: `BASE_URL`, `MODEL_NAME`, Key per `getpass`, Pfade, `BUDGET = 5` | Einstellungen |
| 1 | Werkzeuge: `zerlege_abgabe`, `pruefe_struktur`, `teste_block`, `fuehre_aus` | deterministisch |
| 2 | Selbsttest der Werkzeuge an den Mock-Abgaben (ohne LLM) | deterministisch |
| 3 | Prompts: System, Behauptungen, Entwurf (mit Vorlage aus der Spec) | Texte |
| 4 | Agent: `vorbereiten` → `behauptungen` → `untersuchen` → `entwurf` → `kontrolle` → `speichern` | State Graph |
| 5 | Lauf für alle vier Abgaben, Anzeige von Entwurf und Trace | Ausführung |
| 6 | Gold-Check: automatische Prüfung der Gold-Testfälle + Pipeline-Check | Evaluation |

Jeder Zustand des Graphen ist **eine Funktion** mit gleichem Namen. Die Funktion `bewerte(name)` ruft sie in fester Reihenfolge auf – das ist der äußere State Graph in Code.

## 3. Teststrategie
1. **Werkzeuge ohne LLM** (Abschnitt 2): feste Erwartungen, z. B. Jan → Tupel-Tausch in Zeile 6; Timo Block 2 → Dreieckstausch in `tausche`; sortierte Liste → Lena 4 / Jan 10 Vergleiche.
2. **Agent mit LLM** (Abschnitt 6): Gold-Testfälle aus der Spec. Punkte und verbotene Wörter werden automatisch geprüft; inhaltliche Punkte (z. B. „Selbstkorrektur erwähnt“) als Checkliste für die manuelle Durchsicht.
3. Da LLM-Ergebnisse schwanken: jeden Lauf **zweimal** ausführen und Abweichungen notieren.

## 4. Risiken
| Risiko | Gegenmaßnahme |
| :--- | :--- |
| Modell ruft `fuehre_aus` nie auf | System-Prompt verlangt: jede Behauptung über Programmverhalten muss mit `fuehre_aus` belegt werden |
| Modell hält REPL-Blöcke für Lösungscode | `pruefe_struktur` meldet Syntaxfehler bzw. „keine Funktion“ – Hinweis im Kontext |
| Entwurf weicht von Vorlage ab | Kontrolle + eine Korrekturrunde (Spec §4) |
