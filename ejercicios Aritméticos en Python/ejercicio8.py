# ----------------------------------------
# PROGRAMA CRUD: Conversión de Dólares a Euros
# ----------------------------------------

# Lista para almacenar las conversiones realizadas
conversiones = []

# ---- FUNCIONES CRUD ----


def crear_conversion():
    """Crea un nuevo registro (convierte dólares a euros)"""
    try:
        dolares = float(input("Ingrese la cantidad en dólares (USD): "))
        tasa = float(input("Ingrese la tasa de cambio (1 USD = ? EUR): "))
        euros = dolares * tasa
        conversiones.append(euros)
        print(f"Conversión guardada: {dolares:.2f} USD = {euros:.2f} EUR (tasa: {tasa})")
    except ValueError:
        print("Error: debe ingresar números válidos.")


def leer_conversiones():
    """Muestra las conversiones guardadas (solo lectura)"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(conversiones) == 0:
        print("No hay conversiones registradas.")
    else:
        for i, e in enumerate(conversiones):
            print(f"{i+1}. Conversión registrada: {e:.2f} EUR")


def actualizar_conversion():
    """Actualiza una conversión existente"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            dolares = float(input("Ingrese la nueva cantidad en dólares (USD): "))
            tasa = float(input("Ingrese la nueva tasa de cambio (1 USD = ? EUR): "))
            euros = dolares * tasa
            conversiones[pos] = euros
            print(f"Conversión actualizada: {dolares:.2f} USD = {euros:.2f} EUR (tasa: {tasa})")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")


def eliminar_conversion():
    """Elimina un registro de conversión"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a eliminar: ")) - 1
        if 0 <= pos < len(conversiones):
            eliminado = conversiones.pop(pos)
            print(f"Conversión eliminada: {eliminado:.2f} EUR")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN DE DÓLARES A EUROS =====")
        print("1. Crear (convertir y guardar resultado)")
        print("2. Leer (mostrar conversiones guardadas - solo lectura)")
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
