# Modulo de funciones y estructuras de datos - Juego del Ahorcado (Proyecto Final)

BANCO_PALABRAS = {
    1: ("logia", "Grupo o sociedad con normas propias"),
    2: ("clave", "Codigo secreto o palabra de acceso"),
    3: ("datos", "Informacion procesada por un sistema"),
    4: ("texto", "Conjunto ordenado de caracteres"),
    5: ("valor", "Dato o magnitud asignada a una variable"),
    6: ("ciclo", "Estructura repetitiva en programacion"),
    7: ("nodoa", "Punto de conexion dentro de una red"),
    8: ("redes", "Interconexion de equipos informaticos")
}

ESTADOS_HORCA = (
    # 0 intentos
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
    # 1 intento
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    # 2 intentos
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    # 3 intentos
    "\n  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    # 4 intentos
    "\n  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    # 5 intentos
    "\n  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    # 6 intentos
    "\n  +---+\n  |   |\n      |\n      |\n      |\n      |\n========="
)


def mostrar_menu():
    """Muestra el menu principal y retorna la opcion elegida."""
    print("\n====================================")
    print("   JUEGO DEL AHORCADO - VERSION FINAL")
    print("====================================")
    print("1. Iniciar nueva partida")
    print("2. Ver estadisticas de la sesion")
    print("3. Salir del programa")
    return input("Selecciona una opcion (1-3): ").strip()


def seleccionar_palabra():
    """Solicita un numero del 1 al 8 y retorna (palabra_secreta, pista)."""
    while True:
        entrada = input("\nElige un numero del 1 al 8: ").strip()
        if entrada.isdigit():
            numero = int(entrada)
            if numero in BANCO_PALABRAS:
                return BANCO_PALABRAS[numero]
        print("Entrada no valida. Escribe un numero del 1 al 8.")


def dibujar_horca(intentos):
    """Muestra el dibujo de la horca segun los intentos restantes."""
    if 0 <= intentos < len(ESTADOS_HORCA):
        print(ESTADOS_HORCA[intentos])


def mostrar_estado(tablero, letras_usadas, intentos, puntaje, pista):
    """Muestra en pantalla el estado actual del juego."""
    dibujar_horca(intentos)
    print("Pista:", pista)
    print("Palabra:", " ".join(tablero))
    print("Letras usadas:", ", ".join(letras_usadas) if letras_usadas else "Ninguna")
    print(f"Intentos: {intentos} | Puntaje: {puntaje}")


def validar_letra(entrada):
    """Verifica que la entrada sea una sola letra minuscula de la 'a' a la 'z'."""
    abecedario = "abcdefghijklmnopqrstuvwxyz"
    return len(entrada) == 1 and entrada in abecedario


def evaluar_letra(letra, palabra_secreta, tablero, puntaje):
    """
    Actualiza el tablero si la letra coincide y suma 10 puntos por cada aparicion.
    Retorna (puntaje_actualizado, acierto).
    """
    acierto = False
    for i in range(len(palabra_secreta)):
        if palabra_secreta[i] == letra and tablero[i] == "_":
            tablero[i] = letra
            puntaje += 10
            acierto = True
    return puntaje, acierto


def jugar_partida():
    """Ejecuta una partida completa y retorna un diccionario con el resultado."""
    palabra_secreta, pista = seleccionar_palabra()
    intentos = 6
    puntaje = 0
    tablero = ["_"] * len(palabra_secreta)
    letras_usadas = []

    print("\n=== JUEGO DEL AHORCADO ===")
    print("Palabra secreta de 5 letras.")

    while intentos > 0 and "_" in tablero:
        mostrar_estado(tablero, letras_usadas, intentos, puntaje, pista)
        entrada = input("Ingresa una letra minuscula (o 'salir' para terminar): ").strip()

        if entrada == "salir":
            print("Juego detenido por el usuario.")
            return {"resultado": "Abandonada", "palabra": palabra_secreta, "puntaje": puntaje}

        if not validar_letra(entrada):
            print("Entrada no valida. Intenta de nuevo.")
            continue

        if entrada in letras_usadas:
            print("Ya habias adivinado esa letra.")
            continue

        letras_usadas.append(entrada)
        puntaje, acierto = evaluar_letra(entrada, palabra_secreta, tablero, puntaje)

        if acierto:
            print(f"Acierto: letra {entrada} encontrada.")
        else:
            intentos -= 1
            print("Fallo: la letra no esta en la palabra. Pierdes 1 intento.")

    if "_" not in tablero:
        print(f"\nGanaste! Palabra: {palabra_secreta} | Puntaje final: {puntaje}")
        return {"resultado": "Victoria", "palabra": palabra_secreta, "puntaje": puntaje}
    else:
        dibujar_horca(0)
        print(f"\nPerdiste. Palabra secreta: {palabra_secreta} | Puntaje final: {puntaje}")
        return {"resultado": "Derrota", "palabra": palabra_secreta, "puntaje": puntaje}


def mostrar_estadisticas(historial):
    """Muestra el resumen de las rondas jugadas durante la sesion."""
    print("\n=== RESUMEN DE PARTIDAS ===")
    if len(historial) == 0:
        print("Aun no se han jugado partidas.")
        return

    puntaje_total = 0
    victorias = 0
    for num, ronda in enumerate(historial, start=1):
        print(f"Partida {num}: {ronda['resultado']} | Palabra: {ronda['palabra']} | Puntaje: {ronda['puntaje']}")
        puntaje_total += ronda["puntaje"]
        if ronda["resultado"] == "Victoria":
            victorias += 1

    print(f"Total partidas: {len(historial)} | Victorias: {victorias} | Puntaje acumulado: {puntaje_total}")
