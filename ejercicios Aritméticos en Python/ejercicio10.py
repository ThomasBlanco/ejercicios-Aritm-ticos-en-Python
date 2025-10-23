# ----------------------------------------
# PROGRAMA CRUD: Volumen de un Prisma Rectangular
# ----------------------------------------

# Lista para almacenar los volúmenes calculados
volumenes = []

# ---- FUNCIONES CRUD ----


def crear_volumen():
    """Crea un nuevo registro (calcula el volumen de un prisma rectangular)"""
    try:
        longitud = float(input("Ingrese la longitud del prisma: "))
        ancho = float(input("Ingrese el ancho del prisma: "))
        altura = float(input("Ingrese la altura del prisma: "))
        volumen = longitud * ancho * altura
        volumenes.append(volumen)
        print(f"Volumen calculado y guardado: {volumen:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")


def leer_volumenes():
    """Muestra los volúmenes guardados (solo lectura)"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(volumenes) == 0:
        print("No hay volúmenes registrados.")
    else:
        for i, v in enumerate(volumenes):
            print(f"{i+1}. Volumen registrado: {v:.2f}")


def actualizar_volumen():
    """Actualiza un volumen existente"""
    leer_volumenes()
    if len(volumenes) == 0:
        return
    try:
        pos = int(input("Ingrese el número del volumen a actualizar: ")) - 1
        if 0 <= pos < len(volumenes):
            longitud = float(input("Ingrese la nueva longitud: "))
            ancho = float(input("Ingrese el nuevo ancho: "))
            altura = float(input("Ingrese la nueva altura: "))
            nuevo_volumen = longitud * ancho * altura
            volumenes[pos] = nuevo_volumen
            print(f"Volumen actualizado correctamente: {nuevo_volumen:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")


def eliminar_volumen():
    """Elimina un registro de volumen"""
    leer_volumenes()
    if len(volumenes) == 0:
        return
    try:
        pos = int(input("Ingrese el número del volumen a eliminar: ")) - 1
        if 0 <= pos < len(volumenes):
            eliminado = volumenes.pop(pos)
            print(f"Volumen eliminado: {eliminado:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida. Use números.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - VOLUMEN DE PRISMA RECTANGULAR =====")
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
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----


menu()
