"""Parte A. Reescribe sin sentencias de salto bucle1.py, con lectura anticipada, y bucle2.py, con un while
controlado por su condición, de modo que se comporten igual (apartados 2.2 y 3.2) (ver página siguiente).
Parte B. Sin ejecutarlo, predice la salida de prediccion.py y escríbela como comentario. Después, ejecútalo y
explica las diferencias (apartado 3.3).
"""


#PARTE A. bucle1.py
"""Pide la contraseña hasta que se escribe la correcta."""

CLAVE = "python26"

intentos = 1
texto = input("Contraseña: ")
while texto != CLAVE:
    print("Contraseña incorrecta")
    texto = input("Contraseña: ")
    intentos += 1
print("Acceso concedido en el intento", intentos)


#PARTE A. bucle2.py
"""Muestra el menor divisor mayor que 1 de un número."""

numero = int(input("Número (mayor que 1): "))
divisor = 2

while numero % divisor != 0: divisor += 1
print("Menor divisor:", divisor)


#PARTE B. prediccion.py
"""Bucles con continue: predice la salida."""

# Bucle 1

for n in range(1, 8): # numeros 1,2,3,4,5,6,7
    if n % 2 == 0:    # si es par, vuelve al inicio
        continue
    print(n, end=" ") # se imprime: 2 4 6
print()

 # Bucle 2
total = 0
for n in range(1, 6): #numeros 1, 2, 3, 4, 5
    if n == 3:        # si el numero es 3, vuelve al principio
        continue
    total += n        # el total es la suma de todos menos el 3
print("Total:", total)

# Bucle 3:
consonantes = 0
for letra in "programa": # para letra en programa:
    if letra in "aeiou": # si tiene aeiou
        continue         # vuelve arriba
    consonantes += 1     # se suma una consonante
print("Consonantes:", consonantes) # al ejecutar da 5, que son las consonantes