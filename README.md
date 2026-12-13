# Ahorcado educativo: vocabulario tecnológico

**Proyecto integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas


## Objetivo del sistema

Desarrollar una aplicación de consola, basada en el Juego del Ahorcado, que sirva como herramienta educativa para practicar vocabulario tecnológico básico. Al terminar cada partida el programa muestra la definición del término, de modo que el juego ayuda a reducir la brecha de conocimiento digital sin necesitar internet, cuentas de usuario ni equipos potentes.

## Descripción de funcionalidades

- **Menú principal:** jugar, ver marcador y glosario, o salir.
- **Banco de 30 términos tecnológicos**, cada uno con su definición (`data/terminos.txt`).
- **Validación de entradas:** solo se acepta una letra (a-z) que no se haya usado antes; una entrada inválida no gasta intentos.
- **Dibujo del ahorcado en ASCII** que avanza con cada fallo (máximo 6).
- **Detección de victoria y derrota**, con la definición del término al terminar la partida.
- **Reinicio de partida** sin cerrar el programa.
- **Marcador** de partidas ganadas y perdidas.
- **Glosario de la sesión** con los términos que el jugador adivinó.

## Cómo ejecutar

Requisitos: Python 3.10 o superior (no se necesita instalar librerías).

```bash
git clone https://github.com/Aburnham004/ahorcado-educativo.git
cd ahorcado-educativo
python main.py
```

## Estructura del proyecto

```
ahorcado-educativo/
├── main.py                           # Punto de entrada
├── data/terminos.txt                 # Términos y definiciones
├── ahorcado/
│   ├── datos/                        # Capa de datos
│   │   └── repositorio_terminos.py
│   ├── logica/                       # Capa de lógica de negocio
│   │   ├── partida.py                # Estado de la partida (inmutable)
│   │   ├── reglas.py                 # Funciones puras del juego
│   │   ├── validador_letra.py
│   │   └── controlador_juego.py
│   └── presentacion/                 # Capa de presentación
│       ├── dibujo_ahorcado.py
│       ├── mensajes.py
│       └── interfaz_consola.py
├── tests/                            # Pruebas unitarias
└── docs/diagramas/                   # Diagramas de diseño
```

## Diagramas

### Casos de uso
![Casos de uso](docs/diagramas/01_casos_de_uso.png)

### Diagrama de flujo de una partida
![Diagrama de flujo](docs/diagramas/02_diagrama_de_flujo.png)

### Arquitectura por capas
![Arquitectura](docs/diagramas/03_arquitectura_capas.png)

## Relación entre los diagramas y el código

| Caso de uso / bloque del flujo | Implementación |
|---|---|
| CU01 Iniciar partida | `ControladorJuego.iniciar_partida()` |
| CU02 Seleccionar término secreto | `RepositorioTerminos.obtener_aleatorio()` |
| CU03 Adivinar letra | `ControladorJuego.procesar_letra()` |
| CU04 Validar letra (¿válida y no repetida?) | `validar_letra()` en `validador_letra.py` |
| CU05 Actualizar estado (¿está en la palabra?) | `aplicar_letra()` y `es_acierto()` en `reglas.py` |
| CU06 Finalizar partida (¿completa o intentos = 0?) | `evaluar_estado()` en `reglas.py` |
| CU07 Consultar letras usadas e intentos | `InterfazConsola.mostrar_estado()` |
| CU08 Reiniciar partida | `InterfazConsola.jugar_varias_partidas()` |
| CU09 Salir del juego | Opción 3 de `InterfazConsola.iniciar()` |
| CU10 Mostrar definición del término | `mensajes.mensaje_final()` |
| CU11 Ver marcador y glosario | `obtener_marcador()` y `obtener_glosario()` |



## Programación funcional

- **Funciones puras:** `ocultar_palabra`, `calcular_fallos`, `evaluar_estado`, etc. no modifican nada fuera de ellas.
- **Estado inmutable:** `Partida` es un `dataclass(frozen=True)`; `aplicar_letra` devuelve una partida nueva en vez de cambiar la anterior.
- **Funciones de orden superior:** `map` (ocultar la palabra, armar el glosario), `filter` con `lambda` (letras falladas, términos ganados) y `reduce` (aplicar varias letras seguidas).
- **Historial inmutable:** el marcador y el glosario se calculan a partir de una tupla de resultados, sin contadores que se modifiquen.


## Impacto en la sociedad

Entender el vocabulario básico de la informática es el primer paso para usar la tecnología con criterio, protegerse en línea y aprovechar sus oportunidades. Este proyecto propone una herramienta pequeña, gratuita y sin conexión que acerca ese vocabulario a quien está empezando. La reflexión completa está en el documento del proyecto.
