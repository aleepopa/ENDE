"""Muestra el intérprete y si es un entorno virtual."""

import sys

print("Intérprete:", sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)

#desde pycharm:
#Intérprete: C:\DAW\Programación\.venv\Scripts\python.exe
#¿Entorno virtual? True

#desde terminal externo: (en este no estaba activado el entorno)
#Intérprete: C:\Users\Ale\AppData\Local\Python\pythoncore-3.14-64\python.exe
#¿Entorno virtual? False

#desde terminal externo: (con entorno activado)
#Intérprete: C:\DAW\Programación\prueba\.venv\Scripts\python.exe
#¿Entorno virtual? True

