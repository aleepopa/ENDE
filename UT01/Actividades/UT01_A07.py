"""Presupuesto de vallado y césped de una parcela."""

#variables
ParcelaAncho = 32.5
ParcelaLargo = 18

PrecioValla = 12.75
PrecioCesped = 4.25

parcela_area = ParcelaAncho * ParcelaLargo
parcela_perimetro= ParcelaAncho + ParcelaAncho + ParcelaLargo + ParcelaLargo

precio_totalvalla = PrecioValla * parcela_perimetro
precio_totalcesped = PrecioCesped * parcela_area

precio_total = precio_totalvalla + precio_totalcesped

#sale por pantalla
print("El área de la parcela es de", parcela_area, "metros cuadrados.")
print("El perímetro de la parcela es de", parcela_perimetro, "metros.")

print("El precio de la valla es de", PrecioValla * parcela_perimetro, "euros.")
print("El precio del césped es de", PrecioCesped * parcela_area, "euros.")

print("El precio total es de", precio_total, "euros.")