# ----------------------------------------
# PROGRAMA CRUD: Residuo de una división
# ----------------------------------------

# Lista para almacenar los resultados
residuos = []

# ---- FUNCIONES CRUD ----

def crear():
    """Pide dos números y calcula el residuo (módulo)"""
    try:
        num1 = float(input("Ingrese el primer número (dividendo): "))
        num2 = float(input("Ingrese el segundo número (divisor): "))
        if num2 == 0:
            print("Error: no se puede dividir entre cero.")
            return
        resultado = num1 % num2
        residuos.append((num1, num2, resultado))
        print(f"El residuo de {num1:.2f} ÷ {num2:.2f} es {resultado:.2f}")
    except ValueError:
        print("Error: ingrese solo números válidos.")

def leer():
    """Muestra todos los cálculos realizados"""
    print("\n=== REGISTROS (SOLO LECTURA) ===")
    if len(residuos) == 0:
        print("No hay registros de residuos.")
    else:
        for i, (num1, num2, resultado) in enumerate(residuos):
            print(f"{i+1}. {num1:.2f} % {num2:.2f} = {resultado:.2f}")

def actualizar():
    """Permite modificar un cálculo existente"""
    leer()
    if len(residuos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(residuos):
            num1 = float(input("Ingrese el nuevo primer número: "))
            num2 = float(input("Ingrese el nuevo segundo número: "))
            if num2 == 0:
                print("Error: no se puede dividir entre cero.")
                return
            resultado = num1 % num2
            residuos[pos] = (num1, num2, resultado)
            print(f"Actualizado: {num1:.2f} % {num2:.2f} = {resultado:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un cálculo guardado"""
    leer()
    if len(residuos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(residuos):
            eliminado = residuos.pop(pos)
            print(f"Eliminado: {eliminado[0]:.2f} % {eliminado[1]:.2f} = {eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - RESIDUO DE UNA DIVISIÓN =====")
        print("1. Crear (calcular residuo)")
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
