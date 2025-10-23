# ----------------------------------------
# PROGRAMA CRUD: Convertir kilómetros a millas
# ----------------------------------------

# Lista para almacenar resultados
conversiones = []

# ---- FUNCIONES CRUD ----

def crear():
    """Convierte kilómetros a millas"""
    try:
        km = float(input("Ingrese la distancia en kilómetros: "))
        millas = km * 0.621371  # 1 km = 0.621371 millas
        conversiones.append((km, millas))
        print(f"{km:.2f} kilómetros equivalen a {millas:.2f} millas.")
    except ValueError:
        print("Error: ingrese un número válido.")

def leer():
    """Muestra todas las conversiones registradas"""
    print("\n=== REGISTROS DE CONVERSIONES (KM → MILLAS) ===")
    if len(conversiones) == 0:
        print("No hay registros disponibles.")
    else:
        for i, (km, millas) in enumerate(conversiones):
            print(f"{i+1}. {km:.2f} km → {millas:.2f} millas")

def actualizar():
    """Permite modificar una conversión existente"""
    leer()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            km = float(input("Ingrese la nueva distancia en kilómetros: "))
            millas = km * 0.621371
            conversiones[pos] = (km, millas)
            print(f"Actualizado: {km:.2f} km → {millas:.2f} millas")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro existente"""
    leer()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(conversiones):
            eliminado = conversiones.pop(pos)
            print(f"Eliminado: {eliminado[0]:.2f} km → {eliminado[1]:.2f} millas.")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN DE KILÓMETROS A MILLAS =====")
        print("1. Crear (convertir km a millas)")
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
