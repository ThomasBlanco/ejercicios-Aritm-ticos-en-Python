# ----------------------------------------
# PROGRAMA CRUD: Conversión Celsius a Fahrenheit
# ----------------------------------------

# Lista para almacenar las conversiones realizadas
conversiones = []

# ---- FUNCIONES CRUD ----


def crear_conversion():
    """Crea un nuevo registro (convierte Celsius a Fahrenheit)"""
    try:
        celsius = float(input("Ingrese la temperatura en grados Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        conversiones.append(fahrenheit)
        print(f"Temperatura convertida y guardada: {fahrenheit:.2f} °F")
    except ValueError:
        print("Error: debe ingresar un número válido.")


def leer_conversiones():
    """Muestra las conversiones guardadas (solo lectura)"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(conversiones) == 0:
        print("No hay conversiones registradas.")
    else:
        for i, f in enumerate(conversiones):
            print(f"{i+1}. Temperatura registrada: {f:.2f} °F")


def actualizar_conversion():
    """Actualiza una conversión existente"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            celsius = float(input("Ingrese la nueva temperatura en grados Celsius: "))
            fahrenheit = (celsius * 9/5) + 32
            conversiones[pos] = fahrenheit
            print(f"Conversión actualizada correctamente: {fahrenheit:.2f} °F")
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
            print(f"Conversión eliminada: {eliminado:.2f} °F")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN CELSIUS A FAHRENHEIT =====")
        print("1. Crear (convertir y guardar temperatura)")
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
