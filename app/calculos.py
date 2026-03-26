def calcular_total_com_desconto(pedido: dict) -> float:
    total = 0
    for item in pedido["items"]:
        total += item.get("preco", 0)
    if total > 100:
        total *= 0.9
    return total
