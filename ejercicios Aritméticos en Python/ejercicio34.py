# ----------------------------------------
# PROGRAMA CRUD: Calcular el 10% de descuento de un artículo
# ----------------------------------------

# Lista para almacenar resultados
descuentos = []

# ---- FUNCIONES CRUD ----

def crear():
    """Crea un nuevo cálculo de descuento"""
    try:
        precio = float(input("Ingrese el precio del artículo: "))
        descuento = precio * 0.10
        total = precio - descuento
        descuentos.append((precio, descuento, total))
        print(f"Precio: ${precio:.2f} | Descuento: ${descuento:.2f} | Total a pagar: ${total:.2f}")
    except ValueError:
        print("Error: ingrese un número válido.")

def leer():
    """Muestra todos los cálculos guardados"""
    print("\n=== REGISTROS DE DESCUENTOS ===")
    if len(descuentos) == 0:
        print("No hay registros disponibles.")
    else:
        for i, (precio, descuento, total) in enumerate(descuentos):
            print(f"{i+1}. Precio: ${precio:.2f} | Descuento: ${descuento:.2f} | Total: ${total:.2f}")

def actualizar():
    """Permite modificar un cálculo existente"""
    leer()
    if len(descuentos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(descuentos):
            precio = float(input("Ingrese el nuevo precio del artículo: "))
            descuento = precio * 0.10
            total = precio - descuento
            descuentos[pos] = (precio, descuento, total)
            print(f"Actualizado: Precio: ${precio:.2f} | Descuento: ${descuento:.2f} | Total: ${total:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro existente"""
    leer()
    if len(descuentos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(descuentos):
            eliminado = descuentos.pop(pos)
            print(f"Eliminado: Precio: ${eliminado[0]:.2f} | Descuento: ${eliminado[1]:.2f} | Total: ${eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - CÁLCULO DEL 10% DE DESCUENTO =====")
        print("1. Crear (calcular descuento)")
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
