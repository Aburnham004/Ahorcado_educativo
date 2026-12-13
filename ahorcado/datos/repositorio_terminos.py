"""Capa de datos: lee los términos del archivo y entrega uno al azar."""
import random
from pathlib import Path
from typing import NamedTuple


class Termino(NamedTuple):
    """Un término del banco: la palabra a adivinar y su definición."""
    palabra: str
    definicion: str


class RepositorioTerminos:
    """Carga el archivo terminos.txt (formato PALABRA|definición, una por línea)."""

    def __init__(self, ruta_archivo):
        self._ruta = Path(ruta_archivo)
        self._terminos = ()

    def cargar(self):
        """Lee el archivo y guarda los términos en memoria."""
        if not self._ruta.exists():
            raise FileNotFoundError(f"No se encontró el banco de términos: {self._ruta}")

        terminos = []
        with open(self._ruta, encoding="utf-8") as archivo:
            for numero, linea in enumerate(archivo, start=1):
                linea = linea.strip()
                # Se saltan las líneas vacías y los comentarios
                if not linea or linea.startswith("#"):
                    continue
                if "|" not in linea:
                    raise ValueError(f"Línea {numero} con formato inválido (falta '|'): {linea}")
                palabra, definicion = linea.split("|", 1)
                terminos.append(Termino(palabra.strip().upper(), definicion.strip()))

        if not terminos:
            raise ValueError("El banco de términos está vacío.")
        self._terminos = tuple(terminos)

    def cantidad(self):
        return len(self._terminos)

    def obtener_aleatorio(self):
        """CU02: devuelve un término al azar (carga el archivo si hace falta)."""
        if not self._terminos:
            self.cargar()
        return random.choice(self._terminos)
