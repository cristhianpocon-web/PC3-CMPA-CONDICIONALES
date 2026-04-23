# Asignar grupo A o B

nombre = input("Ingrese tu nombre: ")
sexo = input("ingresa tu sexo (M para mujer, H para Hombre): ")

if (sexo.upper() == "M" and nombre.upper() <
        "M" or \
        (sexo.upper() == "H" and nombre.upper() >
         "N"):
    print("perteneces al grupo A")
else:
    print("Perteneces al grupo B")








