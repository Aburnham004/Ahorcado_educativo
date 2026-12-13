"""Punto de entrada del Ahorcado educativo (consola)."""
from pathlib import Path

from ahorcado.datos.repositorio_terminos import RepositorioTerminos
from ahorcado.logica.controlador_juego import ControladorJuego
from ahorcado.presentacion.interfaz_consola import InterfazConsola

RUTA_TERMINOS = Path(__file__).parent / "data" / "terminos.txt"


def main():
    repositorio = RepositorioTerminos(RUTA_TERMINOS)
    try:
        repositorio.cargar()
    except (FileNotFoundError, ValueError) as error:
        print(f"No se pudo iniciar el juego: {error}")
        return

    controlador = ControladorJuego(repositorio)
    interfaz = InterfazConsola(controlador)
    try:
        interfaz.iniciar()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o fin de la entrada: se cierra sin mostrar errores largos
        print("\nJuego cerrado.")


if __name__ == "__main__":
    main()
