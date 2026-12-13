"""Prueba de extremo a extremo: se simula a un jugador escribiendo en la consola."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from ahorcado.datos.repositorio_terminos import Termino
from ahorcado.logica.controlador_juego import ControladorJuego
from ahorcado.presentacion.interfaz_consola import InterfazConsola


class RepositorioFalso:
    def obtener_aleatorio(self):
        return Termino("SOL", "Estrella.")


def jugar(entradas):
    """Ejecuta el programa con las entradas dadas y devuelve todo lo que imprimió."""
    interfaz = InterfazConsola(ControladorJuego(RepositorioFalso()))
    salida = io.StringIO()
    with patch("builtins.input", side_effect=entradas), redirect_stdout(salida):
        interfaz.iniciar()
    return salida.getvalue()


class TestInterfaz(unittest.TestCase):
    def test_ganar_muestra_definicion_marcador_y_glosario(self):
        texto = jugar(["1", "s", "o", "l", "n", "2", "3"])
        self.assertIn("Adivinaste el término: SOL", texto)
        self.assertIn("Definición: Estrella.", texto)
        self.assertIn("Ganadas: 1 | Perdidas: 0", texto)
        self.assertIn("SOL: Estrella.", texto)

    def test_perder_revela_la_palabra(self):
        texto = jugar(["1", "a", "b", "c", "d", "e", "f", "n", "3"])
        self.assertIn("El término era: SOL", texto)

    def test_entradas_invalidas_no_descuentan_intentos(self):
        texto = jugar(["9", "1", "5", "ab", "s", "s", "o", "l", "n", "3"])
        self.assertIn("Opción no válida", texto)
        self.assertIn("Ingresa una sola letra", texto)
        self.assertIn("Esa letra ya la usaste", texto)
        self.assertNotIn("Se acabaron los intentos", texto)

    def test_reiniciar_juega_otra_partida(self):
        texto = jugar(["1", "s", "o", "l", "s", "s", "o", "l", "n", "2", "3"])
        self.assertIn("Ganadas: 2 | Perdidas: 0", texto)


if __name__ == "__main__":
    unittest.main()
