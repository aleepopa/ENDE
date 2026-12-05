"""Muestra la temperatura mínima"""

dias = int(input("Numero de dias: ")) # dias que se van a registrar

minima = 0
dia = 1

#se repite mientras queden dias por registrar
while dia <= dias:

    temperatura = float(input(f" dia {dia}: "))

    if dia == 1 or temperatura < minima:
        minima = temperatura

    dia +=1

print("Temperatura mínima:", minima)