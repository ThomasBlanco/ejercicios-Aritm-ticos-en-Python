# ----------------------------------------
# PROGRAMA CRUD: Área de un triángulo
# ----------------------------------------

# Lista para almacenar las áreas calculadas
areas = []

# ---- FUNCIONES CRUD ----

def crear():
    """Pide base y altura y calcula el área de un triángulo"""
    try:
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        area = (base * altura) / 2
        areas.append((base, altura, area))
        print(f"Área calculada: Base = {base:.2f}, Altura = {altura:.2f} → Área = {area:.2f}")
    except ValueError:
        print("Error: debe ingresar valores numéricos válidos.")

def leer():
    """Muestra todas las áreas registradas"""
    print("\n=== REGISTROS (SOLO LECTURA) ===")
    if len(areas) == 0:
        print("No hay áreas registradas.")
    else:
        for i, (base, altura, area) in enumerate(areas):
            print(f"{i+1}. Base: {base:.2f}, Altura: {altura:.2f} → Área: {area:.2f}")

def actualizar():
    """Modifica un cálculo existente"""
    leer()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(areas):
            base = float(input("Ingrese la nueva base: "))
            altura = float(input("Ingrese la nueva altura: "))
            area = (base * altura) / 2
            areas[pos] = (base, altura, area)
            print(f"Registro actualizado: Base = {base:.2f}, Altura = {altura:.2f} → Área = {area:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Debe ingresar números.")

def eliminar():
    """Elimina un registro"""
    leer()
    if len(areas) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(areas):
            eliminado = areas.pop(pos)
            print(f"Registro eliminado: Base = {eliminado[0]:.2f}, Altura = {eliminado[1]:.2f} → Área = {eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - ÁREA DE UN TRIÁNGULO =====")
        print("1. Crear (calcular y guardar área)")
        print("2. Leer (ver áreas registradas)")
        print("3. Actualizar (modificar un registro)")
        print("4. Eliminar (borrar un registro)")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear()
        elif opcion == "2":
            leer()
        elif opcion == "3":
            actualizar()
        elif opcion == "4":
            eliminar()
        elif opcion == "5":
            print("Fin del programa.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUCIÓN ----
menu()
