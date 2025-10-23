# ----------------------------------------
# PROGRAMA CRUD: Calcular el promedio de dos números (3 arreglos)
# ----------------------------------------

# Arreglos para almacenar datos
numeros1 = []     # Guarda el primer número
numeros2 = []     # Guarda el segundo número
promedios = []    # Guarda los resultados del promedio

# ---- FUNCIONES CRUD ----

def crear():
    """Crea un nuevo registro y calcula el promedio de dos números"""
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))

        promedio = (num1 + num2) / 2

        numeros1.append(num1)
        numeros2.append(num2)
        promedios.append(promedio)

        print(f"Promedio de {num1} y {num2} = {promedio}")
    except ValueError:
        print("Error: ingrese solo números válidos.")

def leer():
    """Muestra los registros guardados"""
    print("\n=== REGISTROS DE PROMEDIOS ===")
    if len(promedios) == 0:
        print("No hay registros guardados.")
    else:
        for i in range(len(promedios)):
            print(f"{i+1}. Promedio de {numeros1[i]} y {numeros2[i]} = {promedios[i]}")

def actualizar():
    """Permite modificar un registro existente"""
    leer()
    if len(promedios) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(promedios):
            num1 = float(input("Ingrese el nuevo primer número: "))
            num2 = float(input("Ingrese el nuevo segundo número: "))
            promedio = (num1 + num2) / 2

            numeros1[pos] = num1
            numeros2[pos] = num2
            promedios[pos] = promedio

            print(f"Registro actualizado: Promedio de {num1} y {num2} = {promedio}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro"""
    leer()
    if len(promedios) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(promedios):
            print(f"Eliminado: Promedio de {numeros1[pos]} y {numeros2[pos]} = {promedios[pos]}")
            numeros1.pop(pos)
            numeros2.pop(pos)
            promedios.pop(pos)
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - PROMEDIO DE DOS NÚMEROS (3 arreglos) =====")
        print("1. Crear (calcular promedio)")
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
