# Bewertungsentwurf: Kai
**Gewerteter Code:** Block 1 – Enthält die geforderte Funktion `bubble_sort` mit der vollständigen Sortierlogik und dem Tauschmechanismus.

| Kriterium | Vorschlag | Begründung & Belege |
| :--- | :---: | :--- |
| 1. Funktionalität | 3 / 3 | Die Funktion sortiert alle Testfälle korrekt: Unit-Tests (8/8 bestanden) und `fuehre_aus` mit Eingabe `[3, 1, 2]` liefern `[1, 2, 3]` (2 P.). Das Ergebnis wird per `return values` (Block 1, Zeile 17) zurückgegeben (1 P.). |
| 2. Dreieckstausch | 2 / 2 | Der Tausch erfolgt explizit mit einer Hilfsvariable `tmp` (Block 1, Zeilen 12–14). Strukturprüfung bestätigt Dreieckstausch, keine Tupel-Tausche oder verbotenen Funktionen (`sorted()`, `.sort()`). |
| 3. Beschreibung | 1 / 3 | Die Notwendigkeit der Hilfsvariable wird genannt („Beim Tauschen braucht man eine Variable, sonst geht es nicht.“, Zeile 28) (1 P.). Das Sortierverfahren wird jedoch falsch als „kleinste Zahl suchen und nach vorne tauschen“ beschrieben (0 P.). Eigene Testfälle mit expliziter Eingabe/Ergebnis-Dokumentation fehlen (0 P.). |
| 4. Stimmigkeit Text ↔ Code | 1 / 2 | Die Behauptung „es hat funktioniert“ stimmt mit dem Werkzeugergebnis überein (1 P.). Der Text beschreibt jedoch Selection Sort, nicht den implementierten Bubble Sort (0 P.). |

## Auffälligkeiten
- Text beschreibt ein Auswahlverfahren („suche die kleinste Zahl, die tausche ich dann ganz nach vorne“, Zeilen 3–6), während der Code ein klassisches Bubble Sort mit Nachbervergleich implementiert (Block 1, Zeilen 10–16). Empfehlung: Gespräch über die korrekte Funktionsweise von Bubble Sort führen.
- Die Dokumentation der Testfälle (Anforderung 6) fehlt im Text; es wird nur allgemein „mit ein paar Zahlen getestet“ erwähnt (Zeile 30). Empfehlung: Nachreichen der konkreten Eingabe-/Ausgabe-Paare.

---
## Prüfprotokoll (vom Programm erzeugt)
**z1 Zerlegen**

1 Codeblöcke, 2 Textabschnitte

**z2 Prüfen Block 1**

Struktur: {"funktionen": ["bubble_sort"], "tupel_tausch": [], "verbotene_aufrufe": [], "dreieckstausch": [{"funktion": "bubble_sort", "zeilen": [12, 14]}], "syntaxfehler": null} | Tests: {"bestanden": 8, "von": 8, "fehlgeschlagen": []}

**z3 Behauptungen**

1. **Codeblock-Kandidat:** Block 1 (Sprache: python, Zeilen 9–25 im Dokument), der die Funktion `bubble_sort` enthält.

2. **Prüfbare Behauptungen des Schülertexts:**
   - Zum Sortierverfahren: „Ich gehe die Liste durch und suche die kleinste Zahl, die tausche ich dann ganz nach vorne. Danach suche ich die nächstkleinere Zahl und setze sie an die zweite Stelle.“ (Zeilen 3–6)
   - Zur Notwendigkeit der Hilfsvariable: „Beim Tauschen braucht man eine Variable, sonst geht es nicht.“ (Zeile 28)
   - Zu Testergebnissen: „Ich habe es mit ein paar Zahlen getestet und es hat funktioniert.“ (Zeile 30)

**z4 fuehre_aus #1**

{"block_ids": [1], "eingabe": [3, 1, 2]} → {"rueckgabe": "[1, 2, 3]", "ausgabe": "", "vergleiche": 3, "fehler": null}

**z4 Befunde**

1. **Welcher Codeblock bildet die Lösung?**
   → Block 1.
   → Beleg: Block 1 enthält die Funktion `bubble_sort` (Zeilen 1–17 des Blocks).

2. **Behauptung: „Ich gehe die Liste durch und suche die kleinste Zahl, die tausche ich dann ganz nach vorne.“**
   → Widerspruch zum Code. Der Text beschreibt Selection Sort, der Code implementiert Bubble Sort (Vergleich benachbarter Elemente).
   → Beleg: Text Zeilen 3–6 vs. Code Zeilen 10–16 (`if values[i] > values[i + 1]`).

3. **Behauptung: „Beim Tauschen braucht man eine Variable, sonst geht es nicht.“**
   → Übereinstimmung. Der Code verwendet einen Dreieckstausch mit Hilfsvariable `tmp`.
   → Beleg: Code Zeilen 12–14.

4. **Behauptung: „Ich habe es mit ein paar Zahlen getestet und es hat funktioniert.“**
   → Bestätigt. Der Code sortiert korrekt und gibt das Ergebnis zurück.
   → Beleg: Unit-Tests (8/8 bestanden), `fuehre_aus` mit `[3, 1, 2]` liefert `[1, 2, 3]`.
