
#Programa de partida
"""UT02_A13. Lectura validada de notas entre 0 y 10."""

def leer_nota():

    """Pide una nota hasta que es válida y la devuelve."""

    while True:
        entrada = input("Nota (0-10): ")
        try:
            nota = float(entrada)
            if nota < 0 or nota > 10:
                print("La nota debe estar entre 0 y 10." )
            else:
                break

        except ValueError:
            print(entrada, "no es un número." )

    return nota
# Programa principal: lee las tres notas y muestra la media
print("Notas de las tres actividades")

nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

media_notas = (nota1 + nota2 + nota3) / 3

print(f"Nota media:{media_notas:.2f}".replace(".", ","))