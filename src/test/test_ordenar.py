# test/test_bubble_sort.py

import unittest
from main.ordenar import BubbleSort

class TestBubbleSort(unittest.TestCase):

    def setUp(self):
        print("Preparando entorno de prueba...")

    def tearDown(self):
        print("Finalizando entorno de prueba...")

    def test_orden_ascendente(self):
        data = [5, 1, 4, 2, 8]
        sorter = BubbleSort(data)
        self.assertEqual(sorter.sort(), [1, 2, 4, 5, 8])

    def test_lista_vacia(self):
        data = []
        sorter = BubbleSort(data)
        self.assertEqual(sorter.sort(), [])

    def test_lista_un_elemento(self):
        data = [10]
        sorter = BubbleSort(data)
        self.assertEqual(sorter.sort(), [10])

    def test_lista_ya_ordenada(self):
        data = [1, 2, 3, 4, 5]
        sorter = BubbleSort(data)
        self.assertEqual(sorter.sort(), [1, 2, 3, 4, 5])

    def test_lista_con_repetidos(self):
        data = [3, 3, 2, 1, 2]
        sorter = BubbleSort(data)
        self.assertEqual(sorter.sort(), [1, 2, 2, 3, 3])

if __name__ == '__main__':
    unittest.main()
