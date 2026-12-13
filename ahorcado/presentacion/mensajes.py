"""Capa de presentación: todos los textos que ve el jugador.

Tenerlos en un solo archivo permite cambiar un mensaje sin tocar la lógica.
"""
from ahorcado.logica.reglas import Estado
from ahorcado.logica.validador_letra import ResultadoValidacion

TITULO = "=== AHORCADO EDUCATIVO: VOCABULARIO TECNOLÓGICO ==="

MENU = """
1. Jugar
2. Ver marcador y glosario
3. Salir
"""

DESPEDIDA = "Gracias por jugar. ¡Sigue aprendiendo!"


def mensaje_error_validacion(resultado):
    if resultado is ResultadoValidacion.NO_ES_LETRA:
        return ">> Ingresa una sola letra (a-z), sin números ni símbolos."
    if resultado is ResultadoValidacion.REPETIDA:
        return ">> Esa letra ya la usaste, prueba con otra."
    return ""


def mensaje_jugada(acierto):
    if acierto:
        return ">> ¡Bien! Esa letra está en la palabra."
    return ">> Esa letra no está en la palabra."


def mensaje_final(partida, estado):
    """CU06 y CU10: resultado de la partida junto con la definición del término."""
    if estado is Estado.GANADA:
        titulo = f"¡Felicidades! Adivinaste el término: {partida.palabra}"
    else:
        titulo = f"Se acabaron los intentos. El término era: {partida.palabra}"
    return f"{titulo}\nDefinición: {partida.termino.definicion}"


def texto_marcador(victorias, derrotas):
    total = victorias + derrotas
    return f"Partidas jugadas: {total} | Ganadas: {victorias} | Perdidas: {derrotas}"


def texto_glosario(glosario):
    """Lista de los términos aprendidos en la sesión."""
    if not glosario:
        return "Glosario: todavía no has adivinado ningún término."
    lineas = map(lambda termino: f"  - {termino.palabra}: {termino.definicion}", glosario)
    return "Glosario de términos aprendidos:\n" + "\n".join(lineas)
