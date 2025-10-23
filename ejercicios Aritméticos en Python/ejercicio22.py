# ----------------------------------------
# PROGRAMA CRUD: RESTA DE DOS NÚMEROS
# ----------------------------------------

# Lista para almacenar las restas realizadas
restas = []

# ---- FUNCIONES CRUD ----

def crear_resta():
    """Crea una nueva resta"""
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        resultado = num1 - num2
        restas.append((num1, num2, resultado))
        print(f"Resta guardada: {num1:.2f} - {num2:.2f} = {resultado:.2f}")
    except ValueError:
        print("Error: debe ingresar números válidos.")

def leer_restas():
    """Muestra todas las restas guardadas"""
    print("\n=== LECTURA (SOLO VER, NO EDITAR) ===")
    if len(restas) == 0:
        print("No hay restas registradas.")
    else:
        for i, (num1, num2, resultado) in enumerate(restas):
            print(f"{i+1}. {num1:.2f} - {num2:.2f} = {resultado:.2f}")

def actualizar_resta():
    """Actualiza una resta existente"""
    leer_restas()
    if len(restas) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la resta a actualizar: ")) - 1
        if 0 <= pos < len(restas):
            num1 = float(input("Ingrese el nuevo primer número: "))
            num2 = float(input("Ingrese el nuevo segundo número: "))
            resultado = num1 - num2
            restas[pos] = (num1, num2, resultado)
            print(f"Resta actualizada: {num1:.2f} - {num2:.2f} = {resultado:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar_resta():
    """Elimina un registro de resta"""
    leer_restas()
    if len(restas) == 0:
        return
    try:
        pos = int(input("Ingrese el número de la resta a eliminar: ")) - 1
        if 0 <= pos < len(restas):
            eliminado = restas.pop(pos)
            print(f"Resta eliminada: {eliminado[0]:.2f} - {eliminado[1]:.2f} = {eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - RESTA DE DOS NÚMEROS =====")
        print("1. Crear (ingresar y restar)")
        print("2. Leer (mostrar restas - solo lectura)")
        print("3. Actualizar (modificar una resta)")
        print("4. Eliminar (borrar una resta)")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_resta()
        elif opcion == "2":
            leer_restas()
        elif opcion == "3":
            actualizar_resta()
        elif opcion == "4":
            eliminar_resta()
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

# ---- EJECUTAR EL PROGRAMA ----
menu()
