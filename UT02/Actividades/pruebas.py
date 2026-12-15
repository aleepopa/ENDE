"""GESTIÓN DE NOTAS"""

nota = -1
opcion = 0

MENU = ("""1. Introducir nota
2. Mostrar calificación
3. Comprobar aprobado
4. Salir""")

while opcion != 4:

    print(MENU)

    try:
        opcion = int(input("Elige una opción: "))

        match opcion:

            case 1:
                try:
                    nota = float(input("Introduce la nota: "))

                    assert 0 <= nota <= 10, "Nota fuera de rango"

                except ValueError:
                    print("Debes introducir un número")
                    nota = -1

                except AssertionError as error:
                    print(error)
                    nota = -1

                else:
                    print("Nota guardada correctamente")

                finally:
                    print("Fin de introducción")

            case 2:
                if nota == -1:
                    print("Primero debes introducir una nota")
                elif nota < 5:
                    print("Suspenso")
                elif nota < 7:
                    print("Aprobado")
                elif nota < 9:
                    print("Notable")
                else:
                    print("Sobresaliente")

            case 3:
                try:
                    assert nota != -1, "No hay ninguna nota guardada"

                except AssertionError as error:
                    print(error)

                else:
                    if nota >= 5:
                        print("El alumno está aprobado")
                    else:
                        print("El alumno está suspenso")

                finally:
                    print("Comprobación finalizada")

            case 4:
                print("Saliendo del programa")

            case _:
                print("Opción incorrecta")

    except ValueError:
        print("Debes introducir una opción numérica")

print("FIN DEL PROGRAMA")