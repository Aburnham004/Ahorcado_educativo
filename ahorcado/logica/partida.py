"""Capa de lógica: el estado de una partida.

La partida es un dato INMUTABLE (frozen): una vez creada no se modifica. Cuando
el jugador prueba una letra, las reglas devuelven una partida nueva.
"""
from dataclasses import dataclass

from ahorcado.datos.repositorio_terminos import Termino

MAX_INTENTOS = 6


@dataclass(frozen=True)
class Partida:
    termino: Termino
    letras_usadas: tuple = ()      # tupla en vez de lista, para que no se pueda modificar
    max_intentos: int = MAX_INTENTOS

    @property
    def palabra(self):
        return self.termino.palabra
