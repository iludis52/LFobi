# bubblesort timo

bubble sort vergleicht immer 2 zahlen nebeneinander und tauscht sie wenn die
erste größer ist. das macht man so oft bis alles stimmt.

erster versuch:

```python
def bubble_sort(liste):
    for i in range(len(liste)):
        for j in range(len(liste) - 1):
            if liste[j] > liste[j + 1]:
                hilf = liste[j]
                liste[j] = liste[j + 1]
                liste[j + 1] = liste[j]
    return liste
```

hat nicht geklappt, bei [3, 1, 2] kam [1, 1, 2] raus. die 3 war einfach weg!
ich hab dann gemerkt dass ich in der letzten zeile liste[j] statt hilf
geschrieben hab, liste[j] war da ja schon überschrieben. deswegen braucht man
die hilfsvariable überhaupt, damit man den wert nicht verliert.

hier meine korrigierte version, das tauschen hab ich in eine eigene funktion
gepackt:

```
def tausche(liste, i, j):
    hilf = liste[i]
    liste[i] = liste[j]
    liste[j] = hilf

def bubble_sort(liste):
    for i in range(len(liste)):
        for j in range(len(liste) - 1 - i):
            if liste[j] > liste[j + 1]:
                tausche(liste, j, j + 1)
    print(liste)

bubble_sort([5, 2, 9, 1])
```

jetzt gibt die funktion die sortierte liste aus, bei [5, 2, 9, 1] kommt
[1, 2, 5, 9] raus. hab auch [3, 1, 2] nochmal probiert, geht jetzt.
