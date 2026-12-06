"""Lee dos números reales, con coma decimal, y muestra su cociente con dos decimales y
coma decimal (apartados 5.3 a 5.5):
• Si un dato no es un número: «Error: escribe los números con cifras».
• Si el divisor es 0: «Error: el divisor no puede ser 0», capturando la excepción, sin if.
• El cociente se muestra en el else; el finally muestra «Operación terminada».
"""


texto1 = input("Inserte el dividendo: ")
texto2 = input("Inserte el divisor: ")

try:
    dividendo = float(texto1)
    divisor = float(texto2)
    resultado = dividendo / divisor

except ValueError:
    print("Error: escribe los números con cifras")

except ZeroDivisionError:
    print("Error: el divisor no puede ser 0")

else:
    print(resultado)

finally:
    print("Operación terminada")

# Modificación realizada en la rama prueba
