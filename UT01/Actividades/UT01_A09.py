"""Desglosa en horas, minutos y segundos la cantidad guardada
en segundos_totales con la división entera y el resto"""

#1h son 60 mins, 60 mins son 3600 segs

HORA = 3600
MINUTO = 60

ejemplo_segundos1= 59
ejemplo_segundos2= 3600
ejemplo_segundos3= 86399

segundos_totales1= (ejemplo_segundos1 // HORA, (ejemplo_segundos1 % HORA) // MINUTO, ejemplo_segundos1 % MINUTO)
segundos_totales2= (ejemplo_segundos2 // HORA, (ejemplo_segundos2 % HORA) // MINUTO, ejemplo_segundos2 % MINUTO)
segundos_totales3= (ejemplo_segundos3 // HORA, (ejemplo_segundos3 % HORA) // MINUTO, ejemplo_segundos3 % MINUTO)

print("para 59 segundos: ", segundos_totales1)
print("para 3600 segundos: ", segundos_totales2)
print("para 86399 segundos: ", segundos_totales3)


"""Ampliar el programa a días y comprobar con 200000 segundos"""

DIA = HORA * 24

ejemplo_segundos4= 200000

segundos_totales4= (ejemplo_segundos4 // DIA,
                   (ejemplo_segundos4 % DIA) // HORA, (ejemplo_segundos4 % HORA) // MINUTO, ejemplo_segundos4 % MINUTO)

print("para 200000 segundos: ", segundos_totales4)