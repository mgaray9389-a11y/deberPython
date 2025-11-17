# Diccionario del inventario: producto -> cantidad
inventario = {
    "manzanas": 10,
    "naranjas": 5,
    "leche": 2,
    "arroz": 0
}

# Conjunto para productos agotados
agotados = set()

def vender_producto(producto, cantidad):
    """Vende una cantidad de un producto, actualizando inventario y agotados."""
    if producto not in inventario:
        print(f"El producto '{producto}' no existe en el inventario.")
        return

    if inventario[producto] <= 0:
        print(f"No hay stock de '{producto}' para vender.")
        agotados.add(producto)
        return

    if cantidad > inventario[producto]:
        print(f"No hay suficiente stock de '{producto}'. Stock actual: {inventario[producto]}")
        return

    inventario[producto] -= cantidad
    print(f"Venta realizada: {cantidad} de '{producto}'")

    # Si se agota, agregar al conjunto de agotados
    if inventario[producto] == 0:
        agotados.add(producto)
        print(f"⚠ El producto '{producto}' se ha agotado.")

def mostrar_inventario():
    """Muestra todos los productos con sus cantidades."""
    print("\nInventario actual:")
    for producto, cantidad in inventario.items():
        estado = "AGOTADO" if cantidad == 0 else "Disponible"
        print(f"- {producto}: {cantidad} ({estado})")
    print()

def mostrar_agotados():
    """Muestra únicamente los productos agotados."""
    if agotados:
        print("Productos agotados:", ", ".join(agotados))
    else:
        print("No hay productos agotados.")

# Ejemplo de uso:
vender_producto("manzanas", 3)
vender_producto("leche", 2)
vender_producto("arroz", 1)  # Ya estaba en cero
vender_producto("naranjas", 5)

mostrar_inventario()
mostrar_agotados()