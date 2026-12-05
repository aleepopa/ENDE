"""Muestra la temperatura mínima"""

dias = int(input("Numero de dias: "))

minima = 0
dia = 1
while dia <= dias:

    temperatura = float(input(f" dia {dia}: "))

    if dia == 1 or temperatura < minima:
        minima = temperatura

    dia +=1
print("Temperatura mínima:", minima)