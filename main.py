"""
Piedra, Papel o Tijera
Juego por consola contra la computadora.
"""

import random

# Opciones válidas del juego
OPCIONES = ["piedra", "papel", "tijera"]


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n=== PIEDRA, PAPEL O TIJERA ===")
    print("1. Jugar una ronda")
    print("2. Ver marcador")
    print("3. Salir")


def pedir_jugada():
    """Pide la jugada al usuario hasta que escriba una válida."""
    while True:  # Bucle: se repite hasta que la entrada sea correcta
        jugada = input("Elige piedra, papel o tijera: ").strip().lower()
        if jugada in OPCIONES:
            return jugada
        print("Opción no válida. Intenta de nuevo.")


def jugada_computadora():
    """La computadora elige al azar."""
    return random.choice(OPCIONES)


def determinar_ganador(jugador, computadora):
    """
    Compara las jugadas y devuelve:
    'jugador', 'computadora' o 'empate'.
    """
    if jugador == computadora:
        return "empate"
    # Condiciones en las que gana el jugador
    elif (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        return "jugador"
    else:
        return "computadora"


def jugar_ronda(marcador):
    """Juega una ronda y actualiza el marcador."""
    jugador = pedir_jugada()
    computadora = jugada_computadora()

    print(f"\nTú elegiste: {jugador}")
    print(f"La computadora eligió: {computadora}")

    resultado = determinar_ganador(jugador, computadora)

    if resultado == "empate":
        print("¡Empate!")
    elif resultado == "jugador":
        print("¡Ganaste esta ronda!")
    else:
        print("Perdiste esta ronda.")

    marcador[resultado] += 1


def mostrar_marcador(marcador):
    """Muestra las victorias de cada lado."""
    print("\n--- MARCADOR ---")
    print(f"Jugador: {marcador['jugador']}")
    print(f"Computadora: {marcador['computadora']}")
    print(f"Empates: {marcador['empate']}")


def main():
    """Función principal: ciclo del menú."""
    marcador = {"jugador": 0, "computadora": 0, "empate": 0}

    while True:  # Bucle principal del programa
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            jugar_ronda(marcador)
        elif opcion == "2":
            mostrar_marcador(marcador)
        elif opcion == "3":
            print("¡Gracias por jugar!")
            break  # Sale del bucle y termina el programa
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
