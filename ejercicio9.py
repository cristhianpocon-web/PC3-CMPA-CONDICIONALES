# precio de entrada segun edad

edad = int(input("Ingree la edad segun el cliente: "))

if edad < 4:
    precio = 0
elif edad <= 18:
    precio = 5
else:
    precio  = 10

print("El precio de la entrada es: ", precio, "€")











