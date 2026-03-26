import pytest

@pytest.fixture
def pedido_vazio():
    return {
        "endereco_entrega": "Rua A",
        "items": []
    }

@pytest.fixture
def pedido_barato():
    return {
        "endereco_entrega": "Rua A",
        "items": [
            {"nome": "Alface", "preco": 20}
        ]
    }

@pytest.fixture
def pedido_caro():
    return {
        "endereco_entrega": "Rua A",
        "items": [
            {"nome": "Bolo", "preco": 60},
            {"nome": "Cenoura", "preco": 50}
        ]
    }

@pytest.fixture 
def arquivo_log_temporario():
    arquivo = open("log.txt", "w")
    yield arquivo
    arquivo.close()