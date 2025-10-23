# ----------------------------------------
# PROGRAMA CRUD: VOLUMEN DE UN PRISMA TRIANGULAR
# ----------------------------------------

# Lista para almacenar los volúmenes calculados
volumenes_prisma = []

# ---- FUNCIONES CRUD ----


def crear_volumen():
    """Crea un nuevo registro de volumen de prisma triangular"""
    try:
        base = float(input("Ingrese la longitud de la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        largo = float(input("Ingrese la longitud (ancho) del prisma: "))

        # Fórmula: volumen = (1/2 * base * altura) * largo
        volumen = (0.5 * base * altura) * largo
        volumenes_prisma.append((base, altura, largo, volumen))
        print(f"Volumen guardado: Base={base:.2f}, Altura={altura:.2f}, Largo={largo:.2f} → Volumen={volumen:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")


def leer_volumenes():
    """Muestra todos los registros guardados"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(volumenes_prisma) == 0:
        print("No hay registros guardados.")
    else:
        for i, (base, altura, largo, volumen) in enumerate(volumenes_prisma):
            print(f"{i+1}. Base={base:.2f}, Altura={altura:.2f}, Largo={largo:.2f} → Volumen={volumen:.2f}")


def actualizar_volumen():
    """Actualiza un registro existente"""
    leer_volumenes()
    if len(volumenes_prisma) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(volumenes_prisma):
            base = float(input("Ingrese la nueva base: "))
            altura = float(input("Ingrese la nueva altura: "))
            largo = float(input("Ingrese el nuevo largo: "))
            volumen = (0.5 * base * altura) * largo
            volumenes_prisma[pos] = (base, altura, largo, volumen)
            print(f"Registro actualizado: Base={base:.2f}, Altura={altura:.2f}, Largo={largo:.2f} → Volumen={volumen:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")


def eliminar_volumen():
    """Elimina un registro existente"""
    leer_volumenes()
    if len(volumenes_prisma) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(volumenes_prisma):
            eliminado = volumenes_prisma.pop(pos)
            print(f"Registro eliminado: Base={eliminado[0]:.2f}, Altura={eliminado[1]:.2f}, Largo={eliminado[2]:.2f} → Volumen={eliminado[3]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - VOLUMEN DE UN PRISMA TRIANGULAR =====")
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
