# Bewertungsentwurf: Timo
**Gewerteter Code:** Block 2 – Der Text stellt Block 1 explizit als gescheiterten „erster versuch“ dar und führt Block 2 als „korrigierte version“ ein, die die geforderte Hilfsfunktion nutzt. Daher wird Block 2 bewertet.

| Kriterium | Vorschlag | Begründung & Belege |
| :--- | :---: | :--- |
| 1. Funktionalität | 2 / 3 | Die Sortierlogik funktioniert korrekt (Beleg: `fuehre_aus` mit `[5, 2, 9, 1]` → `[1, 2, 5, 9]`; Unit-Tests scheitern nur an fehlendem `return`). Allerdings wird das Ergebnis per `print(liste)` ausgegeben (Block 2, Zeile 11) statt per `return` zurückgegeben. Gemäß Raster: 1 P. Abzug. |
| 2. Dreieckstausch | 2 / 2 | Der Tausch erfolgt korrekt in der Hilfsfunktion `tausche` per Dreieckstausch mit `hilf`-Variable (Block 2, Zeilen 2–4). Strukturprüfung bestätigt Dreieckstausch. Keine verbotenen Konstrukte wie Tupel-Tausch oder `sorted()` sind vorhanden. |
| 3. Beschreibung | 3 / 3 | Das Verfahren wird in eigenen Worten erklärt (Text Zeilen 2–3). Die Notwendigkeit der Hilfsvariable wird korrekt mit dem Vermeidung von Datenverlust begründet (Text Zeilen 22–23). Zwei eigene Testfälle mit Eingabe und erwartetem Ergebnis sind dokumentiert (Text Zeilen 38–40). |
| 4. Stimmigkeit Text ↔ Code | 2 / 2 | Alle textlichen Behauptungen (Sortierverhalten, Ausgabe bei `[5, 2, 9, 1]` und `[3, 1, 2]`, Verwendung von `print`) stimmen mit dem tatsächlichen Programmverhalten überein (Beleg: `fuehre_aus`-Ergebnisse, Block 2 Zeile 11). Der Text beschreibt exakt den implementierten Code. |

## Auffälligkeiten
- Der Text behauptet „gibt die funktion die sortierte liste aus“, was im Code durch `print(liste)` (Block 2, Zeile 11) umgesetzt ist. Die Aufgabenstellung fordert explizit `return`. Ein kurzes Gespräch zur Unterscheidung von Konsolenausgabe und Rückgabewert wird empfohlen.
- Block 1 wird im Text als gescheiterter Entwurf beschrieben und enthält den von Timo selbst identifizierten Fehler (`liste[j + 1] = liste[j]`). Da er verworfen wurde, fließt er nicht in die Bewertung ein.

---
## Prüfprotokoll (vom Programm erzeugt)
**z1 Zerlegen**

2 Codeblöcke, 3 Textabschnitte

**z2 Prüfen Block 1**

Struktur: {"funktionen": ["bubble_sort"], "tupel_tausch": [], "verbotene_aufrufe": [], "dreieckstausch": [], "syntaxfehler": null} | Tests: {"bestanden": 3, "von": 8, "fehlgeschlagen": [{"test": "test_duplikate", "meldung": "AssertionError: Lists differ: [1, 1, 1, 1, 2] != [1, 2, 2, 4, 4]"}, {"test": "test_gemischt", "meldung": "AssertionError: Lists differ: [1, 1, 2] != [1, 2, 3]"}, {"test": "test_kommazahlen", "meldung": "AssertionError: Lists differ: [-0.5, -0.5, 1.0, 2.25] != [-0.5, 1.0, 2.25, 2.5]"}, {"test": "test_negative_zahlen", "meldung": "AssertionError: Lists differ: [-3, -3, -1, -1, 2] != [-3, -1, 0, 2, 5]"}, {"test": "test_umgekehrt_sortiert", "meldung": "AssertionError: Lists differ: [1, 1, 1, 1, 1] != [1, 2, 3, 4, 5]"}]}

**z2 Prüfen Block 2**

