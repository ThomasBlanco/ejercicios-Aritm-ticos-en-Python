# ----------------------------------------
# PROGRAMA CRUD: Calcular el cuadrado de un número
# ----------------------------------------

# Lista para almacenar los resultados
resultados = []

# ---- FUNCIONES CRUD ----

def crear():
    """Pide un número y calcula su cuadrado"""
    try:
        num = float(input("Ingrese un número: "))
        cuadrado = num * num
        resultados.append((num, cuadrado))
        print(f"El cuadrado de {num:.2f} es {cuadrado:.2f}")
    except ValueError:
        print("Error: ingrese un número válido.")

def leer():
    """Muestra los resultados almacenados"""
    print("\n=== REGISTROS (SOLO LECTURA) ===")
    if len(resultados) == 0:
        print("No hay cálculos registrados.")
    else:
        for i, (num, cuadrado) in enumerate(resultados):
            print(f"{i+1}. {num:.2f}² = {cuadrado:.2f}")

def actualizar():
    """Modifica un cálculo existente"""
    leer()
    if len(resultados) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(resultados):
            num = float(input("Ingrese el nuevo número: "))
            cuadrado = num * num
            resultados[pos] = (num, cuadrado)
            print(f"Actualizado: {num:.2f}² = {cuadrado:.2f}")
        else:
            print("Posición inválida.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un cálculo guardado"""
    leer()
    if len(resultados) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(resultados):
            eliminado = resultados.pop(pos)
            print(f"Eliminado: {eliminado[0]:.2f}² = {eliminado[1]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - CUADRADO DE UN NÚMERO =====")
        print("1. Crear (calcular cuadrado)")
        print("2. Leer (ver resultados)")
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
            print("Opción inválida. Intente de nuevo.")

# ---- EJECUCIÓN ----
menu()
