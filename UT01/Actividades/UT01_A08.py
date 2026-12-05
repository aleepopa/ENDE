"""Conversor de la distancia de una "maratón" a metros y millas."""

#constantes
METROS_POR_KILOMETRO = 1000
KILOMETROS_POR_MILLA = 1.60934

#variables
km_maraton = 42.195

#conversión de kilómetros a metros
metros_maraton = km_maraton * METROS_POR_KILOMETRO

#conversión de kilómetros a millas
millas_maraton = km_maraton / KILOMETROS_POR_MILLA

#sale por pantalla
print("Kilómetros maratón: \t", km_maraton)
print("Metros maratón:\t\t\t", metros_maraton,"\nMillas maratón:\t\t\t", millas_maraton)

print("Carpeta:\t\t\t\t",r"C:\DAW\ut01")