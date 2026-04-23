# Tipo inpositivo segun renta

renta = float(input("Ingrese su renta anual: "))

if renta < 10000:
    impuesto = 5
elif renta < 20000:
    impuesto = 15
elif renta < 35000:
    impuesto = 20
elif renta < 60000:
    impuesto = 30
else:
    impuesto = 45

    print(f"Tu tipo impositivo es: {impuesto}%")








