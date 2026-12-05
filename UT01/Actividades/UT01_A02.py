
import platform
import sys

print("Versión de Python:", platform.python_version())
print("Intérprete:", sys.executable)
print("Sistema:", platform.system(), platform.release())

#respuesta Pycharm:
#Versión de Python: 3.14.7
#Intérprete: C:\Users\Ale\OneDrive\Escritorio\DESARROLLO DE APLICACIONES WEB\Programación\.venv\Scripts\python.exe
#Sistema: Windows 11

#respuesta Python:
#Versión de Python: 3.14.3
#Intérprete: C:\Users\Ale\AppData\Local\Python\pythoncore-3.14-64\python.exe
#Sistema: Windows 11


#no se ha usado el mismo intérprete, pycharm utiliza el interprete de un entorno virtual (.venv) y python utiliza
#el interprete de la instalacion general de Windows.
