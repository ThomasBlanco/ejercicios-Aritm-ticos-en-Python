# ----------------------------------------
# PROGRAMA CRUD: Conversión de Kilómetros a Millas
# ----------------------------------------

# Lista para almacenar las conversiones realizadas
conversiones = []

# ---- FUNCIONES CRUD ----


def crear_conversion():
    """Crea una nueva conversión de kilómetros a millas"""
    try:
        km = float(input("Ingrese la distancia en kilómetros: "))
        millas = km * 0.621371
        conversiones.append((km, millas))
        print(f"Conversión guardada: {km:.2f} km = {millas:.2f} millas")
    except ValueError:
        print("Error: debe ingresar un número válido.")


def leer_conversiones():
    """Muestra las conversiones guardadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(conversiones) == 0:
        print("No hay conversiones registradas.")
    else:
        for i, (km, millas) in enumerate(conversiones):
            print(f"{i+1}. {km:.2f} km = {millas:.2f} millas")


def actualizar_conversion():
    """Actualiza una conversión existente"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            km = float(input("Ingrese la nueva distancia en kilómetros: "))
            millas = km * 0.621371
            conversiones[pos] = (km, millas)
            print(f"Conversión actualizada: {km:.2f} km = {millas:.2f} millas")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")


def eliminar_conversion():
    """Elimina una conversión guardada"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a eliminar: ")) - 1
        if 0 <= pos < len(conversiones):
            eliminada = conversiones.pop(pos)
            print(f"Conversión eliminada: {eliminada[0]:.2f} km = {eliminada[1]:.2f} millas")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN KM A MILLAS =====")
        print("1. Crear (convertir y guardar)")
        print("2. Leer (mostrar conversiones - solo lectura)")
        print("3. Actualizar (modificar una conversión)")
        print("4. Eliminar (borrar una conversión)")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_conversion()
        elif opcion == "2":
            leer_conversiones()
        elif opcion == "3":
            actualizar_conversion()
        elif opcion == "4":
            eliminar_conversion()
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----


menu()
