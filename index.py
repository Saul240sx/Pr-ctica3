from Cochecito import coche

MiCarrito = coche()
opcion = None
salida = False

# Mostrar la información solo una vez al inicio
MiCarrito.mostrarInfo()

while not salida:
    # Aquí ya no se repite mostrarInfo
    # Puedes poner tu menú o lógica de opciones
    opcion = input("Ingresa una opción (1=Acelerar, 2=Frenar, 3=Salir): ")

    if opcion == "1":
        cantidad = int(input("¿Cuánto quieres acelerar?: "))
        MiCarrito.acelerar(cantidad)
    elif opcion == "2":
        cantidad = int(input("¿Cuánto quieres frenar?: "))
        MiCarrito.frenar(cantidad)
    elif opcion == "3":
        salida = True
    else:
        print("Opción no válida")
