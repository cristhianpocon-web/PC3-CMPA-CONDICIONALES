# evalucion de empleados

puntuacion = float(input("Ingrese su puntuacion: "))

if puntuacion == 0.0:
    nivel = "inaceptable"
elif puntuacion == 0.4:
    nivel = "Aceptable"
elif puntuacion == 0.6:
    nivel = "Meritorio"
else:
    nivel = "Puntuacion invalida"

if nivel != "Puntuacion invalida":
    dinero = 2400 * puntuacion
    print("Dinero", nivel)
    print("Dinero recibido", dinero)
else:
    print(nivel)








