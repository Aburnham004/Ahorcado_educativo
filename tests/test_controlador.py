import unittest

from ahorcado.datos.repositorio_terminos import Termino
from ahorcado.logica.controlador_juego import ControladorJuego
from ahorcado.logica.reglas import Estado
from ahorcado.logica.validador_letra import ResultadoValidacion


class RepositorioFalso:
    """Siempre entrega el mismo término para que las pruebas no dependan del azar."""

    def obtener_aleatorio(self):
        return Termino("SOL", "Estrella.")


class TestControlador(unittest.TestCase):
    def setUp(self):
        self.controlador = ControladorJuego(RepositorioFalso())
        self.controlador.iniciar_partida()

    def _jugar(self, letras):
        for letra in letras:
            self.controlador.procesar_letra(letra)

    def test_iniciar_partida(self):
        self.assertEqual(self.controlador.partida.palabra, "SOL")
        self.assertEqual(self.controlador.partida.letras_usadas, ())

    def test_letra_invalida_no_cambia_la_partida(self):
        resultado, acierto = self.controlador.procesar_letra("5")
        self.assertIs(resultado, ResultadoValidacion.NO_ES_LETRA)
        self.assertIsNone(acierto)
        self.assertEqual(self.controlador.partida.letras_usadas, ())

    def test_letra_repetida_no_descuenta_intentos(self):
        self._jugar("zz")
        self.assertEqual(self.controlador.partida.letras_usadas, ("Z",))

    def test_acierto_y_fallo(self):
        self.assertTrue(self.controlador.procesar_letra("s")[1])
        self.assertFalse(self.controlador.procesar_letra("z")[1])

    def test_marcador_con_victoria(self):
        self._jugar("SOL")
        self.assertIs(self.controlador.estado_partida(), Estado.GANADA)
        self.controlador.cerrar_partida()
        self.assertEqual(self.controlador.obtener_marcador(), (1, 0))

    def test_marcador_con_derrota(self):
        self._jugar("ABCDEF")
        self.controlador.cerrar_partida()
        self.assertEqual(self.controlador.obtener_marcador(), (0, 1))

    def test_cerrar_partida_en_curso_no_suma_nada(self):
        self.controlador.cerrar_partida()
        self.assertEqual(self.controlador.obtener_marcador(), (0, 0))

    def test_reiniciar_deja_partida_limpia_y_conserva_marcador(self):
        self._jugar("SOL")
        self.controlador.cerrar_partida()
        self.controlador.iniciar_partida()
        self.assertEqual(self.controlador.partida.letras_usadas, ())
        self.assertEqual(self.controlador.obtener_marcador(), (1, 0))

    def test_glosario_guarda_el_termino_ganado(self):
        self._jugar("SOL")
        self.controlador.cerrar_partida()
        self.assertEqual([t.palabra for t in self.controlador.obtener_glosario()], ["SOL"])


if __name__ == "__main__":
    unittest.main()
