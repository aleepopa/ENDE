"""Numeros primos y suma de dígitos"""

#PARTE A. Lee n y muestra en una línea los primos de 2 a n: un bucle externo recorre los números y,
# para cada uno, se comprueba si es primo como en E4.3.


n = int(input("Primos hasta: "))

for num in range(2, n + 1):
    primo = True

    for divisor in range(2, num):
        if n % 2 == 0:
            primo = False

    if primo:
        print(num, end=" ")

print()


#PARTE B. Lee un entero positivo y muestra cuántas cifras tiene y cuánto suman, con % y //.

numero = int(input("Número entero positivo: "))

original = numero
cifras = 0
suma = 0

while numero > 0:
    cifra = numero % 10
    suma = suma + cifra
    cifras = cifras + 1
    numero = numero // 10

print(original, "tiene", cifras, "cifras, que suman", suma)