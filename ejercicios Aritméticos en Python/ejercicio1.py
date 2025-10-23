# Programa CRUD: Áreas de Triángulos

# Lista para guardar las áreas calculadas
areas = []

# ---- Funciones CRUD ----


def crear_area():
    """Crea un nuevo registro (área de triángulo)"""
    try:
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        area = (base * altura) / 2
        areas.append(area)
    except ValueError:
        print(" Error: debe ingresar números válidos.")


def leer_areas():
    """Solo lectura: muestra todas las áreas almacenadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(areas) == 0:
        print(" No hay áreas registradas.")
    else:
        for i, area in enumerate(areas):
            print(f"{i+1}. Área registrada: {area}")


def actualizar_area():
    """Actualiza un área existente"""
    leer_areas()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del área a actualizar: ")) - 1
        if 0 <= pos < len(areas):
            base = float(input("Ingrese la nueva base: "))
            altura = float(input("Ingrese la nueva altura: "))
            nueva_area = (base * altura) / 2
            areas[pos] = nueva_area
            print(f" Área actualizada correctamente: {nueva_area}")
        else:
            print(" Posición fuera de rango.")
    except ValueError:
        print(" Entrada inválida. Use números.")


def eliminar_area():
    """Elimina un registro de área"""
    leer_areas()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del área a eliminar: ")) - 1
        if 0 <= pos < len(areas):
            eliminado = areas.pop(pos)
            print(f" Área eliminada: {eliminado}")
        else:
            print(" Posición fuera de rango.")
    except ValueError:
        print(" Entrada inválida. Use números.")

# ---- Menú principal ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - ÁREA DE TRIÁNGULO =====")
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
            print(" Opción inválida. Intente nuevamente.")

# ---- Ejecutar el programa ----


menu()
