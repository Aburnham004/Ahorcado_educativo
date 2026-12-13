"""Capa de lógica: reglas del juego como FUNCIONES PURAS.

Una función pura solo depende de sus parámetros y no modifica nada fuera de
ella: con los mismos datos siempre devuelve el mismo resultado. Por eso son
fáciles de probar y no dependen de la consola ni del archivo de palabras.
"""
from dataclasses import replace
from enum import Enum
from functools import reduce


class Estado(Enum):
    EN_CURSO = "en curso"
    GANADA = "ganada"
    PERDIDA = "perdida"


def ocultar_palabra(palabra, letras_usadas):
    """Cambia por guiones las letras que todavía no se han descubierto."""
    return " ".join(map(lambda letra: letra if letra in letras_usadas else "_", palabra))


def palabra_oculta(partida):
    return ocultar_palabra(partida.palabra, partida.letras_usadas)


def letras_falladas(partida):
    """Letras usadas que NO están en la palabra (se filtran con lambda)."""
    return tuple(filter(lambda letra: letra not in partida.palabra, partida.letras_usadas))


def calcular_fallos(partida):
    return len(letras_falladas(partida))


def intentos_restantes(partida):
    return partida.max_intentos - calcular_fallos(partida)


def palabra_completa(partida):
    return all(letra in partida.letras_usadas for letra in partida.palabra)


def evaluar_estado(partida):
    """CU06: decide si la partida sigue, se ganó o se perdió."""
    if palabra_completa(partida):
        return Estado.GANADA
    if intentos_restantes(partida) <= 0:
        return Estado.PERDIDA
    return Estado.EN_CURSO


def es_acierto(partida, letra):
    return letra.upper() in partida.palabra


def aplicar_letra(partida, letra):
    """CU05: devuelve una partida NUEVA con la letra agregada (la original no cambia)."""
    return replace(partida, letras_usadas=partida.letras_usadas + (letra.upper(),))


def aplicar_letras(partida, letras):
    """Aplica varias letras seguidas. reduce va pasando la partida de una letra a la siguiente."""
    return reduce(aplicar_letra, letras, partida)


# --- Marcador y glosario ------------------------------------------------------
# El historial es una tupla de pares (termino, estado), uno por cada partida terminada.

def contar_resultados(historial):
    """Devuelve (victorias, derrotas) recorriendo el historial."""
    victorias = sum(1 for _, estado in historial if estado is Estado.GANADA)
    derrotas = sum(1 for _, estado in historial if estado is Estado.PERDIDA)
    return victorias, derrotas


def construir_glosario(historial):
    """Términos que el jugador adivinó, sin repetir y ordenados alfabéticamente."""
    ganados = filter(lambda par: par[1] is Estado.GANADA, historial)
    terminos = map(lambda par: par[0], ganados)
    return tuple(sorted(set(terminos), key=lambda termino: termino.palabra))
