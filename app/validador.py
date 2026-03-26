def validar_pedido(pedido: dict) -> bool:
    if "items" not in pedido or len(pedido["items"]) == 0:
        return False

    total = 0

    for item in pedido["items"]:
        total += item.get("preco", 0)
    if total < 20:
        return False
    elif not pedido.get("endereco_entrega"):
        return False
    return True