"""PIEDRA, PAPEL O TIJERA"""
import random
maximo = 3
minimo = 1


victoria_usuario = 0
victoria_maquina = 0
empates = 0



MENU = ("1. Piedra  "
        "2. Papel  "
        "3. Tijera")

opcion = ""
while victoria_usuario < 3 and victoria_maquina < 3:
    print(MENU)
    opcion = int(input("Opción del 1 al 3: "))

    num_maquina = random.randint(minimo, maximo)

    match opcion:
        case 1:
            if num_maquina == 1:
                print("Maquina saca piedra")
                print("Empate")
                empates += 1
            elif num_maquina == 2:
                print("Maquina saca papel")
                print("Gana maquina")
                victoria_maquina += 1
            else:
                print("Maquina saca tijera")
                print("Gana usuario")
                victoria_usuario += 1
            print("Marcador (usuario - máquina):", victoria_usuario, " - ", victoria_maquina )
        case 2:
            if opcion == num_maquina:
                print("Maquina saca papel")
                print("Empate")
                empates += 1
            elif num_maquina == 1:
                print("Maquina saca piedra")
                print("Gana usuario")
                victoria_usuario += 1
            else:
                print("Maquina saca tijera")
                print("Gana máquina")
                victoria_maquina += 1
            print("Marcador (usuario - máquina):", victoria_usuario, " - ", victoria_maquina)
        case 3:
            if opcion == num_maquina:
                print("Maquina saca tijera")
                print("Empate")
                empates += 1
            elif num_maquina == 1:
                print("Maquina saca piedra")
                print ("Gana máquina")
                victoria_maquina += 1
            else:
                print("Maquina saca papel")
                print("Gana usuario")
                victoria_usuario += 1
            print("Marcador (usuario - máquina):", victoria_usuario, " - ", victoria_maquina)
        case _:
            print("Opcion incorrecta, elige un numero del 1 al 3")

if victoria_usuario == 3:
    print("USUARIO GANA LA SERIE")
else:
    print("MÁQUINA GANA LA SERIE")
