import pytest
from desconto import calcular_desconto

def valor_negativo_produto():
    with pytest.raises(ValueError, match="Erro: O valor do produto não pode ser negativo."):
        calcular_desconto()
