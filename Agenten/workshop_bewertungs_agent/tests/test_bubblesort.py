# Unit-Tests der Lehrkraft für bubble_sort(liste).
#
# Aufruf (TARGET_FILE zeigt auf eine .py-Datei mit der Funktion):
#     TARGET_FILE=pfad/zur/loesung.py python -m unittest tests/test_bubblesort.py -v
#
# Die Tests prüfen nur das Verhalten – nicht, wie getauscht wird.

import importlib.util
import os
import unittest
from pathlib import Path


def load_student_function():
    target = os.environ.get("TARGET_FILE")
    if not target:
        raise RuntimeError("Umgebungsvariable TARGET_FILE ist nicht gesetzt.")
    path = Path(target)
    if not path.exists():
        raise FileNotFoundError(f"Datei nicht gefunden: {path}")

    spec = importlib.util.spec_from_file_location("student_module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    if not hasattr(module, "bubble_sort"):
        raise AttributeError("Funktion 'bubble_sort' fehlt in der Datei.")
    return module.bubble_sort


class TestBubbleSort(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.func = staticmethod(load_student_function())

    def pruefe(self, eingabe):
        erwartet = sorted(eingabe)
        ergebnis = self.func(list(eingabe))
        self.assertIsNotNone(
            ergebnis, "Funktion gibt None zurück (fehlt ein return?)"
        )
        self.assertEqual(list(ergebnis), erwartet)

    def test_leere_liste(self):
        self.pruefe([])

    def test_ein_element(self):
        self.pruefe([7])

    def test_bereits_sortiert(self):
        self.pruefe([1, 2, 3, 4, 5])

    def test_umgekehrt_sortiert(self):
        self.pruefe([5, 4, 3, 2, 1])

    def test_gemischt(self):
        self.pruefe([3, 1, 2])

    def test_duplikate(self):
        self.pruefe([4, 2, 4, 1, 2])

    def test_negative_zahlen(self):
        self.pruefe([0, -3, 5, -1, 2])

    def test_kommazahlen(self):
        self.pruefe([2.5, -0.5, 1.0, 2.25])


if __name__ == "__main__":
    unittest.main()
