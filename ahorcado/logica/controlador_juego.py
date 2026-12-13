"""Capa de lógica: coordina el flujo entre la interfaz, las reglas y los datos."""
from ahorcado.logica import reglas
from ahorcado.logica.partida import Partida
from ahorcado.logica.validador_letra import ResultadoValidacion, validar_letra


class ControladorJuego:
    def __init__(self, repositorio):
        self._repositorio = repositorio
        self.partida = None
        # Historial inmutable: cada partida terminada agrega un par (termino, estado)
        self._historial = ()

    def iniciar_partida(self):
        """CU01 (incluye CU02). También sirve para CU08: reiniciar es crear otra partida."""
        termino = self._repositorio.obtener_aleatorio()
        self.partida = Partida(termino)
        return self.partida

    def procesar_letra(self, entrada):
        """CU03 (incluye CU04). Devuelve (resultado_validacion, acierto).

        'acierto' es None si la entrada no era válida; en ese caso no se cambia nada.
        """
        resultado = validar_letra(entrada, self.partida.letras_usadas)
        if resultado is not ResultadoValidacion.VALIDA:
            return resultado, None

        letra = entrada.strip().upper()
        # La partida es inmutable: se reemplaza por la versión nueva que devuelve la regla
        self.partida = reglas.aplicar_letra(self.partida, letra)
        return resultado, reglas.es_acierto(self.partida, letra)

    def estado_partida(self):
        return reglas.evaluar_estado(self.partida)

    def cerrar_partida(self):
        """Guarda el resultado en el historial. Se llama una sola vez por partida terminada."""
        estado = self.estado_partida()
        if estado is not reglas.Estado.EN_CURSO:
            self._historial = self._historial + ((self.partida.termino, estado),)

    def obtener_marcador(self):
        return reglas.contar_resultados(self._historial)

    def obtener_glosario(self):
        return reglas.construir_glosario(self._historial)
