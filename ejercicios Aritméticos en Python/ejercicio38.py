# ----------------------------------------
# PROGRAMA CRUD: Determinar el mayor de dos números
# ----------------------------------------

# Arreglo para guardar los resultados
mayores = []

# ---- FUNCIONES CRUD ----

def crear():
    """Crea un nuevo registro y determina el mayor entre dos números"""
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))

        # Determinar el mayor utilizando operaciones aritméticas
        diferencia = num1 - num2
        if diferencia > 0:
            resultado = f"El mayor es {num1}"
        elif diferencia < 0:
            resultado = f"El mayor es {num2}"
        else:
            resultado = "Ambos números son iguales"

        mayores.append((num1, num2, resultado))
        print("Resultado:", resultado)
    except ValueError:
        print("Error: ingrese solo números válidos.")

def leer():
    """Muestra los registros guardados"""
    print("\n=== REGISTROS DE MAYORES ===")
    if len(mayores) == 0:
        print("No hay registros guardados.")
    else:
        for i, (num1, num2, resultado) in enumerate(mayores):
            print(f"{i+1}. {resultado} (números: {num1}, {num2})")

def actualizar():
    """Permite modificar un registro"""
    leer()
    if len(mayores) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(mayores):
            num1 = float(input("Ingrese el nuevo primer número: "))
            num2 = float(input("Ingrese el nuevo segundo número: "))
            diferencia = num1 - num2
            if diferencia > 0:
                resultado = f"El mayor es {num1}"
            elif diferencia < 0:
                resultado = f"El mayor es {num2}"
            else:
                resultado = "Ambos números son iguales"
            mayores[pos] = (num1, num2, resultado)
            print("Actualizado:", resultado)
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro"""
    leer()
    if len(mayores) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(mayores):
            eliminado = mayores.pop(pos)
            print(f"Eliminado: {eliminado[2]}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - MAYOR DE DOS NÚMEROS =====")
        print("1. Crear (determinar el mayor)")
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
