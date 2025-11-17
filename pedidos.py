# Lista donde se guardarán los pedidos activos
pedidos = []

def agregar_pedido(mesa, platos, total):
    """Agrega un nuevo pedido a la lista."""
    pedido = {
        "mesa": mesa,
        "platos": platos,
        "total": total
    }
    pedidos.append(pedido)
    print(f"Pedido agregado: Mesa {mesa} | Platos: {platos} | Total: ${total}")

def entregar_pedido(mesa):
    """Marca un pedido como entregado y lo elimina de la lista."""
    for pedido in pedidos:
        if pedido["mesa"] == mesa:
            pedidos.remove(pedido)
            print(f"Pedido de la mesa {mesa} ha sido entregado y eliminado.")
            return

    print(f"No existe un pedido activo para la mesa {mesa}.")

def mostrar_pedidos():
    """Muestra todos los pedidos pendientes."""
    print("\nPedidos pendientes:")
    if not pedidos:
        print("No hay pedidos activos.")
        return

    for pedido in pedidos:
        print(f"- Mesa {pedido['mesa']}: Platos {pedido['platos']} | Total: ${pedido['total']}")
    print()


# Ejemplo de uso:
agregar_pedido(1, ["Pizza", "Gaseosa"], 18.50)
agregar_pedido(3, ["Hamburguesa", "Papas", "Café"], 22.00)
agregar_pedido(2, ["Ensalada"], 8.25)

mostrar_pedidos()

entregar_pedido(3)

mostrar_pedidos()