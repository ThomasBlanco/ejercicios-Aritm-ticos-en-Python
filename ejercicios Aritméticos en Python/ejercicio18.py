# ----------------------------------------
# PROGRAMA CRUD: ÁREA DE UN HEXÁGONO REGULAR
# ----------------------------------------

import math

# Lista donde se guardan las áreas calculadas
areas_hexagonos = []

# ---- FUNCIONES CRUD ----


def crear_area():
    """Crea un nuevo registro de área de hexágono"""
    try:
        lado = float(input("Ingrese la longitud del lado del hexágono: "))
        area = (3 * math.sqrt(3) / 2) * (lado ** 2)
        areas_hexagonos.append((lado, area))
        print(f"Área guardada: Lado = {lado:.2f} → Área = {area:.2f}")
    except ValueError:
        print("Error: debe ingresar un número válido.")


def leer_areas():
    """Lee las áreas guardadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(areas_hexagonos) == 0:
        print("No hay áreas registradas.")
    else:
        for i, (lado, area) in enumerate(areas_hexagonos):
            print(f"{i+1}. Lado = {lado:.2f} → Área = {area:.2f}")


def actualizar_area():
    """Actualiza una entrada existente"""
    leer_areas()
    if len(areas_hexagonos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(areas_hexagonos):
            lado = float(input("Ingrese el nuevo valor del lado: "))
            area = (3 * math.sqrt(3) / 2) * (lado ** 2)
            areas_hexagonos[pos] = (lado, area)
            print(f"Registro actualizado: Lado = {lado:.2f} → Área = {area:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Debe ser un número.")


def eliminar_area():
    """Elimina un registro"""
    leer_areas()
    if len(areas_hexagonos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(areas_hexagonos):
            eliminado = areas_hexagonos.pop(pos)
            print(f"Registro eliminado: Lado = {eliminado[0]:.2f} → Área = {eliminado[1]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - ÁREA DE UN HEXÁGONO REGULAR =====")
        print("1. Crear (calcular y guardar área)")
        print("2. Leer (mostrar áreas guardadas - solo lectura)")
        print("3. Actualizar (modificar un registro)")
        print("4. Eliminar (borrar un registro)")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_area()
        elif opcion == "2":
            leer_areas()
        elif opcion == "3":
            actualizar_area()
        elif opcion == "4":
            eliminar_area()
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----


menu()
