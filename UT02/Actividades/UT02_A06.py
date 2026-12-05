"""Adivina el número"""

import random
MINIMO = 1
MAXIMO = 100
MAX_INTENTOS = 7

num = random.randint(MINIMO, MAXIMO)
num_intentos = 1
num_usuario = 0 # numero introducido por el user

print ("He pensado un número del 1 al 100")

while num_usuario != num or num_intentos > MAX_INTENTOS:
    num_usuario = int(input(f"Intento {num_intentos}: "))
    if num_usuario < num:
        print("es mayor")

    elif num_usuario > num:
        print("es menor")

    num_intentos += 1

if num_usuario == num:
    print(f"has acertado el numero {num} en el {num_intentos} intento")
else:
    print(f"no has acertado, el numero era {num}")
