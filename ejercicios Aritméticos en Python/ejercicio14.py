# ----------------------------------------
# PROGRAMA CRUD: Conversión de Pulgadas a Centímetros
# ----------------------------------------

# Lista para almacenar las conversiones realizadas
conversiones = []

# ---- FUNCIONES CRUD ----


def crear_conversion():
    """Crea una nueva conversión de pulgadas a centímetros"""
    try:
        pulgadas = float(input("Ingrese la medida en pulgadas: "))
        centimetros = pulgadas * 2.54
        conversiones.append((pulgadas, centimetros))
        print(f"Conversión guardada: {pulgadas:.2f} pulgadas = {centimetros:.2f} cm")
    except ValueError:
        print("Error: debe ingresar un número válido.")


def leer_conversiones():
    """Muestra los registros guardados"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(conversiones) == 0:
        print("No hay conversiones registradas.")
    else:
        for i, (pulgadas, centimetros) in enumerate(conversiones):
            print(f"{i+1}. {pulgadas:.2f} pulgadas = {centimetros:.2f} cm")


def actualizar_conversion():
    """Actualiza una conversión existente"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            pulgadas = float(input("Ingrese la nueva medida en pulgadas: "))
            centimetros = pulgadas * 2.54
            conversiones[pos] = (pulgadas, centimetros)
            print(f"Conversión actualizada: {pulgadas:.2f} pulgadas = {centimetros:.2f} cm")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")


def eliminar_conversion():
    """Elimina un registro"""
    leer_conversiones()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la conversión a eliminar: ")) - 1
        if 0 <= pos < len(conversiones):
            eliminado = conversiones.pop(pos)
            print(f"Conversión eliminada: {eliminado[0]:.2f} pulgadas = {eliminado[1]:.2f} cm")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN PULGADAS A CENTÍMETROS =====")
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
