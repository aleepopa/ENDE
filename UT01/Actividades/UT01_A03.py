minima = 12
maxima = 27
media = (minima + maxima) / 2
amplitud = maxima - minima
maxima = maxima + 3
amplitud = maxima - minima
print("Media:", media, "Amplitud:", amplitud)



# Tabla de traza
#linea minima maxima media amplitud
#1-----12-----xx-----xx----xx
#2-----12-----27-----xx----xx
#3-----12-----27-----19.5--xx
#4-----12-----27-----19.5--15
#5-----12-----27-----19.5--15
#6-----12-----27-----19.5--18
#7-----12-----27-----19.5--18

# ¿por qué media no cambia al modificar maxima en la línea 5?
# - la media no cambia porque se calcula en la línea 3 y se guarda como 19.5, al modificar la maxima en la linea 5,
# no se vuelve a calcular la media automaticamente, habria que ejecutarlo de nuevo para que se volviera a calcular.