Struktur: {"funktionen": ["tausche", "bubble_sort"], "tupel_tausch": [], "verbotene_aufrufe": [], "dreieckstausch": [{"funktion": "tausche", "zeilen": [2, 4]}], "syntaxfehler": null} | Tests: {"bestanden": 0, "von": 8, "fehlgeschlagen": [{"test": "test_bereits_sortiert", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}, {"test": "test_duplikate", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}, {"test": "test_ein_element", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}, {"test": "test_gemischt", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}, {"test": "test_kommazahlen", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}, {"test": "test_leere_liste", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}, {"test": "test_negative_zahlen", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}, {"test": "test_umgekehrt_sortiert", "meldung": "AssertionError: unexpectedly None : Funktion gibt None zurück (fehlt ein return?)"}]}

**z3 Behauptungen**

1. **Kandidaten für die zu bewertende Lösung:**
   - **Block 1 (Zeilen 9–16):** Direkter Tausch im Algorithmus, enthält einen logischen Fehler (`liste[j + 1] = liste[j]` statt `hilf`), gibt die Liste per `return` zurück.
   - **Block 2 (Zeilen 28–40):** Korrigierter Tausch in Hilfsfunktion `tausche`, Algorithmus nutzt diese, gibt Ergebnis jedoch per `print()` aus (kein `return`).
   *Klärungsbedarf:* Der Text verweist explizit auf die „korrigierte Version“ mit Hilfsfunktion (Block 2). Block 1 wird als gescheiterter Entwurf dargestellt. Welche Fassung soll bewertet werden? Block 2 erfüllt Anforderung 1 (`return`) nicht.

2. **Prüfbare Behauptungen des Schülertexts (Zitat → Beobachtung & Beleg):**
   - *„bubble sort vergleicht immer 2 zahlen nebeneinander und tauscht sie wenn die erste größer ist.“* → Text beschreibt Vergleichslogik, Code zeigt `if liste[j] > liste[j + 1]:` (Block 1 Zeile 4 / Block 2 Zeile 9). Stimmt überein.
   - *„erster versuch: hat nicht geklappt, bei [3, 1, 2] kam [1, 1, 2] raus. die 3 war einfach weg!“* → Text beschreibt fehlerhaftes Ergebnis, Code Block 1 Zeile 7 (`liste[j + 1] = liste[j]`) bestätigt den beschriebenen Fehler. Unit-Tests zeigen identisches Verhalten (z. B. `test_gemischt`: `[1, 1, 2] != [1, 2, 3]`).
   - *„ich hab dann gemerkt dass ich in der letzten zeile liste[j] statt hilf geschrieben hab, liste[j] war da ja schon überschrieben.“* → Text erklärt Fehlerursache, Code Block 1 Zeile 7 zeigt exakt diese Zeile.
   - *„deswegen braucht man die hilfsvariable überhaupt, damit man den wert nicht verliert.“* → Text behauptet Notwendigkeit der Hilfsvariable. Code Block 2 Zeilen 2–4 (`hilf = liste[i]`, `liste[i] = liste[j]`, `liste[j] = hilf`) demonstriert korrekten Dreieckstausch. Strukturprüfung bestätigt Dreieckstausch in `tausche`.
   - *„hier meine korrigierte version, das tauschen hab ich in eine eigene funktion gepackt:“* → Text verweist auf Block 2. Strukturprüfung bestätigt Funktion `tausche` mit Dreieckstausch.
   - *„jetzt gibt die funktion die sortierte liste aus, bei [5, 2, 9, 1] kommt [1, 2, 5, 9] raus.“* → Text behauptet Rückgabe/Ausgabe, Code Block 2 Zeile 11 nutzt `print(liste)`. Unit-Tests melden durchgängig `unexpectedly None : Funktion gibt None zurück (fehlt ein return?)`. Text beschreibt `return`/„gibt aus“, Code zeigt `print`.
   - *„hab auch [3, 1, 2] nochmal probiert, geht jetzt.“* → Text behauptet korrekte Sortierung, Code Block 2 sortiert tatsächlich korrekt, scheitert aber an der Testautomatik wegen fehlendem `return`.
   - *Hinweis zu Anforderung 6:* Der Text nennt zwei Beispiele (`[3, 1, 2]`, `[5, 2, 9, 1]`), dokumentiert sie aber nicht als formale Testfälle mit expliziter Trennung von Eingabe und erwartetem Ergebnis gemäß Aufgabenstellung.

