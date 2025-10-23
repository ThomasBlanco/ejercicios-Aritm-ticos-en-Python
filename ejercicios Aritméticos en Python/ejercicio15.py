# ----------------------------------------
# PROGRAMA CRUD: Área de un Paralelogramo
# ----------------------------------------

# Lista para almacenar las áreas calculadas
areas = []

# ---- FUNCIONES CRUD ----


def crear_area():
    """Crea un nuevo registro (calcula el área de un paralelogramo)"""
    try:
        base = float(input("Ingrese la base del paralelogramo: "))
        altura = float(input("Ingrese la altura del paralelogramo: "))
        area = base * altura
        areas.append((base, altura, area))
        print(f"Área calculada y guardada: Base = {base:.2f}, Altura = {altura:.2f} → Área = {area:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")

def leer_areas():
    """Muestra los registros guardados"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(areas) == 0:
        print("No hay áreas registradas.")
    else:
        for i, (b, h, a) in enumerate(areas):
            print(f"{i+1}. Base: {b:.2f}, Altura: {h:.2f} → Área: {a:.2f}")


def actualizar_area():
    """Actualiza un registro existente"""
    leer_areas()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(areas):
            base = float(input("Ingrese la nueva base: "))
            altura = float(input("Ingrese la nueva altura: "))
            area = base * altura
            areas[pos] = (base, altura, area)
            print(f"Área actualizada: Base = {base:.2f}, Altura = {altura:.2f} → Área = {area:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")


def eliminar_area():
    """Elimina un registro"""
    leer_areas()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(areas):
            eliminado = areas.pop(pos)
            print(f"Registro eliminado: Base = {eliminado[0]:.2f}, Altura = {eliminado[1]:.2f}, Área = {eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - ÁREA DE UN PARALELOGRAMO =====")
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
