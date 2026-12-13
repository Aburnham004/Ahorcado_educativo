import os
import tempfile
import unittest

from ahorcado.datos.repositorio_terminos import RepositorioTerminos, Termino


class TestRepositorio(unittest.TestCase):
    def _archivo(self, contenido):
        archivo = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8")
        archivo.write(contenido)
        archivo.close()
        self.addCleanup(os.remove, archivo.name)
        return archivo.name

    def test_carga_palabra_y_definicion(self):
        repo = RepositorioTerminos(self._archivo("casa|Lugar donde se vive.\n"))
        repo.cargar()
        self.assertEqual(repo.obtener_aleatorio(), Termino("CASA", "Lugar donde se vive."))

    def test_ignora_comentarios_y_lineas_vacias(self):
        repo = RepositorioTerminos(self._archivo("# comentario\n\nSOL|Estrella.\n"))
        repo.cargar()
        self.assertEqual(repo.cantidad(), 1)

    def test_formato_invalido(self):
        with self.assertRaises(ValueError):
            RepositorioTerminos(self._archivo("SOLSINDEFINICION\n")).cargar()

    def test_archivo_inexistente(self):
        with self.assertRaises(FileNotFoundError):
            RepositorioTerminos("no_existe.txt").cargar()

    def test_archivo_vacio(self):
        with self.assertRaises(ValueError):
            RepositorioTerminos(self._archivo("# solo comentarios\n")).cargar()

    def test_el_archivo_real_tiene_30_terminos(self):
        ruta = os.path.join(os.path.dirname(__file__), "..", "data", "terminos.txt")
        repo = RepositorioTerminos(ruta)
        repo.cargar()
        self.assertEqual(repo.cantidad(), 30)


if __name__ == "__main__":
    unittest.main()
