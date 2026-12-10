# Praktikumsaufgabe: Bubble Sort mit Dreieckstausch

Implementiere den Sortieralgorithmus **Bubble Sort** in Python und beschreibe
dein Vorgehen in eigenen Worten.

## Anforderungen an den Code
1. Schreibe eine Funktion `bubble_sort(liste)`, die eine Liste von Zahlen
   aufsteigend sortiert und die sortierte Liste **mit `return` zurückgibt**.
2. Der Tausch zweier Elemente erfolgt als **Dreieckstausch mit Hilfsvariable**.
   Nicht zulässig sind:
   - der Python-Tupel-Tausch (`a, b = b, a`),
   - die eingebauten Funktionen `sorted()` und `list.sort()`.
3. Eine **Hilfsfunktion** für den Tausch (z. B. `tausche(liste, i, j)`) ist
   erlaubt, sofern sie selbst einen Dreieckstausch verwendet.

## Anforderungen an die Beschreibung
4. Erkläre, wie Bubble Sort vorgeht (Vergleiche, Durchläufe).
5. Erkläre, warum beim Tauschen eine Hilfsvariable nötig ist.
6. Dokumentiere eigene Testfälle mit Eingabe und erwartetem Ergebnis.

## Abgabeform
Gib **ein einziges Markdown-Dokument** ab, in dem Beschreibung und Code
stehen. Den Code fügst du als Codeblock ein.
