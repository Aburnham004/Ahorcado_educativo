"""Capa de presentación: dibujo ASCII del ahorcado según el número de fallos."""

ETAPAS = (
    r"""
   +---+
   |   |
       |
       |
       |
       |
=========""",
    r"""
   +---+
   |   |
   O   |
       |
       |
       |
=========""",
    r"""
   +---+
   |   |
   O   |
   |   |
       |
       |
=========""",
    r"""
   +---+
   |   |
   O   |
  /|   |
       |
       |
=========""",
    r"""
   +---+
   |   |
   O   |
  /|\  |
       |
       |
=========""",
    r"""
   +---+
   |   |
   O   |
  /|\  |
  /    |
       |
=========""",
    r"""
   +---+
   |   |
   O   |
  /|\  |
  / \  |
       |
=========""",
)


def dibujar(fallos):
    """Devuelve el dibujo que corresponde a 'fallos' (de 0 a 6)."""
    return ETAPAS[max(0, min(fallos, len(ETAPAS) - 1))]
