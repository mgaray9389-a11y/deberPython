# Lista que funcionará como la cola de pacientes
cola_pacientes = []

def agregar_paciente(nombre, edad, especialidad):
    """Agrega un paciente al final de la cola."""
    paciente = (nombre, edad, especialidad)
    cola_pacientes.append(paciente)
    print(f"Paciente agregado: {paciente}")

def atender_paciente():
    """Atiende al primer paciente en la cola."""
    if cola_pacientes:
        paciente = cola_pacientes.pop(0)
        print(f"Atendiendo a: {paciente}")
    else:
        print("No hay pacientes en espera.")

def mostrar_pacientes():
    """Muestra todos los pacientes en espera."""
    if cola_pacientes:
        print("\nPacientes en espera:")
        for i, paciente in enumerate(cola_pacientes, start=1):
            print(f"{i}. Nombre: {paciente[0]}, Edad: {paciente[1]}, Especialidad: {paciente[2]}")
    else:
        print("No hay pacientes en la cola.\n")


# Ejemplo de uso
agregar_paciente("Juan Pérez", 45, "Cardiología")
agregar_paciente("Ana Gómez", 30, "Pediatría")
agregar_paciente("Carlos Ruiz", 60, "Dermatología")

mostrar_pacientes()

atender_paciente()
mostrar_pacientes()