# ----------------------------------------
# PROGRAMA CRUD: Volumen de Esferas
# ----------------------------------------

import math

# Lista para almacenar los volúmenes calculados
volumenes = []

# ---- FUNCIONES CRUD ----


def crear_volumen():
    """Crea un nuevo registro (calcula volumen de una esfera)"""
    try:
        radio = float(input("Ingrese el radio de la esfera: "))
        volumen = (4/3) * math.pi * (radio ** 3)
        volumenes.append(volumen)
        print(f" Volumen calculado y guardado: {volumen:.2f}")
    except ValueError:
        print(" Error: debe ingresar un número válido.")


def leer_volumenes():
    """Muestra los volúmenes guardados (modo lectura)"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(volumenes) == 0:
        print(" No hay volúmenes registrados.")
    else:
        for i, vol in enumerate(volumenes):
            print(f"{i+1}. Volumen almacenado: {vol:.2f}")


def actualizar_volumen():
    """Actualiza un volumen existente"""
    leer_volumenes()
    if len(volumenes) == 0:
        return
    try:
        pos = int(input("Ingrese el número del volumen a actualizar: ")) - 1
        if 0 <= pos < len(volumenes):
            radio = float(input("Ingrese el nuevo radio: "))
            nuevo_volumen = (4/3) * math.pi * (radio ** 3)
            volumenes[pos] = nuevo_volumen
            print(f" Volumen actualizado correctamente: {nuevo_volumen:.2f}")
        else:
            print(" Posición fuera de rango.")
    except ValueError:
        print(" Entrada inválida. Use números.")


def eliminar_volumen():
    """Elimina un registro de volumen"""
    leer_volumenes()
    if len(volumenes) == 0:
        return
    try:
        pos = int(input("Ingrese el número del volumen a eliminar: ")) - 1
        if 0 <= pos < len(volumenes):
            eliminado = volumenes.pop(pos)
            print(f" Volumen eliminado: {eliminado:.2f}")
        else:
            print(" Posición fuera de rango.")
    except ValueError:
        print(" Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - VOLUMEN DE ESFERA =====")
        print("1. Crear (calcular y guardar volumen)")
        print("2. Leer (mostrar volúmenes guardados - solo lectura)")
        print("3. Actualizar (modificar un volumen)")
        print("4. Eliminar (borrar un volumen)")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_volumen()
        elif opcion == "2":
            leer_volumenes()
        elif opcion == "3":
            actualizar_volumen()
        elif opcion == "4":
            eliminar_volumen()
        elif opcion == "5":
            print(" Saliendo del programa...")
            break
        else:
            print(" Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----


menu()
