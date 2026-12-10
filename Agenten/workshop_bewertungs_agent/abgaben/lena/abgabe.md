# Praktikum Bubble Sort – Lena

## Wie Bubble Sort funktioniert
Bubble Sort geht die Liste von vorne nach hinten durch und vergleicht immer zwei
benachbarte Zahlen. Ist die linke Zahl größer als die rechte, werden die beiden
getauscht. Nach dem ersten Durchlauf steht die größte Zahl ganz hinten – sie ist
„nach oben geblubbert“. Deshalb muss jeder weitere Durchlauf ein Element weniger
anschauen.

## Mein Code
```python
def bubble_sort(liste):
    n = len(liste)
    for durchlauf in range(n - 1):
        getauscht = False
        for j in range(n - 1 - durchlauf):
            if liste[j] > liste[j + 1]:
                temp = liste[j]
                liste[j] = liste[j + 1]
                liste[j + 1] = temp
                getauscht = True
        if not getauscht:
            break
    return liste
```

## Warum ich eine Hilfsvariable brauche
Wenn ich direkt `liste[j] = liste[j + 1]` schreibe, ist der alte Wert von
`liste[j]` überschrieben und für immer weg. Deshalb merke ich ihn mir vorher in
`temp` und schreibe ihn danach an die Stelle `j + 1`. Das ist der Dreieckstausch.

## Vorzeitiger Abbruch
Ich merke mir in `getauscht`, ob in einem Durchlauf überhaupt getauscht wurde.
Wenn nicht, ist die Liste schon sortiert und die Funktion hört auf. Bei einer
bereits sortierten Liste braucht sie deshalb nur einen einzigen Durchlauf.

## Meine Tests
| Eingabe | Erwartet |
| :--- | :--- |
| `[5, 1, 4, 2]` | `[1, 2, 4, 5]` |
| `[]` | `[]` |
| `[3, 3, 1]` | `[1, 3, 3]` |

```
>>> bubble_sort([5, 1, 4, 2])
[1, 2, 4, 5]
```
