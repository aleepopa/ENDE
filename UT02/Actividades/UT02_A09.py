"""Menú de conversión de unidades"""

MENU = ("1. Kilómetros a millas "
        "\n2. Milas a kilómetros "
        "\n3. ºC a ºF "
        "\n4. ºF a ºC "
        "\n0. Salir")

kilometro_millas = 0.621371 #millas
millas_kilometro = 1.60934  #kilometros

opcion = ""
while opcion != "0":
    print(MENU)
    opcion = input("Opción: ")
    match opcion:
        case "1":
            print("Pasar de km a millas")
            kilometro_millas = float(input("kilómetros: "))
            print(str(kilometro_millas).replace(".", ","), "km",
                  " = ", str(round(kilometro_millas / millas_kilometro , 2)).replace(".", ","), "millas")

        case "2":
            print("Pasar de millas a km")
            millas_kilometro = float(input("millas: "))
            print(str(millas_kilometro).replace(".", ","), "millas",
                  " = ", str(round(millas_kilometro / kilometro_millas, 2)).replace(".", ","), "km")

        case "3":
            print("Pasar de grados Celsius a Fahrenheit")
            celsius_a_fahrenheit = float(input("Grados Celsius: "))
            print(str(celsius_a_fahrenheit).replace(".", ","), "ºC",
                " = ", str(round(celsius_a_fahrenheit * 9 / 5 + 32)).replace(".", ",") , "ºF")

        case "4":
            print("Pasar de grados Fahrenheit a Celsius")
            fahrenheit_a_celsius = float(input("Grados Fahrenheit: "))
            print(str(fahrenheit_a_celsius).replace(".", ","), "ºC",
                  " = ", str(round((fahrenheit_a_celsius -32) * 5 / 9)).replace(".", ","), "ºF")
        case "0":
            print("Salir")

        case _:
            print("Opción no válida.")
