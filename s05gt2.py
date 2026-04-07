nombres = []

# Llenar la lista usando while
while True:
    nombre = input("Ingresa un nombre (o 'fin' para terminar): ")

    # Condición para salir del ciclo
    if nombre.lower() == "fin":
        break

    # Agregar el nombre a la lista
    nombres.append(nombre)
# Filtrar e imprimir nombres con más de 5 letras
print("\nNombres con más de 5 letras:")
for nombre in nombres:
    if len(nombre) > 5:
        print(nombre)





