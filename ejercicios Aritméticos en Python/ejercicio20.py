# ----------------------------------------
# PROGRAMA CRUD: CONVERSIÓN DE LITROS A GALONES
# ----------------------------------------

# Lista para almacenar las conversiones realizadas
conversiones = []

# ---- FUNCIONES CRUD ----


def crear_conversion():
    """Crea una nueva conversión de litros a galones"""
    try:
        litros = float(input("Ingrese la cantidad en litros: "))
        galones = litros * 0.264172
        conversiones.append((litros, galones))
        print(f"Conversión guardada: {litros:.2f} L = {galones:.2f} gal")
    except ValueError:
        print("Error: debe ingresar un número válido.")


def leer_conversiones():
    """Muestra las conversiones guardadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(conversiones) == 0:
        print("No hay conversiones registradas.")
    else:
        for i, (litros, galones) in enumerate(conversiones):
            print(f"{i+1}. {litros:.2f} L = {galones:.2f} gal")


def actualizar_conversion():
    """Actualiza una conversión existente"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            litros = float(input("Ingrese el nuevo valor en litros: "))
            galones = litros * 0.264172
            conversiones[pos] = (litros, galones)
            print(f"Conversión actualizada: {litros:.2f} L = {galones:.2f} gal")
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
            print(f"Conversión eliminada: {eliminado[0]:.2f} L = {eliminado[1]:.2f} gal")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN DE LITROS A GALONES =====")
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
