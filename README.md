# Piedra, Papel o Tijera

Juego de piedra, papel o tijera por consola, donde el usuario juega contra la computadora. Proyecto desarrollado en Python para la actividad de análisis e implementación de software.

## Funcionalidades

- Menú principal con opciones para jugar, ver el marcador y salir.
- Validación de la jugada del usuario (solo acepta piedra, papel o tijera).
- La computadora elige su jugada al azar.
- Determina el ganador de cada ronda (jugador, computadora o empate).
- Marcador que lleva la cuenta de victorias, derrotas y empates.

## Herramientas utilizadas

- **Lenguaje:** Python 3
- **IDE:** Visual Studio Code
- **Control de versiones:** Git y GitHub
- **Diagramas de flujo:** diagrams.net / Graphviz

## Cómo ejecutarlo

1. Instalar Python 3 desde [python.org](https://www.python.org).
2. Clonar el repositorio o descargar `main.py`.
3. Abrir una terminal en la carpeta del proyecto y ejecutar:

```bash
python main.py
```

## Diagramas de flujo

### Flujo principal del programa
![Diagrama 1](diagrama1_flujo_principal.png)

### Una ronda de juego
![Diagrama 2](diagrama2_ronda.png)

## Estructura del proyecto

```
piedra-papel-tijera/
├── main.py                        # Código del juego
├── diagrama1_flujo_principal.png  # Diagrama del menú principal
├── diagrama2_ronda.png            # Diagrama de una ronda
├── README.md
└── .gitignore
```

## Conceptos aplicados

- **Condicionales** (`if / elif / else`) para validar entradas y decidir el ganador.
- **Bucles** (`while`) para el menú principal y para repetir la petición de una jugada válida.
- **Funciones** para organizar el código en partes claras.
- **Comentarios** en las secciones más importantes.

## Autor

Josué Aguilera
