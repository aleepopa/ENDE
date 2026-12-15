"""Diseña y ejecuta los casos de prueba del menú de UT02_A09 (apartado 8.1):
• Identifica las clases de equivalencia de opcion (conversiones (1 a 4), salida (0) y no válidas (número fuera
del menú, letra y línea vacía)) y de los valores (positivos, negativos, cero, con coma, con punto y textos).
• Escribe como comentarios al principio de UT02_A17.py una tabla de al menos 12 casos:
Caso | Entradas | Salida esperada | Salida obtenida | Correcto (Sí/No)
Incluye los límites de las opciones (0, 4 y 5) y valores conocidos: −40 °C = −40 °F; 100 °C = 212 °F. La salida
esperada, antes de ejecutar.
• Ejecuta cada caso y, si alguno falla, corrige el programa con lo visto en el apartado 5 y repite todos los casos."""

# Caso                  | Entradas | Salida esperada       | Salida obtenida       | Correcto
#
# Salir                 | 0        | Salir                  | Salir                  | Sí
# Km positivos          | 10       | 6,21 millas            | 6,21 millas            | Sí
# Km negativos          | -10      | -6,21 millas           | -6,21 millas           | Sí
# Km cero               | 0        | 0 millas               | 0 millas               | Sí
# Km con coma           | 25,5     | 15,84 millas           | 15,84 millas           | Sí
# Millas positivas      | 10       | 16,09 km               | 16,09 km               | Sí
# Millas con punto      | 25.5     | 41,04 km               | 41,04 km               | Sí
# Millas cero           | 0        | 0 km                   | 0 km                   | Sí
# Celsius positivos     | 100      | 212 ºF                 | 212 ºF                 | Sí
# Celsius negativos     | -40      | -40 ºF                 | -40 ºF                 | Sí
# Fahrenheit positivos  | 212      | 100 ºC                 | 100 ºC                 | Sí
# Fahrenheit cero       | 32       | 0 ºC                   | 0 ºC                   | Sí
# Opción límite 5       | 5        | Opción no válida.      | Opción no válida.      | Sí
# Opción letra          | a        | Opción no válida.      | Opción no válida.      | Sí
# Opción vacía          | vacío    | Opción no válida.      | Opción no válida.      | Sí
# Valor texto           | hola     | Valor no válido        | Valor no válido        | Sí