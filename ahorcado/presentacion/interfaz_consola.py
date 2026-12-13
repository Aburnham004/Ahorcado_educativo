"""Capa de presentación: entrada y salida por consola."""
from ahorcado.logica import reglas
from ahorcado.presentacion import mensajes
from ahorcado.presentacion.dibujo_ahorcado import dibujar


class InterfazConsola:
    def __init__(self, controlador):
        self._controlador = controlador

    def mostrar_estado(self, partida):
        """CU07: dibujo, palabra oculta, letras usadas e intentos restantes."""
        print(dibujar(reglas.calcular_fallos(partida)))
        print(f"\nPalabra: {reglas.palabra_oculta(partida)}")
        usadas = ", ".join(partida.letras_usadas) or "-"
        print(f"Letras usadas: {usadas}")
        print(f"Intentos restantes: {reglas.intentos_restantes(partida)}\n")

    def pedir_opcion_menu(self):
        """Repite la pregunta hasta que el jugador escriba 1, 2 o 3."""
        opcion = input("Elige una opción: ").strip()
        while opcion not in ("1", "2", "3"):
            print(">> Opción no válida, escribe 1, 2 o 3.")
            opcion = input("Elige una opción: ").strip()
        return opcion

    def preguntar_jugar_de_nuevo(self):
        """True si quiere otra partida, False si quiere volver al menú."""
        while True:
            respuesta = input("¿Quieres jugar otra vez? (s/n): ").strip().lower()
            if respuesta in ("s", "si", "sí"):
                return True
            if respuesta in ("n", "no"):
                return False
            print(">> Responde con s o n.")

    def jugar_partida(self):
        """Una partida completa. Cada vuelta del while es un turno."""
        self._controlador.iniciar_partida()

        while self._controlador.estado_partida() is reglas.Estado.EN_CURSO:
            # La partida es inmutable y cambia en cada turno, por eso se vuelve a pedir
            partida = self._controlador.partida
            self.mostrar_estado(partida)

            entrada = input("Ingresa una letra: ")
            resultado, acierto = self._controlador.procesar_letra(entrada)

            if acierto is None:
                # La entrada no pasó la validación: no se gasta ningún intento
                print(mensajes.mensaje_error_validacion(resultado))
            else:
                print(mensajes.mensaje_jugada(acierto))

        # Al salir del while la partida ya terminó (ganó o perdió)
        partida = self._controlador.partida
        self.mostrar_estado(partida)
        print(mensajes.mensaje_final(partida, self._controlador.estado_partida()))
        self._controlador.cerrar_partida()

    def jugar_varias_partidas(self):
        """CU08: mientras el jugador quiera, se empieza una partida nueva."""
        quiere_jugar = True
        while quiere_jugar:
            self.jugar_partida()
            quiere_jugar = self.preguntar_jugar_de_nuevo()

    def mostrar_marcador_y_glosario(self):
        """CU11: resultados de la sesión y términos que se han aprendido."""
        victorias, derrotas = self._controlador.obtener_marcador()
        print(mensajes.texto_marcador(victorias, derrotas))
        print(mensajes.texto_glosario(self._controlador.obtener_glosario()))

    def iniciar(self):
        """Menú principal. CU09: la opción 3 rompe el ciclo y cierra el juego."""
        print(mensajes.TITULO)
        while True:
            print(mensajes.MENU)
            opcion = self.pedir_opcion_menu()

            if opcion == "1":
                self.jugar_varias_partidas()
            elif opcion == "2":
                self.mostrar_marcador_y_glosario()
            else:
                print(mensajes.DESPEDIDA)
                break
