# El jugador debe elegir un numero para seleccionar entre 8 palabras de 5 letras
numero = int(input("Elige un numero del 1 al 8: "))

if numero == 1:
    palabra_secreta = "logia"
    l1 = "l"; l2 = "o"; l3 = "g"; l4 = "i"; l5 = "a"
elif numero == 2:
    palabra_secreta = "clave"
    l1 = "c"; l2 = "l"; l3 = "a"; l4 = "v"; l5 = "e"
elif numero == 3:
    palabra_secreta = "datos"
    l1 = "d"; l2 = "a"; l3 = "t"; l4 = "o"; l5 = "s"
elif numero == 4:
    palabra_secreta = "texto"
    l1 = "t"; l2 = "e"; l3 = "x"; l4 = "t"; l5 = "o"
elif numero == 5:
    palabra_secreta = "valor"
    l1 = "v"; l2 = "a"; l3 = "l"; l4 = "o"; l5 = "r"
elif numero == 6:
    palabra_secreta = "ciclo"
    l1 = "c"; l2 = "i"; l3 = "c"; l4 = "l"; l5 = "o"
elif numero == 7:
    palabra_secreta = "nodoa"
    l1 = "n"; l2 = "o"; l3 = "d"; l4 = "o"; l5 = "a"
else:
    palabra_secreta = "redes"
    l1 = "r"; l2 = "e"; l3 = "d"; l4 = "e"; l5 = "s"

intentos = 6
puntaje = 0

pos1 = "_"; pos2 = "_"; pos3 = "_"; pos4 = "_"; pos5 = "_"
p1_ad = False; p2_ad = False; p3_ad = False; p4_ad = False; p5_ad = False

print("=== JUEGO DEL AHORCADO ===")
print("Palabra secreta de 5 letras.")

while intentos > 0 and not (p1_ad and p2_ad and p3_ad and p4_ad and p5_ad):
    # Dibujo del ahorcado segun los intentos restantes
    print("\n  +---+")
    print("  |   |")
    if intentos == 6:
        print("      |"); print("      |"); print("      |"); print("      |")
    elif intentos == 5:
        print("  O   |"); print("      |"); print("      |"); print("      |")
    elif intentos == 4:
        print("  O   |"); print("  |   |"); print("      |"); print("      |")
    elif intentos == 3:
        print("  O   |"); print(" /|   |"); print("      |"); print("      |")
    elif intentos == 2:
        print("  O   |"); print(" /|\\  |"); print("      |"); print("      |")
    elif intentos == 1:
        print("  O   |"); print(" /|\\  |"); print(" /    |"); print("      |")
    else:
        print("  O   |"); print(" /|\\  |"); print(" / \\  |"); print("      |")
    print("=========")

    print("Palabra:", pos1, pos2, pos3, pos4, pos5)
    print("Intentos:", intentos, "| Puntaje:", puntaje)

    letra = input("Ingresa una letra minuscula (o 'salir' para terminar): ")

    if letra == "salir":
        print("Juego detenido por el usuario.")
        break

    letra_valida = (
        letra == "a" or letra == "b" or letra == "c" or letra == "d" or letra == "e" or
        letra == "f" or letra == "g" or letra == "h" or letra == "i" or letra == "j" or
        letra == "k" or letra == "l" or letra == "m" or letra == "n" or letra == "o" or
        letra == "p" or letra == "q" or letra == "r" or letra == "s" or letra == "t" or
        letra == "u" or letra == "v" or letra == "w" or letra == "x" or letra == "y" or
        letra == "z"
    )

    if not letra_valida:
        print("Entrada no valida. Intenta de nuevo.")
        continue

    acierto = False

    if letra == l1 and not p1_ad:
        p1_ad = True; pos1 = l1; puntaje = puntaje + 10; acierto = True
    if letra == l2 and not p2_ad:
        p2_ad = True; pos2 = l2; puntaje = puntaje + 10; acierto = True
    if letra == l3 and not p3_ad:
        p3_ad = True; pos3 = l3; puntaje = puntaje + 10; acierto = True
    if letra == l4 and not p4_ad:
        p4_ad = True; pos4 = l4; puntaje = puntaje + 10; acierto = True
    if letra == l5 and not p5_ad:
        p5_ad = True; pos5 = l5; puntaje = puntaje + 10; acierto = True

    # el jugador si selecciona la misma letra el sistema lo tomara como ya usado
    if acierto:
        print("Acierto: letra", letra, "encontrada.")
    elif (letra == l1 and p1_ad) or (letra == l2 and p2_ad) or (letra == l3 and p3_ad) or (letra == l4 and p4_ad) or (letra == l5 and p5_ad):
        print("Ya habias adivinado esa letra.")
    else:
        intentos = intentos - 1
        print("Fallo: la letra no esta en la palabra. Pierdes 1 intento.")

if p1_ad and p2_ad and p3_ad and p4_ad and p5_ad:
    print("\nGanaste! Palabra:", palabra_secreta, "| Puntaje final:", puntaje)
else:
    print("\n  +---+")
    print("  |   |")
    print("  O   |")
    print(" /|\\  |")
    print(" / \\  |")
    print("      |")
    print("=========")
    print("Perdiste. Palabra secreta:", palabra_secreta, "| Puntaje final:", puntaje)