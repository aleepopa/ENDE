"""
Añade al menos tres aserciones con mensaje:
horas ordinarias + extra = horas trabajadas, ordinarias ≤ jornada, neto ≤ bruto…
• Introduce un error en las horas extra, comprueba qué aserción lo detecta y anota el mensaje.
Ejecuta con -O, anota qué ocurre y corrige el error.

"""

"""Calcula la nómina semanal de un trabajador."""


"""Calcula la nómina semanal de un trabajador."""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40
RETENCION = 15  # porcentaje

assert 0 <= RETENCION <= 100, "La retención excede del 100%"

horas_trabajadas = int(input("Horas trabajadas: "))

if horas_trabajadas > HORAS_ORDINARIAS:
    extra = horas_trabajadas - HORAS_ORDINARIAS
else:
    extra = 0

ordinarias = horas_trabajadas - extra

mensaje = "Las horas trabajadas deben ser la suma de horas ordinarias más horas extra"
assert horas_trabajadas == ordinarias + extra, mensaje

mensaje = "Las horas ordinarias deben ser menores o iguales que la jornada semanal"
assert ordinarias <= HORAS_ORDINARIAS, mensaje

bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion

mensaje = "El sueldo neto no puede ser mayor que el sueldo bruto"
assert neto <= bruto, mensaje


print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print(f"Bruto: {bruto:.2f} €".replace(".", ","))
print(f"Retención: {retencion:.2f} €".replace(".", ","))
print(f"Neto: {neto:.2f} €".replace(".", ","))



#¿Aserción o excepción?
#a) Horas negativas.------------------------- EXCEPCIÓN
#b) RETENCION cambiada por error a 150.------ ASERCIÓN
#c) «cuarenta» como horas.------------------- EXCEPCIÓN
#d) Retención negativa tras el cálculo.------
#e) Retención leída por teclado igual a 120.- ASERCIÓN