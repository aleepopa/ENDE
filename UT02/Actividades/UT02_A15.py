"""Simula un cajero con un saldo inicial de 100 € y un menú:
1, ingresar; 2, retirar; 3, consultar; 0, salir:
• Define la clase SaldoInsuficienteError, que deriva de Exception, e ImporteNoValidoError, que
deriva de ValueError, con su cadena de documentación.
• Importe cero o negativo: lanza ImporteNoValidoError. Retirada mayor que el saldo:
SaldoInsuficienteError. Con mensajes que expliquen el error.
• Captúralas en el bucle del menú, junto con el ValueError de un importe no numérico, con un mensaje
para cada una. Nunca debe terminar con una traza de error.
• Importes con coma decimal, mostrados con dos decimales y coma decimal."""

class SaldoInsuficienteError(Exception):
    """Saldo retirado menor que saldo pertenenciente y/o 0 """
class ImporteNoValidoError(Exception):
    """Importe menor o igual a 0"""

IMPORTE_O_SALDO_NO_VALIDO = 0

saldo_inicial = 100

MENU = ("""1. Ingresar  
2. Retirar  
3. Consultar  
0. Salir""")

opcion = ""

print(MENU)
while opcion != "0":
    opcion = (input("Ingresar opcion deseada: "))
    match opcion:
        case "1": #opcion de ingresar
            try:
                ingresado = int(input("¿Cuánto desea ingresar?: ")) #al ser un cajero no puede ser decimal
                if  ingresado <= IMPORTE_O_SALDO_NO_VALIDO:
                    mensaje = f" El importe {ingresado} es menor a 0€"
                    raise ImporteNoValidoError(mensaje)
                else:
                    saldo_inicial += ingresado
                    print("Ingreso realizado: El importe actual es: ", saldo_inicial, "€")
            except ImporteNoValidoError as error:
                    print("Error: El importe debe ser mayor a 0€", error)
        case "2": #opcion de retirar dinero
            try:
                retirado = int(input("Cuánto desea retirar?: "))
                if retirado > saldo_inicial:
                    mensaje2 = f" El importe {retirado}€ es mayor que tu saldo actual"
                    raise SaldoInsuficienteError(mensaje2)
                else:
                    saldo_inicial =  saldo_inicial - retirado
                    print("Importe retirado: El importe actual es: ", saldo_inicial, "€")
            except SaldoInsuficienteError as error2:
                print("Error: saldo insuficiente", error2)
        case "3": #opcion de consultar dinero
            print("Dispones de ", saldo_inicial, "€")
        case "0": #opcion de salir
            print("Saliendo")
        case _:
            print("Opcion invalida")