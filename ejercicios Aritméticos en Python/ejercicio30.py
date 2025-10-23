# ----------------------------------------
# PROGRAMA CRUD: Calcular la circunferencia de un círculo
# ----------------------------------------

import math  # para usar el valor de pi

# Lista para almacenar los resultados
circunferencias = []

# ---- FUNCIONES CRUD ----

def crear():
    """Pide el radio y calcula la circunferencia"""
    try:
        radio = float(input("Ingrese el radio del círculo: "))
        circunferencia = 2 * math.pi * radio
        circunferencias.append((radio, circunferencia))
        print(f"Circunferencia calculada: Radio = {radio:.2f} → Circunferencia = {circunferencia:.2f}")
    except ValueError:
        print("Error: ingrese un número válido.")

def leer():
    """Muestra todas las circunferencias registradas"""
    print("\n=== REGISTROS (SOLO LECTURA) ===")
    if len(circunferencias) == 0:
        print("No hay circunferencias registradas.")
    else:
        for i, (radio, circunferencia) in enumerate(circunferencias):
            print(f"{i+1}. Radio: {radio:.2f} → Circunferencia: {circunferencia:.2f}")

def actualizar():
    """Permite modificar un cálculo existente"""
    leer()
    if len(circunferencias) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(circunferencias):
            radio = float(input("Ingrese el nuevo radio: "))
            circunferencia = 2 * math.pi * radio
            circunferencias[pos] = (radio, circunferencia)
            print(f"Actualizado: Radio = {radio:.2f} → Circunferencia = {circunferencia:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro"""
    leer()
    if len(circunferencias) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(circunferencias):
            eliminado = circunferencias.pop(pos)
            print(f"Eliminado: Radio = {eliminado[0]:.2f} → Circunferencia = {eliminado[1]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - CIRCUNFERENCIA DE UN CÍRCULO =====")
        print("1. Crear (calcular circunferencia)")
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
