# ----------------------------------------
# PROGRAMA CRUD: Conversión de Libras a Kilogramos
# ----------------------------------------

# Lista para almacenar las conversiones realizadas
conversiones = []

# ---- FUNCIONES CRUD ----


def crear_conversion():
    """Crea una nueva conversión de libras a kilogramos"""
    try:
        libras = float(input("Ingrese el peso en libras: "))
        kilogramos = libras * 0.453592
        conversiones.append((libras, kilogramos))
        print(f"Conversión guardada: {libras:.2f} lb = {kilogramos:.2f} kg")
    except ValueError:
        print("Error: debe ingresar un número válido.")


def leer_conversiones():
    """Muestra las conversiones guardadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(conversiones) == 0:
        print("No hay conversiones registradas.")
    else:
        for i, (libras, kilogramos) in enumerate(conversiones):
            print(f"{i+1}. {libras:.2f} lb = {kilogramos:.2f} kg")


def actualizar_conversion():
    """Actualiza una conversión existente"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            libras = float(input("Ingrese el nuevo valor en libras: "))
            kilogramos = libras * 0.453592
            conversiones[pos] = (libras, kilogramos)
            print(f"Conversión actualizada: {libras:.2f} lb = {kilogramos:.2f} kg")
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
            print(f"Conversión eliminada: {eliminado[0]:.2f} lb = {eliminado[1]:.2f} kg")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN DE LIBRAS A KILOGRAMOS =====")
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
