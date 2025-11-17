# Lista donde se guardarán las respuestas
respuestas = []

def agregar_respuesta(cliente, puntuacion, comentario):
    """Agrega una respuesta de encuesta a la lista."""
    respuesta = (cliente, puntuacion, comentario)
    respuestas.append(respuesta)
    print(f"Respuesta registrada: {respuesta}")

def calcular_media_satisfaccion():
    """Calcula y devuelve la media de las puntuaciones."""
    if not respuestas:
        print("No hay respuestas registradas.")
        return

    total = sum(r[1] for r in respuestas)
    media = total / len(respuestas)
    print(f"\nMedia de satisfacción: {media:.2f}")

def comentarios_negativos():
    """Muestra los comentarios con puntuación menor a 5."""
    negativos = [r for r in respuestas if r[1] < 5]

    print("\nComentarios negativos:")
    if not negativos:
        print("No hubo comentarios negativos.")
        return

    for cliente, puntuacion, comentario in negativos:
        print(f"- {cliente} (Puntuación: {puntuacion}): {comentario}")

# Ejemplo de uso:
agregar_respuesta("Carlos", 8, "Buen servicio.")
agregar_respuesta("Ana", 4, "Esperé demasiado.")
agregar_respuesta("Luis", 2, "Muy mala atención.")
agregar_respuesta("María", 9, "Excelente.")

calcular_media_satisfaccion()
comentarios_negativos()