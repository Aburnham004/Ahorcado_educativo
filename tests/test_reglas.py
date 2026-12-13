import unittest

from ahorcado.datos.repositorio_terminos import Termino
from ahorcado.logica import reglas
from ahorcado.logica.partida import Partida
from ahorcado.logica.reglas import Estado

SOL = Termino("SOL", "Estrella alrededor de la que gira la Tierra.")
CASA = Termino("CASA", "Lugar donde vive una persona.")


class TestReglas(unittest.TestCase):
    def test_ocultar_palabra(self):
        self.assertEqual(reglas.ocultar_palabra("CASA", ()), "_ _ _ _")
        self.assertEqual(reglas.ocultar_palabra("CASA", ("A",)), "_ A _ A")

    def test_aplicar_letra_devuelve_partida_nueva_sin_cambiar_la_original(self):
        original = Partida(SOL)
        nueva = reglas.aplicar_letra(original, "s")
        self.assertEqual(original.letras_usadas, ())
        self.assertEqual(nueva.letras_usadas, ("S",))

    def test_aplicar_letras_con_reduce(self):
        partida = reglas.aplicar_letras(Partida(SOL), "SO")
        self.assertEqual(partida.letras_usadas, ("S", "O"))

    def test_calcular_fallos_cuenta_solo_las_letras_incorrectas(self):
        partida = reglas.aplicar_letras(Partida(CASA), "AZX")
        self.assertEqual(reglas.calcular_fallos(partida), 2)
        self.assertEqual(reglas.intentos_restantes(partida), 4)

    def test_estado_en_curso(self):
        self.assertIs(reglas.evaluar_estado(Partida(SOL)), Estado.EN_CURSO)

    def test_estado_ganada(self):
        partida = reglas.aplicar_letras(Partida(SOL), "SOL")
        self.assertIs(reglas.evaluar_estado(partida), Estado.GANADA)

    def test_estado_perdida(self):
        partida = reglas.aplicar_letras(Partida(SOL), "ABCDEF")
        self.assertIs(reglas.evaluar_estado(partida), Estado.PERDIDA)

    def test_es_acierto(self):
        partida = Partida(CASA)
        self.assertTrue(reglas.es_acierto(partida, "c"))
        self.assertFalse(reglas.es_acierto(partida, "z"))

    def test_contar_resultados(self):
        historial = ((SOL, Estado.GANADA), (CASA, Estado.PERDIDA), (CASA, Estado.GANADA))
        self.assertEqual(reglas.contar_resultados(historial), (2, 1))

    def test_glosario_solo_incluye_ganados_sin_repetir_y_ordenados(self):
        historial = ((SOL, Estado.GANADA), (CASA, Estado.PERDIDA), (SOL, Estado.GANADA))
        self.assertEqual(reglas.construir_glosario(historial), (SOL,))
        historial = ((SOL, Estado.GANADA), (CASA, Estado.GANADA))
        self.assertEqual(reglas.construir_glosario(historial), (CASA, SOL))


if __name__ == "__main__":
    unittest.main()
