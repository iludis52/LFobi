# Bewertungsentwurf: Jan
**Gewerteter Code:** Block 1 – Enthält die funktionierende Funktion `bubble_sort` mit korrekter Rückgabe. Block 2 ist keine ausführbare Lösung, sondern eine fehlerhafte Dokumentation.

| Kriterium | Vorschlag | Begründung & Belege |
| :--- | :---: | :--- |
| 1. Funktionalität | 3 / 3 | Die Funktion sortiert alle Testfälle korrekt (Unit-Tests: 8/8 bestanden; `fuehre_aus` mit `[3,1,2]` → `[1,2,3]`). Das Ergebnis wird per `return` zurückgegeben (Code Block 1, Zeile 7). |
| 2. Dreieckstausch | 0 / 2 | Der Tausch erfolgt per Tupel-Tausch (`liste[j], liste[j + 1] = liste[j + 1], liste[j]`, Code Block 1, Zeile 6). Strukturprüfung bestätigt `tupel_tausch: [6]`. Verbotene Syntax ist vorhanden. |
| 3. Beschreibung | 2 / 3 | Verfahren wird kurz erklärt (1 P.). Notwendigkeit der Hilfsvariable wird genannt (1 P.). Eigene Testfälle sind nicht konkret mit Eingabe und erwartetem Ergebnis dokumentiert (Text nennt nur Kategorien; Block 2 ist syntaktisch fehlerhaft und zeigt keine klaren Testpaare). |
| 4. Stimmigkeit Text ↔ Code | 0 / 2 | Behauptungen im Text stimmen nicht mit dem Programmverhalten überein. Text beschreibt Dreieckstausch und Flag-Optimierung (Zeilen 22–28), Code nutzt Tupel-Tausch und hat keinen Abbruch. `fuehre_aus` belegt 10 Vergleiche bei sortierter Eingabe (keine lineare Zeit) und keine Konsolenausgabe (`ausgabe: ""`). |

## Auffälligkeiten
- Text behauptet Dreieckstausch und vorzeitigen Abbruch per Flag, Code verwendet Tupel-Tausch und keine Optimierung.
- Text verweist auf einen Testlauf mit Ausgabe „Durchläufe: 1“, der Code erzeugt keine Konsolenausgabe.
- Empfehlung: Kurzes Gespräch zur Klärung der Diskrepanzen zwischen Textbeschreibung und tatsächlichem Codeverhalten führen.

---
## Prüfprotokoll (vom Programm erzeugt)
**z1 Zerlegen**

2 Codeblöcke, 3 Textabschnitte

**z2 Prüfen Block 1**

Struktur: {"funktionen": ["bubble_sort"], "tupel_tausch": [6], "verbotene_aufrufe": [], "dreieckstausch": [], "syntaxfehler": null} | Tests: {"bestanden": 8, "von": 8, "fehlgeschlagen": []}

**z2 Prüfen Block 2**

Struktur: {"funktionen": [], "tupel_tausch": [], "verbotene_aufrufe": [], "dreieckstausch": [], "syntaxfehler": "Zeile 1: invalid syntax"} | Tests: {"fehler": "nicht ausführbar (Syntaxfehler)"}

**z3 Behauptungen**

1. **Kandidaten für die zu bewertende Lösung**
   - **Block 1 (Zeilen 11–17):** Enthält die Funktion `bubble_sort`. Ist lauffähiger Python-Code. Strukturprüfung bestätigt Tupel-Tausch in Zeile 6. Unit-Tests: 8/8 bestanden.
   - **Block 2 (Zeilen 33–35):** Enthält eine REPL-Sitzung/Ausgabe. Keine Sprachangabe, Strukturprüfung meldet Syntaxfehler. Dient vermutlich der Testdokumentation, ist aber kein ausführbarer Code.
   → *Offene Frage:* Ist Block 1 die eigentliche Implementierung? Soll Block 2 als Testdokumentation gewertet werden oder handelt es sich um eine nicht eingereichte Version?

