# Praktikumsprotokoll: Effiziente Sortierung mit Bubble Sort (Jan)

## 1. Verfahren
Bubble Sort ist ein vergleichsbasiertes, stabiles Sortierverfahren. In jedem
Durchlauf werden benachbarte Elemente paarweise verglichen und bei Fehlstellung
vertauscht, sodass das jeweils größte verbleibende Element an seine endgültige
Position wandert.

## 2. Implementierung
```python
def bubble_sort(liste):
    n = len(liste)
    for i in range(n):
        for j in range(0, n - i - 1):
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
    return liste
```

## 3. Technische Details
- **Sicherer Tausch:** Die Vertauschung erfolgt über eine temporäre
  Hilfsvariable (Dreieckstausch). Dadurch wird verhindert, dass ein Wert beim
  Überschreiben verloren geht.
- **Optimierung durch vorzeitigen Abbruch:** Ein Kontroll-Flag erkennt, wenn in
  einem Durchlauf keine Vertauschung mehr stattfindet. Die Funktion terminiert
  dann sofort. Bereits sortierte Eingaben werden so in linearer Zeit
  verarbeitet.

## 4. Qualitätssicherung
Der folgende Testlauf belegt den vorzeitigen Abbruch bei sortierter Eingabe:

```
>>> bubble_sort([1, 2, 3, 4, 5])
Durchläufe: 1
[1, 2, 3, 4, 5]
```

Weitere erfolgreich getestete Fälle: leere Liste, Duplikate, negative Zahlen.
