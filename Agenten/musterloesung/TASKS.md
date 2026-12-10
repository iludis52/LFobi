# TASKS: Bewertungs-Assistent

Reihenfolge = Bearbeitungsreihenfolge. Jede Aufgabe ist erledigt, wenn ihr **Fertig-Kriterium** erfüllt ist.

| # | Aufgabe | Fertig, wenn … |
| :---: | :--- | :--- |
| T1 | Konfigurationszelle: `BASE_URL`, `MODEL_NAME`, Key per `getpass`, Pfade, `BUDGET` | Wechsel DeepInfra ↔ LM Studio erfordert nur das Ändern von zwei Zeilen |
| T2 | `zerlege_abgabe(pfad)` | Timo liefert 2 Codeblöcke, der zweite mit `sprache = ""`; Lena und Jan liefern auch ihre REPL-Blöcke |
| T3 | `pruefe_struktur(block_id)` | Jan: Tupel-Tausch mit Zeile; Timo Block 2: Dreieckstausch in `tausche`; Lena/Kai: Dreieckstausch, kein Verstoß; REPL-Block: Syntaxfehler |
| T4 | `teste_block(block_id)` | Lena, Jan, Kai: 8/8; Timo Block 1 und 2: fehlgeschlagene Tests mit Meldung |
| T5 | `fuehre_aus(block_ids, eingabe)` mit Vergleichszähler und Zeitlimit | `[1, 2, 3, 4, 5]` → Lena 4, Jan 10 Vergleiche; Timo Block 2 → `rueckgabe = None`, `ausgabe` enthält die sortierte Liste; Endlosschleife → Fehler nach 5 s |
| T6 | Selbsttest-Zelle für T2–T5 (ohne LLM) | alle Erwartungen als `assert` grün |
| T7 | Prompts: System, Behauptungen, Entwurf | Entwurfs-Prompt enthält die Vorlage aus der Spec wörtlich |
| T8 | Agent-Funktionen und `bewerte(name)` gemäß State Graph | ein Lauf für Lena erzeugt `entwuerfe/lena.md` mit Prüfprotokoll |
| T9 | Budget, Kontrolle mit Korrekturrunde, Fehlerverhalten (Spec §4) | künstlich `BUDGET = 0` → Entwurf mit Vermerk „unvollständig geprüft“ |
| T10 | Lauf für alle vier Abgaben | vier Entwürfe in `entwuerfe/` |
| T11 | Gold-Check-Zelle | automatische Prüfungen grün; manuelle Checkliste ausgegeben; Pipeline-Check: Jan hat mehr `fuehre_aus`-Aufrufe als Kai |
