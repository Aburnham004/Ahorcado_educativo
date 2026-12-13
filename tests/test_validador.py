import unittest

from ahorcado.logica.validador_letra import ResultadoValidacion, validar_letra


class TestValidador(unittest.TestCase):
    def test_letra_valida(self):
        self.assertIs(validar_letra("a", ()), ResultadoValidacion.VALIDA)

    def test_numero_no_es_letra(self):
        self.assertIs(validar_letra("5", ()), ResultadoValidacion.NO_ES_LETRA)

    def test_simbolo_no_es_letra(self):
        self.assertIs(validar_letra("#", ()), ResultadoValidacion.NO_ES_LETRA)

    def test_varias_letras_no_valido(self):
        self.assertIs(validar_letra("ab", ()), ResultadoValidacion.NO_ES_LETRA)

    def test_vacio_no_valido(self):
        self.assertIs(validar_letra("", ()), ResultadoValidacion.NO_ES_LETRA)

    def test_letra_repetida(self):
        self.assertIs(validar_letra("a", ("A",)), ResultadoValidacion.REPETIDA)


if __name__ == "__main__":
    unittest.main()
