import pytest
from funcionario import Funcionario, Cargo
from calculadora_salario import CalculadoraSalario


class TestCalculadoraSalario:
    def test_desenvolvedor_salario_alto(self):
        func = Funcionario("Joao", "joao@email.com", 3000, Cargo.DESENVOLVEDOR)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(2400.0)

    def test_desenvolvedor_salario_baixo(self):
        func = Funcionario("Joao", "joao@email.com", 2999.99, Cargo.DESENVOLVEDOR)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(2699.991)

    def test_dba_salario_alto(self):
        func = Funcionario("Maria", "maria@email.com", 2000, Cargo.DBA)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(1500.0)

    def test_dba_salario_baixo(self):
        func = Funcionario("Maria", "maria@email.com", 1999.99, Cargo.DBA)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(1699.9915)

    def test_testador_salario_alto(self):
        func = Funcionario("Jose", "jose@email.com", 2000, Cargo.TESTADOR)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(1500.0)

    def test_testador_salario_baixo(self):
        func = Funcionario("Jose", "jose@email.com", 1999.99, Cargo.TESTADOR)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(1699.9915)

    def test_gerente_salario_alto(self):
        func = Funcionario("Ana", "ana@email.com", 5000, Cargo.GERENTE)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(3500.0)

    def test_gerente_salario_baixo(self):
        func = Funcionario("Ana", "ana@email.com", 4999.99, Cargo.GERENTE)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(3999.992)

    def test_salario_zero(self):
        func = Funcionario("Joao", "joao@email.com", 0, Cargo.DESENVOLVEDOR)
        assert CalculadoraSalario.calcular_liquido(func) == pytest.approx(0.0)

    def test_cargo_desconhecido(self):
        func = Funcionario("Teste", "teste@teste.com", 1000, "INVALIDO")
        with pytest.raises(ValueError, match="Cargo desconhecido"):
            CalculadoraSalario.calcular_liquido(func)
