# ----------------------------------------
# PROGRAMA CRUD: SUMA DE DOS NÚMEROS
# ----------------------------------------

# Lista para almacenar las sumas realizadas
sumas = []

# ---- FUNCIONES CRUD ----


def crear_suma():
    """Crea una nueva suma"""
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        resultado = num1 + num2
        sumas.append((num1, num2, resultado))
        print(f"Suma guardada: {num1:.2f} + {num2:.2f} = {resultado:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")


def leer_sumas():
    """Muestra todas las sumas guardadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(sumas) == 0:
        print("No hay sumas registradas.")
    else:
        for i, (num1, num2, resultado) in enumerate(sumas):
            print(f"{i+1}. {num1:.2f} + {num2:.2f} = {resultado:.2f}")


def actualizar_suma():
    """Actualiza una suma existente"""
    leer_sumas()
    if len(sumas) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la suma a actualizar: ")) - 1
        if 0 <= pos < len(sumas):
            num1 = float(input("Ingrese el nuevo primer número: "))
            num2 = float(input("Ingrese el nuevo segundo número: "))
            resultado = num1 + num2
            sumas[pos] = (num1, num2, resultado)
            print(f"Suma actualizada: {num1:.2f} + {num2:.2f} = {resultado:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")


def eliminar_suma():
    """Elimina un registro de suma"""
    leer_sumas()
    if len(sumas) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la suma a eliminar: ")) - 1
        if 0 <= pos < len(sumas):
            eliminado = sumas.pop(pos)
            print(f"Suma eliminada: {eliminado[0]:.2f} + {eliminado[1]:.2f} = {eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----


def menu():
    while True:
        print("\n===== MENÚ CRUD - SUMA DE DOS NÚMEROS =====")
        print("1. Crear (ingresar y sumar)")
        print("2. Leer (mostrar sumas - solo lectura)")
        print("3. Actualizar (modificar una suma)")
        print("4. Eliminar (borrar una suma)")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_suma()
        elif opcion == "2":
            leer_sumas()
        elif opcion == "3":
            actualizar_suma()
        elif opcion == "4":
            eliminar_suma()
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----


menu()
