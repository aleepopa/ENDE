#Indica qué líneas forman cada bloque de los programas y qué bloques no aparecen.

#"""Convierte una cantidad de euros a dólares."""--------Cadena de documentación
#TIPO_CAMBIO = 1.08--------------------------------------Constante
#euros = 250---------------------------------------------Bloque principal
#dolares = euros * TIPO_CAMBIO---------------------------Bloque principal
#print(euros, "euros son", dolares, "dólares")-----------Bloque principal
#--------------------------------------------------------No aparecen: Importaciones y Definiciones


#"""Muestra la raíz cuadrada y el cuadrado de un número."""---Cadena de documentación
#import math--------------------------------------------------Importación
#NUMERO = 49--------------------------------------------------Constante
#if __name__ == "__main__":-----------------------------------Bloque principal
#raiz = math.sqrt(NUMERO)-------------------------------------Bloque principal
#cuadrado = NUMERO ** 2---------------------------------------Bloque principal
#print("Raíz:", raiz)-----------------------------------------Bloque principal
#print("Cuadrado:", cuadrado)---------------------------------Bloque principal
#-------------------------------------------------------------No aparecen: definiciones


#"""Simula la tirada de un dado de seis caras."""--------Cadena de documentación
#import random-------------------------------------------Importación
#CARAS = 6-----------------------------------------------Constante
#if __name__ == "__main__":------------------------------Bloque principal
#tirada = random.randint(1, CARAS)-----------------------Bloque principal
#print("Ha salido un", tirada)---------------------------Bloque principal
#--------------------------------------------------------No aparecen: definiciones


#El programa tiene errores de indentación y no sigue PEP 8. Corrígelo, añádele la
#cadena de documentación. Escribe el código corregido


#sin corregir
import math
RADIO=3
if __name__=="__main__":
  Area=math.pi*RADIO**2
      print ( "Área:",Area )


#corregido
"""Calcular área de un círculo"""

import math

RADIO = 3

if __name__ == "__main__":

    area = math.pi * RADIO**2
    print ( "Área:", area )
