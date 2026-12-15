"""Documenta el menú de UT02_A09, en la versión corregida en UT02_A17 (apartados 9.1 a 9.3):
• Cadena de documentación del módulo según PEP 257: resumen, conversiones, uso y equivalencias.
• Comentarios: quita los redundantes y explica la condición del bucle, la validación y las fórmulas.
• Bloque principal dentro de if __name__ == "__main__":; comprueba la documentación con help().
• README.md con descripción, requisitos, uso en Windows y Linux, tabla de opciones, ejemplo y autoría."""


"""Menú de conversión de unidades.

Permite convertir kilómetros a millas, millas a kilómetros,
grados Celsius a Fahrenheit y grados Fahrenheit a Celsius.

Uso:
    Ejecutar el archivo UT02_A17.py y seleccionar una opción
    del menú. Se admiten números decimales con coma o punto.

Equivalencias:
    1 km = 0.621371 millas
    1 milla = 1.60934 km
    ºF = ºC * 9 / 5 + 32
    ºC = (ºF - 32) * 5 / 9
"""


MENU = ("1. Kilómetros a millas"
        "\n2. Millas a kilómetros"
        "\n3. ºC a ºF"
        "\n4. ºF a ºC"
        "\n0. Salir")

KILOMETRO_MILLAS = 0.621371
MILLAS_KILOMETRO = 1.60934


def convertir_km_millas(km):
    """Convierte kilómetros a millas."""
    return km * KILOMETRO_MILLAS
def convertir_millas_km(millas):
    """Convierte millas a kilómetros."""
    return millas * MILLAS_KILOMETRO
def convertir_celsius_fahrenheit(celsius):
    """Convierte grados Celsius a Fahrenheit."""
    return celsius * 9 / 5 + 32
def convertir_fahrenheit_celsius(fahrenheit):
    """Convierte grados Fahrenheit a Celsius."""
    return (fahrenheit - 32) * 5 / 9
def formato(numero):
    """Devuelve un número con dos decimales y coma decimal."""
    return f"{numero:.2f}".replace(".", ",")
def main():
    """Muestra el menú y realiza las conversiones seleccionadas."""
    opcion = ""

    # El bucle continúa mientras el usuario no elija salir.
    while opcion != "0":
        print(MENU)
        opcion = input("Opción: ")

        match opcion:
            case "1":
                try:
                    km = float(input("Kilómetros: ").replace(",", "."))
                    resultado = convertir_km_millas(km)
                    print(formato(km), "km =", formato(resultado), "millas")
                except ValueError:
                    print("Valor no válido.")

            case "2":
                try:
                    millas = float(input("Millas: ").replace(",", "."))
                    resultado = convertir_millas_km(millas)
                    print(formato(millas), "millas =", formato(resultado), "km")
                except ValueError:
                    print("Valor no válido.")

            case "3":
                try:
                    celsius = float(input("Grados Celsius: ").replace(",", "."))
                    resultado = convertir_celsius_fahrenheit(celsius)
                    print(formato(celsius), "ºC =", formato(resultado), "ºF")
                except ValueError:
                    print("Valor no válido.")

            case "4":
                try:
                    fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
                    resultado = convertir_fahrenheit_celsius(fahrenheit)
                    print(formato(fahrenheit), "ºF =", formato(resultado), "ºC")
                except ValueError:
                    print("Valor no válido.")

            case "0":
                print("Salir")

            case _:
                # Comprueba que la opción esté dentro del menú.
                print("Opción no válida.")


if __name__ == "__main__":
    main()
