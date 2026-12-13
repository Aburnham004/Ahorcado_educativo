import unittest
from dataclasses import FrozenInstanceError

from ahorcado.datos.repositorio_terminos import Termino
from ahorcado.logica.partida import MAX_INTENTOS, Partida


class TestPartida(unittest.TestCase):
    def setUp(self):
        self.partida = Partida(Termino("SOL", "Estrella."))

    def test_valores_iniciales(self):
        self.assertEqual(self.partida.palabra, "SOL")
        self.assertEqual(self.partida.letras_usadas, ())
        self.assertEqual(self.partida.max_intentos, MAX_INTENTOS)

    def test_la_partida_es_inmutable(self):
        with self.assertRaises(FrozenInstanceError):
            self.partida.letras_usadas = ("A",)


if __name__ == "__main__":
    unittest.main()
