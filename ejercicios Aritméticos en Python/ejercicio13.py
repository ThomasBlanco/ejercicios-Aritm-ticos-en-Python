# ----------------------------------------
# PROGRAMA CRUD: Volumen de una Pirámide Rectangular
# ----------------------------------------

# Lista para almacenar los volúmenes calculados
volumenes = []

# ---- FUNCIONES CRUD ----


def crear_volumen():
    """Crea un nuevo registro (calcula el volumen de una pirámide)"""
    try:
        longitud = float(input("Ingrese la longitud de la base: "))
        ancho = float(input("Ingrese el ancho de la base: "))
        altura = float(input("Ingrese la altura de la pirámide: "))
        volumen = (longitud * ancho * altura) / 3
        volumenes.append((longitud, ancho, altura, volumen))
        print(f"Volumen calculado y guardado: {volumen:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")


def leer_volumenes():
    """Muestra los registros guardados"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(volumenes) == 0:
        print("No hay volúmenes registrados.")
    else:
        for i, (l, a, h, v) in enumerate(volumenes):
            print(f"{i+1}. Base: {l:.2f} x {a:.2f}, Altura: {h:.2f} → Volumen: {v:.2f}")


def actualizar_volumen():
    """Actualiza un registro existente"""
    leer_volumenes()
    if len(volumenes) == 0:
        return
    try:
        pos = int(input("Ingrese el número del volumen a actualizar: ")) - 1
        if 0 <= pos < len(volumenes):
            longitud = float(input("Ingrese la nueva longitud de la base: "))
            ancho = float(input("Ingrese el nuevo ancho de la base: "))
            altura = float(input("Ingrese la nueva altura: "))
            nuevo_volumen = (longitud * ancho * altura) / 3
            volumenes[pos] = (longitud, ancho, altura, nuevo_volumen)
            print(f"Volumen actualizado: {nuevo_volumen:.2f}")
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
        pos = int(input("Ingrese el número del volumen a eliminar: ")) - 1
        if 0 <= pos < len(volumenes):
            eliminado = volumenes.pop(pos)
            print(f"Registro eliminado: Base {eliminado[0]:.2f}x{eliminado[1]:.2f}, Altura {eliminado[2]:.2f}, Volumen {eliminado[3]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - VOLUMEN DE UNA PIRÁMIDE =====")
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
