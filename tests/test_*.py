import pytest
from app.validador import validar_pedido
from app.calculos import calcular_total_com_desconto
from app.pagamento import finalizar_compra

def test_pedido_valido():
    pedido = {
        "endereco_entrega": "Rua A, 234",
        "items": [
            {"nome": "Brigadeiro", "preco": 13},
            {"nome": "Fubá", "preco": 10}
        ]}
    assert validar_pedido(pedido) == True

def test_pedido_sem_itens():
    pedido = {
        "endereco_entrega": "Rua A, 234",
        "items": []
    }
    assert validar_pedido(pedido) == False

def test_pedido_valor_baixo():
    pedido = {
        "endereco_entrega": "Rua A, 234",
        "items": [{"nome": "Bolo", "preco": 10}]
    }
    assert validar_pedido(pedido) == False

def test_sem_desconto(pedido_barato):
    assert calcular_total_com_desconto(pedido_barato) == 20

def test_com_desconto(pedido_caro):
    assert calcular_total_com_desconto(pedido_caro) == 99

def test_deve_falhar_ao_dividir_por_zero(pedido_barato):
    with pytest.raises(ZeroDivisionError):
        dividir_conta(pedido_barato, 0)

def dividir_conta(pedido: dict, numero_pessoas: int) -> float:
    total = 0
    for item in pedido["items"]:
        total += item.get("preco", 0)
    return total / numero_pessoas

def test_deve_verificar_fraude_antes_de_cobrar(mocker, pedido_barato):
    mock_gateway = mocker.Mock()

    finalizar_compra(pedido_barato, mock_gateway)
    esperado = [
        mocker.call.verificar_fraude(pedido_barato),
        mocker.call.cobrar(pedido_barato)
    ]
    mock_gateway.assert_has_calls(esperado, any_order=False)