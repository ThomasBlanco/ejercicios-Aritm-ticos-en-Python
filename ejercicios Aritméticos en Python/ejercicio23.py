# ----------------------------------------
# PROGRAMA CRUD: PRODUCTO DE DOS NÚMEROS
# ----------------------------------------

# Lista para almacenar los productos realizados
productos = []

# ---- FUNCIONES CRUD ----

def crear_producto():
    """Crea una nueva multiplicación"""
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        resultado = num1 * num2
        productos.append((num1, num2, resultado))
        print(f"Producto guardado: {num1:.2f} × {num2:.2f} = {resultado:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")

def leer_productos():
    """Muestra todas las multiplicaciones guardadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(productos) == 0:
        print("No hay productos registrados.")
    else:
        for i, (num1, num2, resultado) in enumerate(productos):
            print(f"{i+1}. {num1:.2f} × {num2:.2f} = {resultado:.2f}")

def actualizar_producto():
    """Actualiza una multiplicación existente"""
    leer_productos()
    if len(productos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(productos):
            num1 = float(input("Ingrese el nuevo primer número: "))
            num2 = float(input("Ingrese el nuevo segundo número: "))
            resultado = num1 * num2
            productos[pos] = (num1, num2, resultado)
            print(f"Producto actualizado: {num1:.2f} × {num2:.2f} = {resultado:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar_producto():
    """Elimina un registro de multiplicación"""
    leer_productos()
    if len(productos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(productos):
            eliminado = productos.pop(pos)
            print(f"Producto eliminado: {eliminado[0]:.2f} × {eliminado[1]:.2f} = {eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - PRODUCTO DE DOS NÚMEROS =====")
        print("1. Crear (ingresar y multiplicar)")
        print("2. Leer (mostrar productos - solo lectura)")
        print("3. Actualizar (modificar una multiplicación)")
        print("4. Eliminar (borrar una multiplicación)")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_producto()
        elif opcion == "2":
            leer_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----
menu()
