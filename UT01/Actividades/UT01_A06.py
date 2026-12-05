"""Clasifica los identificadores dados en válidos y adecuados, válidos pero desaconsejados,
#o no válidos, e indica el motivo."""

    #precio_final-----válido y adecuado, es significativo y utiliza snake_case
    #_contador--------No válido, empieza por guion bajo
    #for--------------No válido, palabra reservada
    #PrecioFinal------Válido pero desaconsejado, no sigue la convencion de python
    #total$-----------Válido pero desaconsejado, contiene $
    #For--------------Válido pero desaconsejado
    #anio_nacimiento--Válido y adecuado, significativo y en snake_case
    #x1---------------Válido pero desaconsejado, poco significativo salvo en casos concretos
    #MAX_ALUMNOS------Válido y adecuado, convención para constantes
    #1er_premio-------No válido, empieza por un dígito
    #importe total----No válido, contiene espacios
    #len--------------Válido pero desaconsejado, sobreescribe el nombre de una función
    #nombre-alumno----No válido, el guión se interpreta como una resta


"""Calcula el precio final de un producto con descuento."""

PrecioBase = 80
PorcentajeDescuento = 15/100
Descuento = PrecioBase * PorcentajeDescuento
PrecioFinal = PrecioBase - Descuento

print("Precio final:",PrecioFinal)