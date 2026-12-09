# Programa principal - Proyecto Integrador: Juego del Ahorcado
from funciones_ahorcado import (
    mostrar_menu,
    jugar_partida,
    mostrar_estadisticas
)


def main():
    historial = []

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            ronda = jugar_partida()
            historial.append(ronda)
        elif opcion == "2":
            mostrar_estadisticas(historial)
        elif opcion == "3":
            mostrar_estadisticas(historial)
            print("Saliendo del programa...")
            break
        else:
            print("Opcion no valida. Elige 1, 2 o 3.")


if __name__ == "__main__":
    main()
