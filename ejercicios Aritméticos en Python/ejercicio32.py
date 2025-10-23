# ----------------------------------------
# PROGRAMA CRUD: Calcular el área de un rectángulo
# ----------------------------------------

# Lista para almacenar resultados
rectangulos = []

# ---- FUNCIONES CRUD ----

def crear():
    """Crea un nuevo cálculo de área de rectángulo"""
    try:
        longitud = float(input("Ingrese la longitud del rectángulo: "))
        ancho = float(input("Ingrese el ancho del rectángulo: "))
        area = longitud * ancho
        rectangulos.append((longitud, ancho, area))
        print(f"Área calculada: Longitud = {longitud:.2f}, Ancho = {ancho:.2f} → Área = {area:.2f}")
    except ValueError:
        print("Error: ingrese valores numéricos válidos.")

def leer():
    """Muestra todos los cálculos registrados"""
    print("\n=== REGISTROS DE ÁREAS DE RECTÁNGULOS ===")
    if len(rectangulos) == 0:
        print("No hay registros disponibles.")
    else:
        for i, (longitud, ancho, area) in enumerate(rectangulos):
            print(f"{i+1}. Longitud: {longitud:.2f} | Ancho: {ancho:.2f} | Área: {area:.2f}")

def actualizar():
    """Permite modificar un cálculo existente"""
    leer()
    if len(rectangulos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(rectangulos):
            longitud = float(input("Ingrese la nueva longitud: "))
            ancho = float(input("Ingrese el nuevo ancho: "))
            area = longitud * ancho
            rectangulos[pos] = (longitud, ancho, area)
            print(f"Registro actualizado: Longitud = {longitud:.2f}, Ancho = {ancho:.2f} → Área = {area:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro existente"""
    leer()
    if len(rectangulos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(rectangulos):
            eliminado = rectangulos.pop(pos)
            print(f"Eliminado: Longitud = {eliminado[0]:.2f}, Ancho = {eliminado[1]:.2f} → Área = {eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - ÁREA DE UN RECTÁNGULO =====")
        print("1. Crear (calcular área)")
        print("2. Leer (ver registros guardados)")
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
