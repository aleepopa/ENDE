"""Escribe un programa con bucles anidados (ejemplo de ejecución en página siguiente):
Parte A. Lee la altura y dibuja un triángulo de asteriscos. Cada asterisco se escribe con print("*", end="") en
el bucle interno, sin multiplicar cadenas.
Parte B. Muestra las tablas de multiplicar del 1 al 10, una detrás de otra, cada una con su título y separada por
una línea en blanco, con los números alineados."""

# PARTE A: Triángulo de asteriscos

altura = int(input("Introduce la altura del triángulo: "))

for fila in range(1, altura + 1):
    for _ in range(fila):
        print("*", end="")
    print()

# PARTE B: Tablas de multiplicar del 1 al 10

for tabla in range(1, 11):
    print("TABLA DEL", tabla)

    for numero in range(1, 11):
        resultado = tabla * numero
        print(f"{tabla:2} x {numero:2} = {resultado:3}")

    print()