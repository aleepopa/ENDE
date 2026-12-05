"""Escribe un programa que lea tres números enteros:
Parte A. Muestra el mayor de los tres sin usar max(). Si hay empates, basta con mostrar el valor mayor.
Parte B. Indica si ese número es par o impar y, además, si es múltiplo de 5."""


primer_numero = int(input("Primer número: "))
segundo_numero = int(input("Segundo número: "))
tercer_numero = int(input("Tercer número: "))

#comparación números
if primer_numero > segundo_numero and primer_numero > tercer_numero:
    print("El mayor es: ", primer_numero)
    numero_mayor = primer_numero
elif segundo_numero > primer_numero and segundo_numero > tercer_numero:
    print("El mayor es: ", segundo_numero)
    numero_mayor = segundo_numero
else:
    print("El mayor es: ", tercer_numero)
    numero_mayor = tercer_numero

#comprobación pares e impares
if numero_mayor % 2 == 0: print (numero_mayor, "es par.")
else: print (numero_mayor, "es impar.")

#comprobación de si es múltiplo
if numero_mayor % 5 == 0: print (numero_mayor, "es múltiplo de 5.")
else: print (numero_mayor, "no es múltiplo de 5.")

