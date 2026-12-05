"""suma de numeros hasta 0"""


#variables
contador = 0
total = 0
positivos = 0

numero = int(input("numero (0 para terminar): ")) # si el primer numero es 0, saldrá 0 en los 3 prints
#bucle while con centinela

while numero != 0:
    contador += 1   #cantidad de numeros introducidos
    total += numero     # total de la suma

    if numero > 0:
        positivos += 1

    numero = int(input("numero (0 para terminar): "))

#resultados
print(f"numeros leidos: {contador}")
print(f"suma: {total}")
print(f"positivos: {positivos}")

