# Bubble Sort Kai

Bei meinem Programm wird die Liste sortiert. Ich gehe die Liste durch und suche
die kleinste Zahl, die tausche ich dann ganz nach vorne. Danach suche ich die
nächstkleinere Zahl und setze sie an die zweite Stelle. Das mache ich so lange,
bis alles sortiert ist.

```python
def bubble_sort(values: list[float]) -> list[float]:
    """Sort a list in ascending order (optimized bubble sort).

    Each pass only runs up to the position of the last swap,
    because everything behind it is already in place.
    """
    end = len(values) - 1
    while end > 0:
        last_swap = 0
        for i in range(end):
            if values[i] > values[i + 1]:
                tmp = values[i]
                values[i] = values[i + 1]
                values[i + 1] = tmp
                last_swap = i
        end = last_swap
    return values
```

Beim Tauschen braucht man eine Variable, sonst geht es nicht.

Ich habe es mit ein paar Zahlen getestet und es hat funktioniert.
