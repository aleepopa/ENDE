"""Lee dos números reales, admitiendo la coma decimal, y el símbolo de una operación, y muestra el resultado con
dos decimales y coma decimal:
• Selecciona la operación con match: +, -, * y /; la multiplicación, también con x.
• Si se divide entre 0: «No se puede dividir entre 0».
• Si el símbolo no es válido: «Operación no válida:» y el símbolo."""

numero1 = float(input("Primer número: ").replace(",", "."))
operacion = input("Operación (+, -, *, /): ")
numero2 = float(input("Segundo número: ").replace(",", "."))

match operacion:
    case "+":
        resultado = numero1 + numero2
    case "-":
        resultado = numero1 - numero2
    case "*":
        resultado = numero1 * numero2
    case "/":
        if numero2 == 0:
            print("No se puede dividir entre 0")
        else:
            resultado = numero1 / numero2
    case _:
        print("Operación no válida:", operacion)

print("Resultado:", f"{resultado:.2f}".replace(".", ","))