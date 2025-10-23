# ----------------------------------------
# PROGRAMA CRUD: Determinar si un número es par o impar
# ----------------------------------------

# Lista para almacenar los resultados
numeros = []

# ---- FUNCIONES CRUD ----

def crear():
    """Pide un número y determina si es par o impar"""
    try:
        num = int(input("Ingrese un número: "))
        if num % 2 == 0:
            tipo = "Par"
        else:
            tipo = "Impar"
        numeros.append((num, tipo))
        print(f"El número {num} es {tipo}.")
    except ValueError:
        print("Error: debe ingresar un número entero válido.")

def leer():
    """Muestra todos los resultados registrados"""
    print("\n=== REGISTROS (SOLO LECTURA) ===")
    if len(numeros) == 0:
        print("No hay números registrados.")
    else:
        for i, (num, tipo) in enumerate(numeros):
            print(f"{i+1}. Número: {num} → {tipo}")

def actualizar():
    """Permite modificar un registro existente"""
    leer()
    if len(numeros) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(numeros):
            num = int(input("Ingrese el nuevo número: "))
            tipo = "Par" if num % 2 == 0 else "Impar"
            numeros[pos] = (num, tipo)
            print(f"Actualizado: {num} es {tipo}.")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro guardado"""
    leer()
    if len(numeros) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(numeros):
            eliminado = numeros.pop(pos)
            print(f"Registro eliminado: {eliminado[0]} → {eliminado[1]}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - NÚMERO PAR O IMPAR =====")
        print("1. Crear (verificar número)")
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
