# ----------------------------------------
# PROGRAMA CRUD: Calcular el 5% de interés sobre una cuenta
# ----------------------------------------

# Lista para almacenar resultados
intereses = []

# ---- FUNCIONES CRUD ----

def crear():
    """Crea un nuevo cálculo de interés"""
    try:
        saldo = float(input("Ingrese la cantidad de dinero en la cuenta: "))
        interes = saldo * 0.05
        total = saldo + interes
        intereses.append((saldo, interes, total))
        print(f"Saldo: ${saldo:.2f} | Interés (5%): ${interes:.2f} | Total con interés: ${total:.2f}")
    except ValueError:
        print("Error: ingrese un número válido.")

def leer():
    """Muestra todos los cálculos guardados"""
    print("\n=== REGISTROS DE CÁLCULOS DE INTERÉS ===")
    if len(intereses) == 0:
        print("No hay registros disponibles.")
    else:
        for i, (saldo, interes, total) in enumerate(intereses):
            print(f"{i+1}. Saldo: ${saldo:.2f} | Interés: ${interes:.2f} | Total: ${total:.2f}")

def actualizar():
    """Permite modificar un cálculo existente"""
    leer()
    if len(intereses) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a actualizar: ")) - 1
        if 0 <= pos < len(intereses):
            saldo = float(input("Ingrese el nuevo saldo: "))
            interes = saldo * 0.05
            total = saldo + interes
            intereses[pos] = (saldo, interes, total)
            print(f"Actualizado: Saldo: ${saldo:.2f} | Interés: ${interes:.2f} | Total: ${total:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

def eliminar():
    """Elimina un registro existente"""
    leer()
    if len(intereses) == 0:
        return
    try:
        pos = int(input("Ingrese el número del registro a eliminar: ")) - 1
        if 0 <= pos < len(intereses):
            eliminado = intereses.pop(pos)
            print(f"Eliminado: Saldo: ${eliminado[0]:.2f} | Interés: ${eliminado[1]:.2f} | Total: ${eliminado[2]:.2f}")
        else:
            print("Posición fuera de rango.")
    except ValueError:
        print("Entrada inválida.")

# ---- MENÚ PRINCIPAL ----

def menu():
    while True:
        print("\n===== MENÚ CRUD - CÁLCULO DEL 5% DE INTERÉS =====")
        print("1. Crear (calcular interés)")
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
