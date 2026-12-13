"""Capa de lógica: validación de lo que escribe el jugador (CU04)."""
from enum import Enum


class ResultadoValidacion(Enum):
    VALIDA = "valida"
    NO_ES_LETRA = "no_es_letra"
    REPETIDA = "repetida"


def validar_letra(entrada, letras_usadas):
    """Comprueba que sea una sola letra (a-z) y que no se haya usado antes."""
    entrada = entrada.strip().upper()

    # Tiene que ser exactamente un carácter y una letra del alfabeto básico
    if len(entrada) != 1 or not (entrada.isascii() and entrada.isalpha()):
        return ResultadoValidacion.NO_ES_LETRA
    if entrada in letras_usadas:
        return ResultadoValidacion.REPETIDA
    return ResultadoValidacion.VALIDA
