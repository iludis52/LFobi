# Bewertungsentwurf: Lena
**Gewerteter Code:** Block 1 – Enthält die vollständige, syntaktisch korrekte und ausführbare Implementierung der Funktion `bubble_sort`. Block 2 ist kein ausführbarer Code, sondern ein dokumentiertes Beispiel.

| Kriterium | Vorschlag | Begründung & Belege |
| :--- | :---: | :--- |
| 1. Funktionalität | 3 / 3 | Die Funktion sortiert alle Testfälle korrekt (2 P.) und gibt das Ergebnis per `return` zurück (1 P.). Strukturprüfung bestätigt Syntaxfreiheit. Unit-Tests: 8 von 8 bestanden. Ausführung von `[5, 1, 4, 2]` liefert `[1, 2, 4, 5]` (Werkzeug `fuehre_aus`). |
| 2. Dreieckstausch | 2 / 2 | Der Tausch erfolgt per Dreieckstausch mit Hilfsvariable – direkt im Hauptcode. Strukturprüfung zeigt `"tupel_tausch": []`, `"verbotene_aufrufe": []` und `"dreieckstausch": [{"funktion": "bubble_sort", "zeilen": [7, 9]}]`. Code Zeilen 7–9 verwenden `temp` exakt wie gefordert. |
| 3. Beschreibung | 3 / 3 | Verfahren nachvollziehbar erklärt (1 P.): „vergleicht immer zwei benachbarte Zahlen…“ (Zeilen 3–4). Notwendigkeit der Hilfsvariable erklärt (1 P.): „…alter Wert von `liste[j]` überschrieben… merke ich ihn mir vorher in `temp`“ (Zeilen 27–30). Eigene Testfälle dokumentiert (1 P.): Tabelle mit Eingaben und erwarteten Ergebnissen (Zeilen 37–42). |
| 4. Stimmigkeit Text ↔ Code | 2 / 2 | Behauptungen im Text stimmen mit dem Programmverhalten überein (1 P.): Text behauptet vorzeitigen Abbruch bei sortierter Liste; Ausführung von `[1, 2, 3]` bestätigt 2 Vergleiche und sofortigen Abbruch. Der Text beschreibt das tatsächlich implementierte Verfahren (1 P.): Beschriebener Dreieckstausch und reduzierte Reichweite der inneren Schleife (`range(n - 1 - durchlauf)`) entsprechen exakt Code Zeilen 7–9 und 5. |

## Auffälligkeiten
- keine

---
## Prüfprotokoll (vom Programm erzeugt)
**z1 Zerlegen**

2 Codeblöcke, 2 Textabschnitte

**z2 Prüfen Block 1**

Struktur: {"funktionen": ["bubble_sort"], "tupel_tausch": [], "verbotene_aufrufe": [], "dreieckstausch": [{"funktion": "bubble_sort", "zeilen": [7, 9]}], "syntaxfehler": null} | Tests: {"bestanden": 8, "von": 8, "fehlgeschlagen": []}

**z2 Prüfen Block 2**

Struktur: {"funktionen": [], "tupel_tausch": [], "verbotene_aufrufe": [], "dreieckstausch": [], "syntaxfehler": "Zeile 1: invalid syntax"} | Tests: {"fehler": "nicht ausführbar (Syntaxfehler)"}

**z3 Behauptungen**

1. **Zu bewertender Codeblock:**
   - Kandidat A: Block 1 (Sprache: Python, Zeilen 12–24 im Dokument). Enthält die vollständige Funktion `bubble_sort(liste)` mit der geforderten Verschachtelung, dem Dreieckstausch (Zeilen 7–9) und der Rückgabe per `return` (Zeile 13).
   - Kandidat B: Block 2 (Sprache: keine Angabe, Zeilen 45–46 im Dokument). Enthält ein Doctest-ähnliches Beispiel. Laut Strukturprüfung nicht ausführbar (Syntaxfehler), dient jedoch als Behauptung zum Testverhalten.
   → Die zu bewertende Lösung ist Block 1. Block 2 ist als Testdokumentation/Verhaltensbehauptung zu prüfen.

