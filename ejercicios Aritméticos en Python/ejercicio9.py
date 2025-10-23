# ----------------------------------------
# PROGRAMA CRUD: Área de un Trapecio
# ----------------------------------------

# Lista para almacenar las áreas calculadas
areas = []

# ---- FUNCIONES CRUD ----


def crear_area():
    """Crea un nuevo registro (calcula el área de un trapecio)"""
    try:
        base_mayor = float(input("Ingrese la longitud de la base mayor: "))
        base_menor = float(input("Ingrese la longitud de la base menor: "))
        altura = float(input("Ingrese la altura del trapecio: "))
        area = ((base_mayor + base_menor) * altura) / 2
        areas.append(area)
        print(f"Área calculada y guardada: {area:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")


def leer_areas():
    """Muestra las áreas guardadas (solo lectura)"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(areas) == 0:
        print("No hay áreas registradas.")
    else:
        for i, a in enumerate(areas):
            print(f"{i+1}. Área registrada: {a:.2f}")


def actualizar_area():
    """Actualiza un área existente"""
    leer_areas()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del área a actualizar: ")) - 1
        if 0 <= pos < len(areas):
            base_mayor = float(input("Ingrese la nueva base mayor: "))
            base_menor = float(input("Ingrese la nueva base menor: "))
            altura = float(input("Ingrese la nueva altura: "))
            nueva_area = ((base_mayor + base_menor) * altura) / 2
            areas[pos] = nueva_area
            print(f"Área actualizada correctamente: {nueva_area:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")


def eliminar_area():
    """Elimina un registro de área"""
    leer_areas()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del área a eliminar: ")) - 1
        if 0 <= pos < len(areas):
            eliminada = areas.pop(pos)
            print(f"Área eliminada: {eliminada:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - ÁREA DE UN TRAPECIO =====")
        print("1. Crear (calcular y guardar área)")
        print("2. Leer (mostrar áreas guardadas - solo lectura)")
        print("3. Actualizar (modificar un área)")
        print("4. Eliminar (borrar un área)")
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
