citas = []

def agregar_cita():
    print("\n--- AGREGAR NUEVA CITA ---")
    nombre = input("Nombre del paciente: ").strip()
    fecha = input("Fecha (dd/mm/aaaa): ").strip()
    hora = input("Hora (HH:MM): ").strip()

    print("Tipos de cita disponibles:")
    print("1. General")
    print("2. Especialista")
    print("3. Urgencia")
    opcion = input("Seleccione el tipo (1-3): ").strip()

    # SELECT CASE TIPO
    match opcion:
        case "1":
            tipo = "General"
        case "2":
            tipo = "Especialista"
        case "3":
            tipo = "Urgencia"
        case _:
            print("Opción no válida. Se asignará 'General' por defecto.")
            tipo = "General"

    cita = {"nombre": nombre, "fecha": fecha, "hora": hora, "tipo": tipo}
    citas.append(cita)
    print(f"Cita para {nombre} agregada exitosamente.\n")

def ver_citas():
    print("\n--- LISTADO DE CITAS ---")
    if not citas:
        print("No hay citas registradas.\n")
        return

    for i, cita in enumerate(citas, 1):
        print(f"{i}. {cita['nombre']} | {cita['fecha']} | {cita['hora']} | {cita['tipo']}")
    print()

def verificar_disponibilidad():
    print("\n--- VERIFICAR DISPONIBILIDAD ---")
    fecha = input("Fecha a consultar (dd/mm/aaaa): ").strip()
    hora = input("Hora a consultar (HH:MM): ").strip()

    disponible = True
    for cita in citas:
        if cita['fecha'] == fecha and cita['hora'] == hora:
            disponible = False
            break

    if disponible:
        print(f"El horario {fecha} a las {hora} está DISPONIBLE.\n")
    else:
        print(f"El horario {fecha} a las {hora} NO está disponible.\n")

def menu():
    while True:
        print("===== MENÚ PRINCIPAL =====")
        print("1. Agregar cita")
        print("2. Ver todas las citas")
        print("3. Verificar disponibilidad")
        print("4. Salir")

        opcion = input("Seleccione una opción: ").strip()

        match opcion:
            case "1":
                agregar_cita()
            case "2":
                ver_citas()
            case "3":
                verificar_disponibilidad()
            case "4":
                print("Saliendo del sistema...")
                break
            case _:
                print("Opción inválida. Intente de nuevo.\n")

if __name__ == "__main__":
    menu() 