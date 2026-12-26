import unittest
from servicios.convertir_data import Data

class Tetst_total(unittest.TestCase):

    def cancion(self):
        Data().comenzar("mod falso")

        print("Hola")

        self.assertEqual(0+1, 1)