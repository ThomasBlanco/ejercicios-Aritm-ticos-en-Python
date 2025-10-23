# ----------------------------------------
# PROGRAMA CRUD: Verificar si un número es múltiplo de otro
# ----------------------------------------

# Lista para almacenar los resultados
multiplos = []

# ---- FUNCIONES CRUD ----

def crear():
    """Crea un nuevo registro y determina si un número es múltiplo de otro"""
    try:
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        if num2 == 0:
            print("Error: no se puede dividir entre cero.")
            return
        if num1 % num2 == 0:
            resultado = f"{num1} es múltiplo de {num2}"
        else:
            resultado = f"{num1} NO es múltiplo de {num2}"
        multiplos.append((num1, num2, resultado))
        print("Resultado:", resultado)
    except ValueError:
        print("Error: ingrese solo números enteros.")

def leer():
    """Muestra todos los resultados almacenados"""
    print("\n=== REGISTROS DE MÚLTIPLOS ===")
    if len(multiplos) == 0:
        print("No hay registros disponibles.")
    else:
        for i, (num1, num2, resultado) in enumerate(multiplos):
            print(f"{i+1}. {resultado} (numeros: {num1}, {num2})")

def actualizar():
    """Permite modificar un cálculo existente"""
    leer()
    if len(multiplos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(multiplos):
            num1 = int(input("Ingrese el nuevo primer número: "))
            num2 = int(input("Ingrese el nuevo segundo número: "))
            if num2 == 0:
                print("Error: no se puede dividir entre cero.")
                return
            if num1 % num2 == 0:
                resultado = f"{num1} es múltiplo de {num2}"
            else:
                resultado = f"{num1} NO es múltiplo de {num2}"
            multiplos[pos] = (num1, num2, resultado)
            print("Actualizado:", resultado)
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro del arreglo"""
    leer()
    if len(multiplos) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(multiplos):
            eliminado = multiplos.pop(pos)
            print(f"Eliminado: {eliminado[2]}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - VERIFICAR MÚLTIPLOS =====")
        print("1. Crear (verificar múltiplo)")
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
