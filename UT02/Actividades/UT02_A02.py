"""Lee la edad y el día de la semana (1, lunes, a 7, domingo) y muestra el precio con dos decimales
y coma decimal:
• Precio general: 9 €. Precio reducido: menores de 12 años y mayores de 64: 6 €.
• Sábado y domingo: suplemento de 1 € en el precio general.
• Miércoles, día del espectador: 25 % de descuento en todas las entradas.
• Edad negativa o día fuera de 1 a 7: «Datos no válidos».
• Precios, suplemento y descuento, en constantes. Comprueba: 70 años un miércoles, 4,50 €."""

PRECIO_GENERAL = 9
PRECIO_REDUCIDO = 6
SUPLEMENTO = 1
DESCUENTO = 0.25

edad = int(input("Edad: "))
dia_semana = int(input("Dia de semana: "))

#si la edad es menor a 0 o el dia de la semana es menor a uno o mayor que 7, no es válido
if edad < 0 or dia_semana <1 or dia_semana > 7:
    print("Datos no validos.")

#si no,
else:
    if edad < 12 or edad > 64:
        precio = PRECIO_REDUCIDO # si la edad es menor a 12 o mayor a 64, precio reducido
    else:
        precio = PRECIO_GENERAL #si no, precio general

    if dia_semana == 6 or dia_semana == 7: # si el dia de la semana es 6 o 7...
        if precio == PRECIO_GENERAL: # el precio pasa a ser general...
            precio = precio + SUPLEMENTO # y el precio despues pasa a precio + suplemento

    if dia_semana == 3: # si el dia de la semana es 3...
        precio = precio * (1 - DESCUENTO) # es el precio multiplicado por el descuento

    print(f"Precio:{precio:.2f}".replace(".", ",") + "€")