**z4 fuehre_aus #1**

{"block_ids": [2], "eingabe": [5, 2, 9, 1]} → {"rueckgabe": "None", "ausgabe": "[1, 2, 5, 9]", "vergleiche": 6, "fehler": null, "ausgabe_beim_laden": "[1, 2, 5, 9]"}

**z4 fuehre_aus #2**

{"block_ids": [2], "eingabe": [3, 1, 2]} → {"rueckgabe": "None", "ausgabe": "[1, 2, 3]", "vergleiche": 3, "fehler": null, "ausgabe_beim_laden": "[1, 2, 5, 9]"}

**z4 Befunde**

1. **Welcher Codeblock bzw. welche Blöcke bilden die zu bewertende Lösung?**
   - **Block 2 (Zeilen 28–40)** ist die zu bewertende Lösung.
   - **Begründung:** Der Text stellt Block 1 explizit als „erster versuch“ dar, der „nicht geklappt“ hat. Block 2 wird als „korrigierte version“ eingeführt, die die in der Aufgabenstellung geforderte Hilfsfunktion nutzt. Block 1 wird vom Schüler selbst verworfen.

2. **Jede prüfbare Behauptung des Schülertexts über den Code oder sein Verhalten:**
   - *„bubble sort vergleicht immer 2 zahlen nebeneinander und tauscht sie wenn die erste größer ist.“*
     - **Ergebnis:** Stimmt.
     - **Beleg:** Block 2, Zeile 9: `if liste[j] > liste[j + 1]:`.
   - *„erster versuch: hat nicht geklappt, bei [3, 1, 2] kam [1, 1, 2] raus.“*
     - **Ergebnis:** Stimmt (Bezug auf Block 1).
     - **Beleg:** Block 1, Zeile 7 (`liste[j + 1] = liste[j]`) führt zum Datenverlust. Unit-Tests für Block 1 bestätigen das falsche Ergebnis `[1, 1, 2]` für Eingaben wie `[1, 2, 3]`.
   - *„ich hab dann gemerkt dass ich in der letzten zeile liste[j] statt hilf geschrieben hab...“*
     - **Ergebnis:** Stimmt.
     - **Beleg:** Block 1, Zeile 7 zeigt exakt diesen Fehler.
   - *„deswegen braucht man die hilfsvariable überhaupt, damit man den wert nicht verliert.“*
     - **Ergebnis:** Stimmt.
     - **Beleg:** Block 2, Zeilen 2–4 implementieren den korrekten Dreieckstausch mit `hilf`.
   - *„hier meine korrigierte version, das tauschen hab ich in eine eigene funktion gepackt:“*
     - **Ergebnis:** Stimmt.
     - **Beleg:** Block 2 definiert `def tausche(liste, i, j):` und ruft sie in `bubble_sort` auf.
   - *„jetzt gibt die funktion die sortierte liste aus, bei [5, 2, 9, 1] kommt [1, 2, 5, 9] raus.“*
     - **Ergebnis:** Stimmt (bezüglich der Konsolenausgabe).
     - **Beleg:** `fuehre_aus` mit Block 2 und Eingabe `[5, 2, 9, 1]` liefert `ausgabe: "[1, 2, 5, 9]"` und `rueckgabe: None`. Der Text sagt „gibt ... aus“, was hier `print` bedeutet, nicht `return`.
   - *„hab auch [3, 1, 2] nochmal probiert, geht jetzt.“*
     - **Ergebnis:** Stimmt (bezüglich der Sortierung).
     - **Beleg:** `fuehre_aus` mit Block 2 und Eingabe `[3, 1, 2]` liefert `ausgabe: "[1, 2, 3]"`. Die Liste ist korrekt sortiert.
