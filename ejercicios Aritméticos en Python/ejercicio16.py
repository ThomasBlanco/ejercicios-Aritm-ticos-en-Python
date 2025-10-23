# ----------------------------------------
# PROGRAMA CRUD: Volumen de un Cubo
# ----------------------------------------

# Lista para almacenar los volúmenes calculados
volumenes = []

# ---- FUNCIONES CRUD ----


def crear_volumen():
    """Crea un nuevo registro (calcula el volumen de un cubo)"""
    try:
        lado = float(input("Ingrese la longitud del lado del cubo: "))
        volumen = lado ** 3
        volumenes.append((lado, volumen))
        print(f"Volumen calculado y guardado: Lado = {lado:.2f} → Volumen = {volumen:.2f}")
    except ValueError:
        print("Error: debe ingresar un número válido.")


def leer_volumenes():
    """Muestra los registros guardados"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(volumenes) == 0:
        print("No hay volúmenes registrados.")
    else:
        for i, (lado, volumen) in enumerate(volumenes):
            print(f"{i+1}. Lado: {lado:.2f} → Volumen: {volumen:.2f}")


def actualizar_volumen():
    """Actualiza un registro existente"""
    leer_volumenes()
    if len(volumenes) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(volumenes):
            lado = float(input("Ingrese la nueva longitud del lado: "))
            volumen = lado ** 3
            volumenes[pos] = (lado, volumen)
            print(f"Volumen actualizado: Lado = {lado:.2f} → Volumen = {volumen:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")


def eliminar_volumen():
    """Elimina un registro"""
    leer_volumenes()
    if len(volumenes) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(volumenes):
            eliminado = volumenes.pop(pos)
            print(f"Registro eliminado: Lado = {eliminado[0]:.2f}, Volumen = {eliminado[1]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - VOLUMEN DE UN CUBO =====")
        print("1. Crear (calcular y guardar volumen)")
        print("2. Leer (mostrar volúmenes guardados - solo lectura)")
        print("3. Actualizar (modificar un registro)")
        print("4. Eliminar (borrar un registro)")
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
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----


menu()
