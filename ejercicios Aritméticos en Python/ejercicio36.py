# ----------------------------------------
# PROGRAMA CRUD: Calcular el cociente de la división entera
# ----------------------------------------

# Lista para almacenar resultados
divisiones = []

# ---- FUNCIONES CRUD ----

def crear():
    """Crea un nuevo cálculo de división entera"""
    try:
        num1 = int(input("Ingrese el primer número (dividendo): "))
        num2 = int(input("Ingrese el segundo número (divisor): "))
        if num2 == 0:
            print("Error: no se puede dividir entre cero.")
            return
        cociente = num1 // num2
        divisiones.append((num1, num2, cociente))
        print(f"{num1} ÷ {num2} = {cociente} (división entera)")
    except ValueError:
        print("Error: ingrese solo números enteros.")

def leer():
    """Muestra todos los cálculos guardados"""
    print("\n=== REGISTROS DE DIVISIONES ENTERAS ===")
    if len(divisiones) == 0:
        print("No hay registros disponibles.")
    else:
        for i, (num1, num2, cociente) in enumerate(divisiones):
            print(f"{i+1}. {num1} ÷ {num2} = {cociente}")

def actualizar():
    """Permite modificar un cálculo existente"""
    leer()
    if len(divisiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(divisiones):
            num1 = int(input("Ingrese el nuevo primer número (dividendo): "))
            num2 = int(input("Ingrese el nuevo segundo número (divisor): "))
            if num2 == 0:
                print("Error: no se puede dividir entre cero.")
                return
            cociente = num1 // num2
            divisiones[pos] = (num1, num2, cociente)
            print(f"Actualizado: {num1} ÷ {num2} = {cociente}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro existente"""
    leer()
    if len(divisiones) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(divisiones):
            eliminado = divisiones.pop(pos)
            print(f"Eliminado: {eliminado[0]} ÷ {eliminado[1]} = {eliminado[2]}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - DIVISIÓN ENTERA =====")
        print("1. Crear (calcular cociente)")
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