2. **Prüfbare Behauptungen des Schülertexts (jeweils mit Zitat):**
   1. *Vergleichs- und Tauschlogik:* „vergleicht immer zwei benachbarte Zahlen. Ist die linke Zahl größer als die rechte, werden die beiden getauscht.“ (Zeilen 3–4)
   2. *Position des Maximums:* „Nach dem ersten Durchlauf steht die größte Zahl ganz hinten – sie ist ‚nach oben geblubbert‘.“ (Zeilen 5–6)
   3. *Reduzierte Vergleichsanzahl:* „jeder weitere Durchlauf ein Element weniger anschauen.“ (Zeile 7)
   4. *Notwendigkeit der Hilfsvariable:* „Wenn ich direkt `liste[j] = liste[j + 1]` schreibe, ist der alte Wert von `liste[j]` überschrieben und für immer weg. Deshalb merke ich ihn mir vorher in `temp` und schreibe ihn danach an die Stelle `j + 1`.“ (Zeilen 27–30)
   5. *Optimierung durch Abbruchflag:* „Ich merke mir in `getauscht`, ob in einem Durchlauf überhaupt getauscht wurde. Wenn nicht, ist die Liste schon sortiert und die Funktion hört auf.“ (Zeilen 32–34)
   6. *Laufzeit bei bereits sortierter Liste:* „Bei einer bereits sortierten Liste braucht sie deshalb nur einen einzigen Durchlauf.“ (Zeile 35)
   7. *Testergebnis (Block 2):* „`>>> bubble_sort([5, 1, 4, 2])` → `[1, 2, 4, 5]`“ (Zeilen 45–46)
   8. *Testfall-Tabelle:* Eingabe `[]` erwartet `[]`; Eingabe `[3, 3, 1]` erwartet `[1, 3, 3]`. (Zeilen 37–42)

**z4 fuehre_aus #1**

{"block_ids": [1], "eingabe": [1, 2, 3]} → {"rueckgabe": "[1, 2, 3]", "ausgabe": "", "vergleiche": 2, "fehler": null}

**z4 fuehre_aus #2**

{"block_ids": [1], "eingabe": [5, 1, 4, 2]} → {"rueckgabe": "[1, 2, 4, 5]", "ausgabe": "", "vergleiche": 6, "fehler": null}

**z4 Befunde**

1. **Zu bewertender Codeblock:**
   - Block 1 ist die zu bewertende Lösung. Block 2 ist kein ausführbarer Code, sondern ein dokumentiertes Beispiel.

2. **Prüfbare Behauptungen:**
   - **Vergleichs- und Tauschlogik:** „vergleicht immer zwei benachbarte Zahlen. Ist die linke Zahl größer als die rechte, werden die beiden getauscht.“ → **Bestätigt**. Code Zeilen 6–9 implementieren dies direkt.
   - **Position des Maximums:** „Nach dem ersten Durchlauf steht die größte Zahl ganz hinten“. → **Bestätigt**. Dies ist die korrekte Eigenschaft von Bubble Sort, die durch die Schleifenstruktur `range(n - 1 - durchlauf)` sichergestellt wird.
   - **Reduzierte Vergleichsanzahl:** „jeder weitere Durchlauf ein Element weniger anschauen.“ → **Bestätigt**. Die innere Schleife nutzt `range(n - 1 - durchlauf)`, was die Reichweite pro Durchlauf um 1 reduziert.
   - **Notwendigkeit der Hilfsvariable:** „Wenn ich direkt `liste[j] = liste[j + 1]` schreibe, ist der alte Wert von `liste[j]` überschrieben... Deshalb merke ich ihn mir vorher in `temp`“. → **Bestätigt**. Der Code verwendet `temp` (Zeilen 7–9) genau für diesen Dreieckstausch.
   - **Optimierung durch Abbruchflag:** „Ich merke mir in `getauscht`, ob in einem Durchlauf überhaupt getauscht wurde. Wenn nicht, ist die Liste schon sortiert und die Funktion hört auf.“ → **Bestätigt**. Code Zeilen 4, 10–12 implementieren diesen Early-Exit.
   - **Laufzeit bei bereits sortierter Liste:** „Bei einer bereits sortierten Liste braucht sie deshalb nur einen einzigen Durchlauf.“ → **Bestätigt**. Test mit `[1, 2, 3]` ergab 2 Vergleiche (entspricht einem Durchlauf der inneren Schleife für n=3) und Abbruch.
   - **Testergebnis (Block 2):** „`>>> bubble_sort([5, 1, 4, 2])` → `[1, 2, 4, 5]`“. → **Bestätigt**. Testausführung ergab `rueckgabe: [1, 2, 4, 5]`.
   - **Testfall-Tabelle:** Eingabe `[]` erwartet `[]`; Eingabe `[3, 3, 1]` erwartet `[1, 3, 3]`. → **Bestätigt**. `[]` führt zu leerer Schleife (Rückgabe `[]`). `[3, 3, 1]` wird korrekt zu `[1, 3, 3]` sortiert.
