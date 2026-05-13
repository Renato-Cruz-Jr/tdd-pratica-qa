import pytest
from triangulo import Triangulo


class TestTriangulo:
    def test_escaleno_valido(self):
        assert Triangulo.classificar(3, 4, 5) == "escaleno"

    def test_isosceles_valido(self):
        assert Triangulo.classificar(3, 3, 5) == "isosceles"

    @pytest.mark.parametrize("l1, l2, l3", [
        (3, 3, 5),
        (3, 5, 3),
        (5, 3, 3),
    ])
    def test_isosceles_permutacoes(self, l1, l2, l3):
        assert Triangulo.classificar(l1, l2, l3) == "isosceles"

    def test_equilatero_valido(self):
        assert Triangulo.classificar(3, 3, 3) == "equilatero"

    def test_valor_zero(self):
        assert Triangulo.classificar(0, 1, 2) == "invalido"

    def test_valor_negativo(self):
        assert Triangulo.classificar(-1, 2, 3) == "invalido"

    @pytest.mark.parametrize("l1, l2, l3", [
        (1, 2, 3),
        (1, 3, 2),
        (3, 1, 2),
    ])
    def test_soma_igual_terceiro(self, l1, l2, l3):
        assert Triangulo.classificar(l1, l2, l3) == "invalido"

    @pytest.mark.parametrize("l1, l2, l3", [
        (1, 2, 5),
        (1, 5, 2),
        (5, 1, 2),
    ])
    def test_soma_menor_terceiro(self, l1, l2, l3):
        assert Triangulo.classificar(l1, l2, l3) == "invalido"

    def test_todos_zeros(self):
        assert Triangulo.classificar(0, 0, 0) == "invalido"
