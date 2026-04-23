# pizzeria

print("¿Quieres una pizzeria vegetariana?")
op = input("Responde Si o no").lower()

if op == "Si":
    print("Ingredientes disponibles: pimiento, cofu")
    ingrediente = input("Elige un ingrediente: ")
    print("\nPiza vegetariana")
    print("Ingredintes: Tomate, Mozzarella", ingrediente)
else:
    print("Ingredintes disponibles: Peperoni, Jamón y Salmón")
    ingrediente = input(" Elige un ingredinte: ")
    print("\nPizza no vegetariana")
    print("Ingredintes: Tomate, Mozzarella y", ingrediente)