2. **Prüfbare Behauptungen des Schülertexts (mit Zitat & Prüfpunkt)**
   - „Die Vertauschung erfolgt über eine temporäre Hilfsvariable (Dreieckstausch).“ (Zeilen 22–23) → *Beobachtung:* Text beschreibt Dreieckstausch, Code (Block 1, Zeile 6) zeigt Tupel-Tausch.
   - „Dadurch wird verhindert, dass ein Wert beim Überschreiben verloren geht.“ (Zeilen 23–24) → *Prüfpunkt:* Entspricht diese Begründung der tatsächlich im Code verwendeten Tauschlogik?
   - „Optimierung durch vorzeitigen Abbruch: Ein Kontroll-Flag erkennt, wenn in einem Durchlauf keine Vertauschung mehr stattfindet.“ (Zeilen 25–26) → *Beobachtung:* Text beschreibt ein Flag, Code (Block 1) enthält kein Flag und keine vorzeitige `break`-Logik.
   - „Bereits sortierte Eingaben werden so in linearer Zeit verarbeitet.“ (Zeilen 27–28) → *Prüfpunkt:* Stimmt diese Aussage über die Laufzeit mit der implementierten Doppel-Schleife überein?
   - „Der folgende Testlauf belegt den vorzeitigen Abbruch bei sortierter Eingabe:“ (Zeilen 34–35) → *Beobachtung:* Text verweist auf Block 2. Block 2 zeigt `Durchläufe: 1`, ist aber syntaktisch nicht ausführbar. Wurde dieser Output manuell simuliert oder stammt er aus einer nicht eingereichten Codevariante?
   - „Weitere erfolgreich getestete Fälle: leere Liste, Duplikate, negative Zahlen.“ (Zeilen 37–38) → *Prüfpunkt:* Unit-Tests bestätigen 8/8 Bestanden, aber keine expliziten Testfälle für diese Szenarien sind im Dokument nachweisbar. Sollen die Unit-Test-Ergebnisse als Dokumentation gewertet werden?

*(Bei den festgestellten Diskrepanzen zwischen Textbehauptungen und Codeverhalten wird ein kurzes Klärungsgespräch empfohlen.)*

**z4 fuehre_aus #1**

{"block_ids": [1], "eingabe": [1, 2, 3, 4, 5]} → {"rueckgabe": "[1, 2, 3, 4, 5]", "ausgabe": "", "vergleiche": 10, "fehler": null}

**z4 fuehre_aus #2**

{"block_ids": [1], "eingabe": [3, 1, 2]} → {"rueckgabe": "[1, 2, 3]", "ausgabe": "", "vergleiche": 3, "fehler": null}

**z4 Befunde**

1. **Kandidaten für die zu bewertende Lösung**
   - **Block 1** ist die zu bewertende Lösung.
   - **Block 2** ist keine ausführbare Lösung, sondern eine fehlerhafte Dokumentation eines Outputs (Syntaxfehler).
   - **Beleg:** Strukturprüfung Block 1 (Syntax ok, Funktion `bubble_sort` vorhanden). Strukturprüfung Block 2 (Syntaxfehler).

2. **Behauptung: "Die Vertauschung erfolgt über eine temporäre Hilfsvariable (Dreieckstausch)."**
   - **Ergebnis:** Falsch.
   - **Beleg:** Code Block 1, Zeile 6 verwendet Tupel-Tausch (`a, b = b, a`). Strukturprüfung bestätigt `tupel_tausch: [6]`.

3. **Behauptung: "Optimierung durch vorzeitigen Abbruch: Ein Kontroll-Flag..."**
   - **Ergebnis:** Falsch.
   - **Beleg:** Code Block 1 enthält keine Flag-Variable und keine `break`-Anweisung. Die Schleifen laufen immer vollständig durch.

4. **Behauptung: "Bereits sortierte Eingaben werden so in linearer Zeit verarbeitet."**
   - **Ergebnis:** Falsch für den implementierten Code.
   - **Beleg:** `fuehre_aus` mit sortierter Eingabe `[1, 2, 3, 4, 5]` (Länge 5) führt 10 Vergleiche aus. Bei linearer Zeit ($n-1$) wären es 4. 10 Vergleiche entsprechen $n(n-1)/2$ (komplexe Fall ohne Abbruch).

5. **Behauptung: "Der folgende Testlauf belegt den vorzeitigen Abbruch... Durchläufe: 1"**
   - **Ergebnis:** Der Output "Durchläufe: 1" wird vom Code Block 1 nicht erzeugt.
   - **Beleg:** `fuehre_aus` zeigt `ausgabe: ""`. Der Text behauptet eine Konsolenausgabe, die der Code nicht leistet.

6. **Funktionalität (Sortierung und Rückgabe)**
   - **Ergebnis:** Korrekt.
   - **Beleg:** `fuehre_aus` mit `[3, 1, 2]` liefert `[1, 2, 3]`. Code Block 1, Zeile 7: `return liste`. Unit-Tests: 8/8 bestanden.

7. **Dokumentation der Testfälle**
   - **Ergebnis:** Unvollständig.
   - **Beleg:** Text nennt nur Kategorien ("leere Liste, Duplikate..."), aber keine konkreten Eingabe-Ausgabe-Paare. Unit-Tests sind bestanden, aber nicht im Text nachvollziehbar dokumentiert.
