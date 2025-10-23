# ----------------------------------------
# PROGRAMA CRUD: Convertir horas a minutos
# ----------------------------------------

# Lista para almacenar resultados
conversiones = []

# ---- FUNCIONES CRUD ----

def crear():
    """Convierte horas a minutos"""
    try:
        horas = float(input("Ingrese la cantidad de horas: "))
        minutos = horas * 60
        conversiones.append((horas, minutos))
        print(f"{horas:.2f} horas equivalen a {minutos:.2f} minutos.")
    except ValueError:
        print("Error: ingrese un número válido.")

def leer():
    """Muestra todas las conversiones registradas"""
    print("\n=== REGISTROS DE CONVERSIONES ===")
    if len(conversiones) == 0:
        print("No hay registros disponibles.")
    else:
        for i, (horas, minutos) in enumerate(conversiones):
            print(f"{i+1}. {horas:.2f} horas → {minutos:.2f} minutos")

def actualizar():
    """Permite modificar una conversión"""
    leer()
    if len(conversiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(conversiones):
            horas = float(input("Ingrese la nueva cantidad de horas: "))
            minutos = horas * 60
            conversiones[pos] = (horas, minutos)
            print(f"Registro actualizado: {horas:.2f} horas → {minutos:.2f} minutos.")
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
            print(f"Eliminado: {eliminado[0]:.2f} horas → {eliminado[1]:.2f} minutos.")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - CONVERSIÓN DE HORAS A MINUTOS =====")
        print("1. Crear (convertir horas a minutos)")
        print("2. Leer (mostrar conversiones guardadas)")
        print("3. Actualizar (modificar una conversión)")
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
