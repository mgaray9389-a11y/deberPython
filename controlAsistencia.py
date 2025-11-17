from datetime import datetime

# Conjunto para guardar asistentes únicos
asistentes = set()

# Diccionario para guardar hora de ingreso
registro_horas = {}

def registrar_asistencia(nombre):
    """Registra la asistencia de una persona con su hora de ingreso."""
    if nombre in asistentes:
        print(f"{nombre} ya registró asistencia anteriormente.")
    else:
        hora_actual = datetime.now().strftime("%H:%M:%S")
        asistentes.add(nombre)
        registro_horas[nombre] = hora_actual
        print(f"Asistencia registrada: {nombre} a las {hora_actual}")

def verificar_asistencia(nombre):
    """Verifica si la persona ya asistió."""
    if nombre in asistentes:
        print(f"{nombre} ya asistió. Hora de ingreso: {registro_horas[nombre]}")
    else:
        print(f"{nombre} aún no ha registrado asistencia.")

def mostrar_total_asistentes():
    """Muestra el número total de asistentes únicos."""
    print(f"Total de asistentes únicos: {len(asistentes)}")

def mostrar_registros():
    """Muestra todos los registros con su hora de ingreso."""
    print("\nListado de registros:")
    for nombre, hora in registro_horas.items():
        print(f"- {nombre} ingresó a las {hora}")
    print()
        

# Ejemplo de uso:
registrar_asistencia("Ana Torres")
registrar_asistencia("Carlos López")
registrar_asistencia("Ana Torres")  # Intento duplicado

verificar_asistencia("Ana Torres")
verificar_asistencia("Luis Contreras")

mostrar_total_asistentes()
mostrar_registros()
