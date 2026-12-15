"""Escribe un programa con dos partes:
Parte A. Lee n y suma los pares de 2 a n de dos formas: con while y un contador que avanza de 2 en 2, y con for
y range() con paso. Muestra ambos resultados.
Parte B. Lee un texto y cuenta sus vocales, en mayúsculas o minúsculas y con o sin tilde. Recórrelo con for y usa
in. Pista: puedes utilizar una constante con el contenido "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"."""

# Parte A
n = int(input("n: "))
suma1 = 0
contador = 2
while contador <= n:
    suma1 = suma1 + contador
    contador = contador + 2
print("Suma de los pares (while):", suma1)
suma2 = 0
for numero in range(2, n + 1, 2):
    suma2 = suma2 + numero
print("Suma de los pares (for):", suma2)


# Parte B
texto = input("Texto: ")
vocales = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"
contador = 0
for letra in texto:
    if letra in vocales:
        contador = contador + 1
print("Vocales:", contador)